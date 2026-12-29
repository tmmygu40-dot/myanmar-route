#!/usr/bin/env python3
# ミャンマー路線 第6弾（マンダレー・マグウェ・ザガイン地域）
# 使い方: cd /workspace/myanmar-route-research6 && python3 build_round6.py
# findings.json（調査結果を追記していくファイル）と sources/geo/nominatim_round6.json から
# routes_new.json と coverage.md を作る。/workspace/myanmar-route/ は読むだけ。
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
CHECKED = "2026-12-29"
OLD = "古い情報です（出典の日付が古いか不明）。今の運行・料金とは違う可能性があります。"
VALID = ["不明", "古い情報", "運行確認", "運休", "危険"]

app = json.load(open("/workspace/myanmar-route/data/routes.json"))
APP_IDS = {p["id"] for p in app["places"]}
JA = {p["id"]: p["ja"] for p in app["places"]}

def load(path, default):
    p = os.path.join(HERE, path)
    return json.load(open(p)) if os.path.exists(p) else default

F = load("findings.json", {"sources": {}, "towns": [], "places": [], "stops": [], "routes": [],
                           "corrections": [], "common_problems": [], "log": []})
GEO = load("sources/geo/nominatim_round6.json", {})
SRC = F.get("sources", {})

def src(x):
    if isinstance(x, str):
        s = dict(SRC[x])
    else:
        s = dict(x)
    s.setdefault("checked", CHECKED)
    return s

def srcs(lst):
    return [src(x) for x in (lst or [])]

for p in F.get("places", []):
    JA.setdefault(p["id"], p["ja"])

places = []
for p in F.get("places", []):
    p = dict(p)
    g = GEO.get(p["id"])
    if g and "lat" not in p:
        p["lat"] = round(g["lat"], 6)
        p["lng"] = round(g["lng"], 6)
        p["coord_source"] = "OpenStreetMap Nominatim: " + g.get("osm", "") + " 「" + g.get("display", "") + "」"
        first = g.get("display", "").split(",")[0]
        if g.get("place") not in ("town", "city", "village") and ("ခရိုင်" in first or "မြို့နယ်" in first):
            p["coord_note"] = "Nominatimの結果が町そのものではなく郡・郡区の代表点。町の中心とは少しずれる可能性あり。"
    if "lat" not in p:
        continue  # 座標が取れていない町は入れない（座標をでっち上げない）
    p.setdefault("kind", "town")
    p.setdefault("aliases", [p.get("en", p["id"])])
    p.setdefault("flag", "new" if p["id"] not in APP_IDS else "existing")
    places.append(p)

stops = []
for s in F.get("stops", []):
    s = dict(s)
    s.setdefault("type", "stop")
    s.setdefault("flag", "new")
    s.setdefault("checked", CHECKED)
    if isinstance(s.get("source"), str):
        s["source"] = src(s["source"])
    stops.append(s)

def existing_route(frm, to):
    return [r for r in app["routes"] if {r["from"], r["to"]} == {frm, to}]

routes = []
for r in F.get("routes", []):
    frm, to = r["from"], r["to"]
    ex = existing_route(frm, to)
    flag = r.get("flag") or ("correction" if ex else "new")
    opts = []
    for o in r["options"]:
        o = dict(o)
        vs = o.get("verification_status", "不明")
        assert vs in VALID, (frm, to, vs)
        ss = srcs(o.get("sources"))
        notes = list(o.get("notes", []))
        if vs == "古い情報" and OLD not in notes:
            notes.append(OLD)
        tk = dict(o.get("ticket") or {})
        tk.setdefault("where_to_buy", None)
        tk.setdefault("how", None)
        tk.setdefault("advance_needed", None)
        tk.setdefault("notes", "切符の買い方は出典に書かれていない。")
        tk["source"] = srcs(tk.get("source")) if tk.get("source") else ss
        steps = o.get("steps") or [{"from": JA.get(frm, frm), "to": JA.get(to, to), "mode": o.get("mode", o.get("title")),
                                    "fare": o.get("fare"), "time": o.get("time"), "depart": o.get("departure")}]
        no = {"title": o["title"], "steps": steps, "fare": o.get("fare"), "time": o.get("time"),
              "departure": o.get("departure"), "notes": notes, "caution": o.get("caution"),
              "sources": ss, "status": "目安", "checked": CHECKED, "verification_status": vs,
              "ticket": tk, "boarding_stops": o.get("boarding_stops", []),
              "verification_evidence": srcs(o.get("verification_evidence")) if o.get("verification_evidence") else ss}
        if ex:
            no["flag"] = "correction"
        opts.append(no)
    tips = []
    for t in r.get("tips", []):
        t = dict(t)
        t["source"] = src(t["source"])
        t.setdefault("checked", CHECKED)
        if t["source"].get("date"):
            t.setdefault("date", t["source"]["date"])
        tips.append(t)
    nr = {"from": frm, "to": to, "both": r.get("both", False), "flag": flag, "options": opts, "tips": tips}
    if ex:
        nr["merge_note"] = "既存の同じ区間に、この情報を追加・置き換える。重複する路線として別に登録しない。"
    routes.append(nr)

corrections = []
for c in F.get("corrections", []):
    c = dict(c)
    c.setdefault("flag", "correction")
    c.setdefault("checked", CHECKED)
    c["sources"] = srcs(c.get("sources"))
    corrections.append(c)

cps = []
for c in F.get("common_problems", []):
    c = dict(c)
    if isinstance(c.get("source"), (str, dict)):
        c["source"] = src(c["source"])
    c.setdefault("checked", CHECKED)
    cps.append(c)

log = []
for l in F.get("log", []):
    l = dict(l)
    l.setdefault("checked", CHECKED)
    log.append(l)

out = {"meta": {"title": "ミャンマー路線 追加調査データ 第6弾（マンダレー・マグウェ・ザガイン地域）", "checked": CHECKED,
                "note": "第4弾・第5弾と同じ形。料金・時間はすべて目安。flag=correction は既存路線への補足。方向が出典で片方向だけ確認できたものは both=false。"},
       "places": places, "stops": stops, "routes": routes, "corrections_to_existing": corrections,
       "verification_log": log, "common_problems": cps}
tmp = os.path.join(HERE, "routes_new.json.tmp")
with open(tmp, "w") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)
os.replace(tmp, os.path.join(HERE, "routes_new.json"))

# coverage.md
lines = ["# 第6弾 調査の進み具合（coverage）", "2026-12-29（日本時間）。状態: done=路線と出典あり / partial=場所だけ、または弱い出典だけ / none=出典なし", ""]
cur = None
for t in F.get("towns", []):
    if t.get("region") != cur:
        cur = t.get("region")
        lines += ["", "## " + str(cur), "| 町 | 状態 | メモ |", "|---|---|---|"]
    lines.append(f"| {t['name']} | {t.get('status','none')} | {t.get('note','')} |")
lines.append("")
open(os.path.join(HERE, "coverage.md"), "w").write("\n".join(lines))

print(json.dumps({"places": len(places), "stops": len(stops), "routes": len(routes),
                  "options": sum(len(r["options"]) for r in routes), "corrections": len(corrections),
                  "log": len(log)}, ensure_ascii=False))
