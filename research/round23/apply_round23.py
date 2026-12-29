#!/usr/bin/env python3
"""第23弾：2025〜2026年の情報がある路線から「見つからない」注記を外す。運休・危険は外さない。"""
import json
from pathlib import Path

PATH=Path("/workspace/myanmar-route/data/routes.json")
TIP="2025年以降の情報が見つからない"
# マンダレー→シュエボは今回、2026年12月の回り道を追加。
# コカレイッ→ヤンゴンは、2026年8月の再開報道が既に載っているのに注記が残っていた。
TARGETS={("mandalay","shwebo"),("kawkareik","yangon")}

def main():
    d=json.loads(PATH.read_text())
    removed=[]
    for r in d["routes"]:
        if (r["from"],r["to"]) not in TARGETS:
            continue
        before=len(r.get("tips") or [])
        r["tips"]=[t for t in (r.get("tips") or []) if not (isinstance(t,dict) and t.get("text_ja")==TIP)]
        if before!=len(r["tips"]):
            removed.append(r["from"]+"->"+r["to"])
    danger=sum(1 for r in d["routes"] for o in r["options"] if o.get("verification_status")=="運休/危険")
    bagan=[]
    for r in d["routes"]:
        if (r["from"],r["to"])==("yangon","bagan"):
            bagan=[(o.get("title"),o.get("verification_status")) for o in r["options"]]
    PATH.write_text(json.dumps(d,ensure_ascii=False,indent=1))
    print("removed",removed,"danger",danger)
    print("bagan",bagan)

if __name__=="__main__":
    main()
