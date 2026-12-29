#!/usr/bin/env python3
"""第22弾：2026年の行き方を追加した路線だけ「見つからない」注記を外す。運休・危険は外さない。"""
import json
from pathlib import Path

BASE=Path(__file__).resolve().parents[3]
PATH=BASE/"data"/"routes.json"
TIP="2025年以降の情報が見つからない"
new=json.loads((Path(__file__).resolve().parent/"routes_new.json").read_text())
d=json.loads(PATH.read_text())
removed=0
for nr in new["routes"]:
    hits=[r for r in d["routes"] if (r["from"],r["to"])==(nr["from"],nr["to"])]
    if len(hits)!=1:
        raise SystemExit(f"対象路線が見つからない、または複数あります: {nr['from']} -> {nr['to']}")
    r=hits[0]
    titles={o["title"] for o in nr["options"]}
    if not any(o.get("title") in titles and o.get("verification_status")!="古い情報" for o in r["options"]):
        raise SystemExit("新しい行き方が見つかりません")
    before=len(r.get("tips") or [])
    r["tips"]=[t for t in (r.get("tips") or []) if not (isinstance(t,dict) and t.get("text_ja")==TIP)]
    removed+=before-len(r["tips"])
PATH.write_text(json.dumps(d,ensure_ascii=False,indent=1))
print("round22 removed missing tips",removed)
