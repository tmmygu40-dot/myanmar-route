# -*- coding: utf-8 -*-
# 追加調査データ（data/research/routes_new.json）を data/routes.json に統合する。
# build_data.py → enrich_data.py → merge_research.py の順に実行する。
import copy, json, os, re, sys

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, "data", "routes.json")
RESEARCH = sys.argv[1] if len(sys.argv) > 1 else os.path.join(BASE, "data", "research", "routes_new.json")

def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)

def add_unique(lst, items):
    for x in items or []:
        if x not in lst:
            lst.append(x)
    return lst

def evidence(x):
    if isinstance(x, dict):
        return {"name": x.get("name") or x.get("url"), "url": x.get("url")} if x.get("url") else None
    if isinstance(x, str) and re.match(r"https?://", x):
        return {"name": "X の投稿" if "x.com/" in x else "根拠のページ", "url": x}
    return None

def add_evidence(op, items):
    ev = op.setdefault("verification_evidence", [])
    for x in items or []:
        e = evidence(x)
        if e and not any(y.get("url") == e["url"] for y in ev):
            ev.append(e)

def modes(op):
    return [s.get("mode") or "" for s in op.get("steps") or []]

def is_train(op):
    return any("列車" in m for m in modes(op))

def is_bus(op):
    return any("バス" in m for m in modes(op))

def normalize_ticket(t):
    t = copy.deepcopy(t) if t else {}
    notes = t.get("notes")
    if notes is None:
        notes = []
    elif isinstance(notes, str):
        notes = [notes]
    adv = t.get("advance_needed")
    if adv is True:
        adv = "事前に買う必要があります。"
    elif adv is False:
        adv = "事前購入は不要です。"
    return {
        "where_to_buy": t.get("where_to_buy"),
        "how": t.get("how"),
        "advance_needed": adv,
        "notes": notes,
        "source": t.get("source") or [],
    }

def stop_kind(s):
    n = s.get("name") or ""
    if "船" in n:
        return "boat"
    if n.endswith("駅") or "中央駅" in n:
        return "train"
    if "事前予約窓口" in n:
        return "train"
    return "bus"

def main():
    d = load(PATH)
    rnew = load(RESEARCH)
    # 第3弾（data/research/round3/routes_new.json）があれば、第2弾のあとに続けて統合する
    ROUND3 = os.path.join(BASE, "data", "research", "round3", "routes_new.json")
    rounds = [rnew]
    if len(sys.argv) <= 1 and os.path.exists(ROUND3):
        rounds.append(load(ROUND3))
    if d["meta"].get("research_merged"):
        raise SystemExit("統合済みです。最初から作り直すには python3 build_data.py && python3 enrich_data.py を実行してください。")
    problems = []
    route_tips_extra = {}
    for rnew in rounds:
        checked = rnew["meta"].get("checked") or d["meta"]["checked"]
        existing_routes = list(d["routes"])

        # 場所：同じ id は重複させず、別名などの情報だけ足す
        places = {p["id"]: p for p in d["places"]}
        for p0 in rnew.get("places", []):
            p = copy.deepcopy(p0)
            if p["id"] in places:
                old = places[p["id"]]
                old["aliases"] = add_unique(list(old.get("aliases") or []), p.get("aliases"))
                if old.get("lat") is None or old.get("lng") is None:
                    if p.get("lat") is not None and p.get("lng") is not None:
                        old["lat"], old["lng"] = p["lat"], p["lng"]
                        old["coord_source"] = p.get("coord_source")
                elif p.get("coord_source") and not old.get("coord_source"):
                    old["research_coord_source"] = p["coord_source"]
            else:
                if p.get("lat") is None or p.get("lng") is None:
                    raise SystemExit("座標のない場所: " + p["id"])
                d["places"].append(p)
                places[p["id"]] = p

        # 乗り場：既にある同じ乗り場は既存の id にまとめる
        stops = d.setdefault("stops", [])
        stops_by = {s["id"]: s for s in stops}
        known_alias = {
            "stop_yangon_aung_mingalar": "stop_aung_mingalar",
            "stop_yangon_hlaing_thar_yar": "stop_dagon_ayar",
            "stop_yangon_central_station": "stop_yangon_central",
            "stop_mandalay_kywe_se_kan": "stop_mandalay_highway_bus",
        }
        alias = {}
        for s0 in rnew.get("stops", []):
            s = copy.deepcopy(s0)
            target = known_alias.get(s["id"], s["id"])
            alias[s["id"]] = target
            if target in stops_by:
                old = stops_by[target]
                for k in ("name_my", "serves"):
                    if s.get(k) and not old.get(k):
                        old[k] = s[k]
                continue
            s["type"] = "stop"
            if s.get("kind") in (None, "", "stop"):
                s["kind"] = stop_kind(s)
            stops.append(s)
            stops_by[s["id"]] = s

        # 既存の行き方にも確認状況を付ける（根拠がなければ不明）
        for r in existing_routes:
            for op in r["options"]:
                if not op.get("verification_status"):
                    text = " ".join(op.get("notes") or [])
                    op["verification_status"] = "古い情報" if "古い情報です" in text else "不明"
                    add_evidence(op, op.get("sources"))

        def selector(spec):
            """'yangon -> a / yangon -> b（列車）' を解析する"""
            m = re.match(r"^(.*?)（([^（）]*)）$", spec.strip())
            body, qual = (m.group(1), m.group(2)) if m else (spec, None)
            pairs = []
            for part in re.split(r"\s+/\s+", body):
                a, b = re.split(r"\s*(?:->|→)\s*", part.strip())
                pairs.append((a.strip(), b.strip()))
            return pairs, qual

        def matches(r, op, spec):
            pairs, qual = selector(spec)
            ok = any((a == "*" or a == r["from"]) and (b == "*" or b == r["to"]) for a, b in pairs)
            if not ok:
                return False
            if not qual:
                return True
            if qual in ("列車", "観光列車"):
                return is_train(op)
            if qual == "飛行機":
                return any("飛行機" in m for m in modes(op))
            if qual == "バス":
                ms = modes(op)
                return bool(ms) and "バス" in ms[0]
            if qual == "環状線":
                return any("環状線" in m for m in modes(op)) or "環状線" in (op.get("title") or "")
            if qual == "渡し船":
                return any("渡し船" in m or "フェリー" in m for m in modes(op)) or "渡し船" in (op.get("title") or "")
            if qual.endswith("乗り換え"):
                via = qual[:-len("乗り換え")]
                return "乗り換え" in (op.get("title") or "") and via in json.dumps(
                    [op.get("title"), [(s.get("from"), s.get("to")) for s in op.get("steps", [])]], ensure_ascii=False)
            raise SystemExit("解釈できない指定: " + spec)

        priority = {"不明": 0, "運行確認": 1, "古い情報": 2, "運休/危険": 3}

        def friendly(text):
            # 画面に内部用の識別子が出ないように日本語の地名へ置き換える
            def repl(m):
                a, b = m.group(1), m.group(2)
                return places[a]["ja"] + "→" + places[b]["ja"]
            text = re.sub(r"\b([a-z_]+)\s*(?:->|→)\s*([a-z_]+)\b",
                          lambda m: repl(m) if m.group(1) in places and m.group(2) in places else m.group(0), text)
            return text

        def record(op, c):
            entry = {
                "text": friendly(c["issue"]),
                "verification_status": c["verification_status"],
                "sources": [e for e in (evidence(x) for x in c.get("sources", [])) if e],
                "checked": checked,
            }
            op.setdefault("corrections", []).append(entry)
            add_evidence(op, c.get("sources"))

        deferred_demu = []
        later_corrections = []
        applied = 0
        for c in rnew.get("corrections_to_existing", []):
            spec = c["route"]
            if spec.startswith("列車全般"):
                foreign = c
                continue
            hits = []
            for r in existing_routes:
                for op in r["options"]:
                    if matches(r, op, spec):
                        hits.append((r, op))
            if not hits:
                # 同じ調査で新しく足した路線への訂正なら、その路線に付ける
                for r in d["routes"]:
                    if r in existing_routes:
                        continue
                    for op in r["options"]:
                        if matches(r, op, spec):
                            hits.append((r, op))
            if not hits:
                later_corrections.append(c)
                continue
            applied += 1
            for r, op in hits:
                key = (r["from"], r["to"])
                st = c["verification_status"]
                record(op, c)

                # ヤンゴン〜ピィ：新しいDEMUは調査データの別の行き方として入る。古い列車は古い情報にする。
                if key == ("yangon", "pyay") and is_train(op) and "DEMU" in c["issue"]:
                    op["title"] = "古い普通列車"
                    st = "古い情報"
                # ヤンゴン〜モーラミャイン：新しいDEMUを別の行き方として追加し、古い料金とは分ける。
                elif key == ("yangon", "mawlamyine") and is_train(op) and "DEMU" in c["issue"]:
                    deferred_demu.append((r, op, c))
                    st = "古い情報"

                first = len(op["corrections"]) == 1
                if first or priority.get(st, 0) > priority.get(op.get("verification_status"), 0):
                    op["verification_status"] = st
                op["checked"] = checked
                op["sources"] = add_unique(list(op.get("sources") or []), [])
                for e in c.get("sources", []):
                    ee = evidence(e)
                    if ee and not any(s.get("url") == ee["url"] for s in op["sources"]):
                        op["sources"].append(ee)

        for r, old, c in deferred_demu:
            old["title"] = "列車（古い情報）"
            demu = {
                "title": "新しいエアコン列車 DEMU（83列車／84列車）",
                "steps": [{"from": places[r["from"]]["ja"], "to": places[r["to"]]["ja"],
                           "mode": "列車（DEMU）", "fare": None, "time": None}],
                "fare": None,
                "time": None,
                "departure": None,
                "notes": [c["issue"]],
                "caution": None,
                "sources": copy.deepcopy(c["sources"]),
                "status": "目安",
                "checked": checked,
                "verification_status": c["verification_status"],
                "verification_evidence": copy.deepcopy(c["sources"]),
                "ticket": normalize_ticket(None),
                "stops": [],
                "flag": "correction",
            }
            r["options"].insert(r["options"].index(old), demu)

        # 新しい行き方
        new_count = 0
        for r0 in rnew.get("routes", []):
            r = copy.deepcopy(r0)
            out_opts = []
            for op in r["options"]:
                steps = op.get("steps") or []
                first = steps[0] if steps else {}
                if len(steps) == 1:
                    if op.get("fare") is None:
                        op["fare"] = first.get("fare")
                    if op.get("time") is None:
                        op["time"] = first.get("time")
                if not op.get("departure") and first.get("depart"):
                    op["departure"] = first["depart"]
                op["ticket"] = normalize_ticket(op.get("ticket"))
                op["flag"] = r.get("flag", "new")
                op["status"] = op.get("status") or "目安"
                op["checked"] = op.get("checked") or checked
                op["verification_status"] = op.get("verification_status") or "不明"
                add_evidence(op, op.get("sources"))

                # 到着側の町にある乗り場は、反対向きに乗るときの出発乗り場として扱う
                forward, reverse = [], []
                for sid in op.get("boarding_stops") or []:
                    if sid not in alias and sid not in stops_by:
                        raise SystemExit("不明な乗り場: " + sid)
                    sid2 = alias.get(sid, sid)
                    st = stops_by[sid2]
                    if st.get("city") == r["to"] and st.get("city") != r["from"]:
                        reverse.append(sid2)
                    else:
                        forward.append(sid2)
                op["stops"] = list(dict.fromkeys(forward))
                if reverse:
                    op["reverse_stops"] = list(dict.fromkeys(reverse))
                op["boarding_stops"] = op["stops"] + op.get("reverse_stops", [])

                # 利用者向けに、作業用の言い回しだけを読みやすくする
                op["title"] = op["title"].replace("（既存ルートの補足）", "（追加情報）").replace("（補足）", "（追加情報）")
                cleaned = []
                for n in op.get("notes") or []:
                    n = friendly(n)
                    n = n.replace("料金は公式ページに記載なし（既存データの往復4,000チャットは別出典）。",
                                  "料金は公式ページに記載がありません。別の出典では往復4,000チャットとされています。")
                    n = n.replace("既存のピィ→パテインはバスのみ。", "")
                    n = n.replace("既存データの列車", "以前から載っている列車")
                    cleaned.append(n)
                op["notes"] = cleaned
                out_opts.append(op)
                new_count += 1
            r["options"] = out_opts
            if r0.get("tips"):
                r["tips"] = copy.deepcopy(r0["tips"])

            same = next((x for x in d["routes"]
                         if x["from"] == r["from"] and x["to"] == r["to"]), None)
            if same is not None and bool(same.get("both")) != bool(r.get("both")):
                # 同じ区間は一つにまとめ、片方向だけの行き方は反対向きに出さない
                limited = out_opts if same.get("both") else same["options"]
                for o in limited:
                    o["forward_only"] = True
                same["both"] = True
            if same is not None and r.get("tips"):
                cur = same.setdefault("tips", [])
                for t in r["tips"]:
                    if t not in cur:
                        cur.append(t)
            if same is not None:
                new_demu = [o for o in out_opts if r["from"] == "yangon" and r["to"] == "pyay" and "DEMU" in o["title"]]
                for o in new_demu:
                    idx = next((i for i, x in enumerate(same["options"]) if is_train(x)), len(same["options"]))
                    same["options"].insert(idx, o)
                same["options"].extend(o for o in out_opts if o not in new_demu)
            else:
                d["routes"].append(r)

        # 新しく足した路線への訂正を付ける
        still = []
        for c in later_corrections:
            found = False
            for r in d["routes"]:
                if r in existing_routes:
                    continue
                for op in r["options"]:
                    if matches(r, op, c["route"]):
                        record(op, c)
                        applied += 1
                        found = True
            if not found:
                still.append(c)
        if still:
            raise SystemExit("訂正の対象が見つかりません: " + still[0]["route"])

        # 追加の確認記録
        for log in rnew.get("verification_log", []):
            spec = log["route"]
            hits = []
            for r in d["routes"]:
                for op in r["options"]:
                    if matches(r, op, spec):
                        hits.append(op)
            if not hits:
                raise SystemExit("確認記録の対象が見つかりません: " + spec)
            for op in hits:
                # 同じ区間に複数の行き方がある場合、元の状態が違うものは除外しない（同じ交通手段）
                add_evidence(op, log.get("evidence"))
                op.setdefault("verification_log", []).append(copy.deepcopy(log))
                if log.get("after") and op.get("verification_status") != "運休/危険":
                    if op.get("verification_status") in (log.get("before"), log.get("after")):
                        op["verification_status"] = log["after"]

        # 列車全般：外国人への切符
        if "foreign" not in locals():
            foreign = None
        if foreign:
            text = "外国人には安全上の理由で列車の切符を売っていないとの報告があります（Seat61）。買う前に確認してください。"
            for r in d["routes"]:
                for op in r["options"]:
                    if is_train(op):
                        op["foreigner_note"] = {
                            "text": text,
                            "sources": copy.deepcopy(foreign["sources"]),
                            "verification_status": foreign["verification_status"],
                            "checked": checked,
                        }
                        tk = op["ticket"]
                        tk["notes"] = add_unique(list(tk.get("notes") or []), [text])
                        add_evidence(op, foreign["sources"])
            applied += 1

        # 運休・危険の理由
        allowed = {"運行確認", "古い情報", "運休/危険", "不明"}
        for r in d["routes"]:
            if r["from"] not in places or r["to"] not in places:
                raise SystemExit("不明な場所を参照: " + str((r["from"], r["to"])))
            for op in r["options"]:
                if op.get("verification_status") not in allowed:
                    raise SystemExit("不明な確認状況: " + str(op.get("verification_status")))
                if not op.get("sources") or not op.get("checked"):
                    raise SystemExit("出典または確認日がありません: " + str((r["from"], r["to"], op.get("title"))))
                for sid in (op.get("stops") or []) + (op.get("reverse_stops") or []):
                    if sid not in stops_by:
                        raise SystemExit("不明な乗り場: " + sid)
                if op["verification_status"] == "運休/危険":
                    reasons = [c["text"] for c in op.get("corrections", []) if c["verification_status"] == "運休/危険"]
                    # 外国人が外国人…ではなく、区間固有の訂正だけを理由にする
                    if op.get("caution"):
                        reasons.append(op["caution"])
                    if not reasons:
                        reasons = [n for n in op.get("notes") or []
                                   if any(w in n for w in ("運休", "危険", "止", "閉鎖", "close", "Close", "立ち入"))]
                    if not reasons:
                        reasons = (op.get("notes") or [])[:1] or ["運行していない、または危険な地域を通るとの情報があります。"]
                    op["warning_reasons"] = list(dict.fromkeys(reasons))

        # 報告先：利用者の別のミャンマー向けアプリ（myanmar-omamori-app）で公開している問い合わせ先
        for cp in rnew.get("common_problems", []):
            if cp not in problems:
                problems.append(cp)
    if problems:
        d["common_problems"] = problems

    # 既存の路線に「よくある困りごと」（tips）を付ける
    TIPS = os.path.join(BASE, "data", "research", "round3", "tips_round3.json")
    if os.path.exists(TIPS):
        tips = load(TIPS).get("existing_route_tips", {})
        for key, items in tips.items():
            a, b = [x.strip() for x in key.split("->")]
            hit = [r for r in d["routes"] if {r["from"], r["to"]} == {a, b}]
            if not hit:
                raise SystemExit("困りごとの対象の路線が見つかりません: " + key)
            for r in hit:
                cur = r.setdefault("tips", [])
                for t in items:
                    if t not in cur:
                        cur.append(t)
    d["meta"]["reportEmail"] = "info@nekopoke.jp"
    d["meta"]["version"] = "1.2"
    d["meta"]["research_merged"] = True
    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    print("merged places", len(d["places"]), "routes", len(d["routes"]),
          "options", sum(len(r["options"]) for r in d["routes"]),
          "stops", len(d["stops"]), "corrections", applied, "new options", new_count)

if __name__ == "__main__":
    main()
