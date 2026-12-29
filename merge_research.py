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

DELTA_CORRECTION = "デルタ方面の船全般（ヤンゴン〜デルタの町）"

def apply_delta_correction(d, c, checked):
    """IWT（国営）のデルタ部門だけの訂正。民間の船や道路の行き方まで運休にはしない。"""
    sources = [e for e in (evidence(x) for x in c.get("sources", [])) if e]
    places = {p["id"]: p for p in d["places"]}
    notice = c["issue"]
    d["delta_notice"] = {
        "title": "デルタの国営の船（IWT）について",
        "text": notice,
        "sources": copy.deepcopy(sources),
        "checked": checked,
        "ferries": [
            {"name": "パンソーダン〜ダラ", "fare": "1人 400チャット"},
            {"name": "ワダン〜ダラ（車両フェリー）", "fare": "1人 300チャット"},
            {"name": "ランティット〜カナウントー", "fare": "1人 300チャット"},
        ],
    }

    def attach(op, text, status):
        entry = {"text": text, "verification_status": status,
                 "sources": copy.deepcopy(sources), "checked": checked}
        op.setdefault("corrections", []).append(entry)
        add_evidence(op, sources)
        for e in sources:
            if not any((s.get("url") if isinstance(s, dict) else s) == e["url"] for s in op.setdefault("sources", [])):
                op["sources"].append(e)
        op["checked"] = checked

    def route(a, b):
        for r in d["routes"]:
            if (r["from"], r["to"]) == (a, b):
                return r
        raise SystemExit("デルタの訂正対象が見つかりません: " + a + " -> " + b)

    def is_delta(pid):
        p = places.get(pid) or {}
        return p.get("region") == "エーヤワディ地域" or pid in ("twante",)

    for r in d["routes"]:
        if not (is_delta(r["from"]) or is_delta(r["to"])):
            continue
        for op in r["options"]:
            ms = modes(op)
            text = json.dumps([op.get("title"), ms, op.get("notes")], ensure_ascii=False)
            water_steps = [m for m in ms if any(w in m for w in ("船", "フェリー", "ボート"))]
            if not water_steps:
                continue
            # トゥワンテ行きは、運航中のパンソーダン〜ダラのフェリーを使う
            if (r["from"], r["to"]) == ("yangon", "twante") and any(
                    "パンソーダン" in (st.get("from") or "") for st in op.get("steps", [])):
                continue
            only_water = all(m in ("船", "フェリー", "ボート") or "IWT" in m for m in ms)
            mentions_iwt = "IWT" in text or "国営" in text
            if op.get("title") == "高速船（国営以外）":
                # 国営とは別に報じられた高速船。国営航路の運休をこの船に適用しない。
                continue
            if only_water and mentions_iwt:
                reason = "IWT（国営）のデルタの旅客航路は運休です。" + notice
                op["title"] = op["title"].replace("（古い記述）", "")
                if "運休" not in op["title"]:
                    op["title"] = "国営（IWT）の船（現在運休）"
                op["verification_status"] = "運休/危険"
                attach(op, reason, "運休/危険")
                op["warning_reasons"] = [reason]
            else:
                # 道路と船、または運営会社が分からない船は、全体を運休にしない
                msg = "IWT（国営）のデルタの旅客航路は運休です。この行き方の運行会社や、民間の船が今も走っているかは確認できていません。"
                attach(op, msg + " 詳しくはデルタの国営の船の案内を確認してください。", op.get("verification_status") or "不明")
                op["caution"] = ((op.get("caution") + " ") if op.get("caution") else "") + msg

    # ダラ〜トゥワンテ：ダラまでのフェリー料金だけ更新
    for r in d["routes"]:
        if (r["from"], r["to"]) == ("yangon", "twante"):
            for op in r["options"]:
                for s in op.get("steps", []):
                    if "パンソーダン" in (s.get("from") or "") and s.get("to") == "ダラ":
                        s["fare"] = "1人 400チャット"
                        op["fare"] = "フェリー 1人 400チャット ＋ ピックアップ 300チャット"
                        attach(op, "パンソーダン〜ダラのフェリーは、IWT公式（ミャンマー語、2026-12-28更新）では1人400チャットです（目安）。以前の資料の往復4,000チャットとは大きく違います。ピックアップの料金は古い情報です。", "古い情報")

    dala = route("yangon", "dalah")
    official = next((o for o in dala["options"] if "IWT" in o.get("title", "")), None)
    if official is None:
        raise SystemExit("パンソーダン〜ダラの公式フェリーが見つかりません")
    official["title"] = "フェリー（パンソーダン〜ダラ）"
    official["fare"] = "1人 400チャット"
    official["steps"][0]["fare"] = official["fare"]
    official["notes"] = [n for n in official.get("notes", []) if not n.startswith("料金は公式ページに記載がありません")]
    official["notes"].append("料金はIWT公式（ミャンマー語、2026-12-28更新）の1人あたりの料金です（目安）。")
    official["official_listed"] = True
    attach(official, "IWT公式（ミャンマー語、2026-12-28更新）によると、デルタ部門が今運航しているフェリー3路線のひとつです。", "運行確認")

    for op in dala["options"]:
        if op is not official and any("パンソーダン" in (s.get("from") or "") for s in op.get("steps", [])):
            op["title"] = "フェリー（古い料金の情報）"
            attach(op, "この往復4,000チャットは古い資料の料金です。IWT公式（ミャンマー語、2026-12-28更新）では、パンソーダン〜ダラは1人400チャットです（目安）。", "古い情報")

    vehicle = {
        "title": "車両フェリー（ワダン〜ダラ）",
        "steps": [{"from": "ヤンゴン（ワダン船着き場）", "to": "ダラ", "mode": "車両フェリー",
                   "fare": "1人 300チャット", "time": None, "depart": "ワダン船着き場"}],
        "fare": "1人 300チャット",
        "time": None,
        "departure": "ワダン船着き場",
        "notes": [
            "IWT公式（ミャンマー語、2026-12-28更新）によると、毎日12便です。",
            "1人300チャットは人の運賃です（目安）。車などを載せる場合は別に料金がかかります。",
            "ワダン船着き場の地図上の位置は確認できていません。",
        ],
        "caution": None,
        "sources": copy.deepcopy(sources),
        "status": "目安",
        "checked": checked,
        "verification_status": "不明",
        "verification_evidence": copy.deepcopy(sources),
        "ticket": normalize_ticket(None),
        "stops": [],
        "boarding_stops": [],
        "flag": "correction",
        "official_listed": True,
    }
    dala["options"].append(vehicle)
    dala["options"].remove(official)
    dala["options"].insert(0, official)
    dala["options"].remove(vehicle)
    dala["options"].insert(1, vehicle)

    kh = route("yangon", "khanaungto")["options"][0]
    kh["title"] = "フェリー（ランティット〜カナウントー）"
    kh["fare"] = "1人 300チャット"
    kh["steps"][0]["fare"] = kh["fare"]
    kh["verification_status"] = "不明"
    kh.pop("warning_reasons", None)
    kh["corrections"] = [x for x in kh.get("corrections", []) if x.get("verification_status") not in ("運休", "運休/危険")]
    kh["notes"] = ["IWT公式（ミャンマー語、2026-12-28更新）：毎日1便（週末を除く）。料金は1人300チャットです（目安）。"]
    kh["caution"] = "公式ページの説明が食い違っています。IWTのミャンマー語ページは、このフェリーを運航中の3路線に入れていますが、同じ日（2026-12-28）の英語ページには「一時運休」と書かれています。出発前に必ず確認してください。"
    attach(kh, "IWT公式（ミャンマー語）では、運航しているフェリー3路線のひとつです。料金は1人300チャット（目安）。", "不明")

    for st in d.get("stops", []):
        if st["id"] == "stop_yangon_lanthit_jetty":
            st["serves"] = "カナウントー行きフェリー（公式ページで説明が食い違い、要確認）。IWTのデルタの旅客航路は運休。"

def main():
    d = load(PATH)
    rnew = load(RESEARCH)
    # 第3弾（data/research/round3/routes_new.json）があれば、第2弾のあとに続けて統合する
    # 第3弾以降（data/research/roundN/routes_new.json）を番号順に続けて統合する
    rounds = [rnew]
    if len(sys.argv) <= 1:
        research_dir = os.path.join(BASE, "data", "research")
        numbered = []
        for name in os.listdir(research_dir):
            m = re.fullmatch(r"round([0-9]+)([a-z]?)", name)
            p = os.path.join(research_dir, name, "routes_new.json")
            if m and os.path.exists(p):
                numbered.append(((int(m.group(1)), m.group(2)), p))
        rounds.extend(load(p) for _, p in sorted(numbered))
    delta_corrections = []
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
                        if p.get("coord_note"):
                            old["coord_note"] = p["coord_note"]
                            old["coord_approx"] = True
                        else:
                            old.pop("coord_note", None)
                            old.pop("coord_approx", None)
                elif p.get("coord_source") and not old.get("coord_source"):
                    old["research_coord_source"] = p["coord_source"]
            else:
                if p.get("lat") is None or p.get("lng") is None:
                    raise SystemExit("座標のない場所: " + p["id"])
                if p.get("coord_note"):
                    p["coord_approx"] = True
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
            if c.get("type") == "coordinates":
                pid = c["place"]
                if pid not in places:
                    raise SystemExit("座標の訂正対象が見つかりません: " + pid)
                pl = places[pid]
                new = c["new"]
                if new.get("lat") is None or new.get("lng") is None:
                    raise SystemExit("訂正後の座標がありません: " + pid)
                pl["lat"], pl["lng"] = new["lat"], new["lng"]
                pl["coord_source"] = new["coord_source"]
                pl.pop("research_coord_source", None)
                pl.pop("coord_note", None)
                pl.pop("coord_approx", None)
                pl["coord_checked"] = c.get("checked") or checked
                applied += 1
                continue
            if c.get("type") == "tips":
                # 同じ注意事項は路線データの tips に入っている。逆方向の路線にも付ける。
                hit = [r for r in d["routes"] if {r["from"], r["to"]} == {c.get("from"), c.get("to")}]
                if not hit:
                    raise SystemExit("注意事項の対象が見つかりません: " + spec)
                entry = {"text_ja": c["issue"], "source": c["sources"][0], "checked": c.get("checked") or checked}
                if c["sources"][0].get("date"):
                    entry["date"] = c["sources"][0]["date"]
                for r in hit:
                    if not any(t.get("text_ja") == entry["text_ja"] for t in (r.get("tips") or [])):
                        r.setdefault("tips", []).append(copy.deepcopy(entry))
                applied += 1
                continue
            if spec.startswith("列車全般"):
                foreign = c
                continue
            if spec == DELTA_CORRECTION:
                delta_corrections.append((copy.deepcopy(c), checked))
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
            # 既存の両方向路線に統合する第5弾の補足も、反対向きで表示できるようにする
            if same is not None and same.get("both") and not r.get("both") and rnew["meta"].get("merge_reverse_routes"):
                r["both"] = True
                for o in out_opts:
                    add_unique(o.setdefault("notes", []), [
                        "主な出典は" + places[r["from"]]["ja"] + "出発の情報です。反対向きの運行や料金は現地で確認してください。"
                    ])
            # 第5弾以降：逆方向の同じ区間があれば、一つの路線にまとめる
            if same is None and rnew.get("meta", {}).get("preserve_direction"):
                rev = next((x for x in d["routes"]
                            if x["from"] == r["to"] and x["to"] == r["from"]), None)
                if rev is not None:
                    # 反対向きに独立した出典がある便は、その方向だけで元の内容を表示する
                    if not rev.get("both"):
                        for o in rev["options"]:
                            o["forward_only"] = True
                    for o in out_opts:
                        actual = copy.deepcopy(o)
                        o["original_direction"] = actual
                        o["reverse_only"] = True
                        o["steps"] = list(reversed(o.get("steps") or []))
                        for st in o["steps"]:
                            st["from"], st["to"] = st.get("to"), st.get("from")
                        o["departure"] = None
                        fwd = o.get("stops") or []
                        back = o.get("reverse_stops") or []
                        o["stops"] = back
                        o.pop("reverse_stops", None)
                        if fwd:
                            o["reverse_stops"] = fwd
                        o["boarding_stops"] = o["stops"] + o.get("reverse_stops", [])
                    rev["both"] = True
                    rev["options"].extend(out_opts)
                    add_unique(rev.setdefault("tips", []), r.get("tips"))
                    continue
            if same is None and rnew.get("meta", {}).get("merge_reverse_routes"):
                rev = next((x for x in d["routes"]
                            if x["from"] == r["to"] and x["to"] == r["from"]), None)
                if rev is not None:
                    if not rev.get("both"):
                        raise SystemExit("逆方向の片道路線には統合できません: " + r["from"] + " -> " + r["to"])
                    for o in out_opts:
                        o["steps"] = list(reversed(o.get("steps") or []))
                        for st in o["steps"]:
                            st["from"], st["to"] = st.get("to"), st.get("from")
                        o["departure"] = None
                        fwd = o.get("stops") or []
                        back = o.get("reverse_stops") or []
                        o["stops"] = back
                        if fwd:
                            o["reverse_stops"] = fwd
                        else:
                            o.pop("reverse_stops", None)
                        o["boarding_stops"] = o["stops"] + o.get("reverse_stops", [])
                    rev["both"] = True
                    rev["options"].extend(out_opts)
                    add_unique(rev.setdefault("tips", []), r.get("tips"))
                    continue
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
            if "route" not in log:
                # 町ごとの調査記録。保存用で、アプリの表示データには統合しない。
                continue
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

    for c, checked_delta in delta_corrections:
        apply_delta_correction(d, c, checked_delta)
        applied += 1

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
    # 第7弾：既存の行き方への補足と、バス会社の電話番号
    import glob as _glob
    if len(sys.argv) <= 1:
        for _p7 in sorted(_glob.glob(os.path.join(BASE, "data", "research", "round*", "routes_new.json"))):
            _r7 = load(_p7)
            for _u in _r7.get("option_updates", []) + [dict(x, type="route_phones") for x in _r7.get("route_phone_updates", [])]:
                _hit = [r for r in d["routes"] if (r["from"], r["to"]) == (_u["from"], _u["to"])]
                if not _hit:
                    _hit = [r for r in d["routes"] if (r["from"], r["to"]) == (_u["to"], _u["from"])]
                if not _hit:
                    raise SystemExit("補足の対象が見つかりません: " + _u["from"] + " -> " + _u["to"])
                for _r in _hit:
                    if _u["type"] == "tip":
                        add_unique(_r.setdefault("tips", []), [copy.deepcopy(_u["tip"])])
                    elif _u["type"] == "route_phones":
                        add_unique(_r.setdefault("operator_phones", []), copy.deepcopy(_u["phones"]))
                    elif _u["type"] in ("phones", "shwebo"):
                        _found = 0
                        for _o in _r["options"]:
                            if _u["type"] == "phones":
                                if _u.get("titles") and _o.get("title") not in _u["titles"]:
                                    continue
                                _targets = [_o]
                            else:
                                _targets = [_o]
                            for _t in _targets:
                                _found += 1
                                if _u["type"] == "phones":
                                    add_unique(_t.setdefault("operator_phones", []), copy.deepcopy(_u["phones"]))
                                else:
                                    _old = _t.get("caution")
                                    _t["caution"] = (_old + " " if _old and _u["caution"] not in _old else "") + (_u["caution"] if not _old or _u["caution"] not in _old else "")
                                    for _s in _u["sources"]:
                                        if not any((x.get("url") if isinstance(x, dict) else x) == _s["url"] for x in _t.setdefault("sources", [])):
                                            _t["sources"].append(copy.deepcopy(_s))
                        if not _found:
                            raise SystemExit("補足する行き方が見つかりません: " + str(_u.get("titles")))
        # 行き方自身の補足と前後の向きをそろえる（重複は表示側でも防ぐ）
    for _r in d["routes"]:
        for _o in _r["options"]:
            if _o.get("original_direction") and _o.get("operator_phones"):
                _o["original_direction"]["operator_phones"] = copy.deepcopy(_o["operator_phones"])

    d["meta"]["reportEmail"] = "info@nekopoke.jp"
    d["meta"]["version"] = "1.3"
    d["meta"]["research_merged"] = True
    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    print("merged places", len(d["places"]), "routes", len(d["routes"]),
          "options", sum(len(r["options"]) for r in d["routes"]),
          "stops", len(d["stops"]), "corrections", applied, "new options", new_count)

if __name__ == "__main__":
    main()
