#!/usr/bin/env python3
"""第23弾追記：ハットリくん調査E。未確認の注記を少しやわらげ、ミヤワディ方面の既存の注意を引き継ぐ。状態は変えない。"""
import json, copy
from pathlib import Path

PATH=Path(__file__).resolve().parents[2]/"routes.json"
# parents: round23b=0, research=1, data=2
PATH=Path(__file__).resolve().parents[2]/"routes.json"
HERE=Path(__file__).resolve().parent
TIP="2025年以降の情報が見つからない"
SOFT="2025年以降の情報が見つからない（ただし、2026年のFB投稿の報告はあります。未確認です）"

d=json.loads(PATH.read_text())
new=json.loads((HERE/"routes_new.json").read_text())
routes={(r["from"],r["to"]):r for r in d["routes"]}
targets=[(r["from"],r["to"]) for r in new["routes"]]+[(u["from"],u["to"]) for u in new["option_updates"]]
changed=0
for k in targets:
 r=routes[k]
 for t in r.get("tips") or []:
  if t.get("text_ja")==TIP:
   t["text_ja"]=SOFT
   t["checked"]="2026-12-30"
   changed+=1

src_route=routes[("hpa_an","myawaddy")]
dst=routes[("mawlamyine","myawaddy")]
copied=0
for t in src_route.get("tips") or []:
 if "ミャワディ〜パアン" in t.get("text_ja",""):
  if not any(x.get("text_ja")==t.get("text_ja") for x in dst.setdefault("tips",[])):
   dst["tips"].append(copy.deepcopy(t)); copied+=1

for nr in new["routes"]:
 r=routes[(nr["from"],nr["to"])]
 title=nr["options"][0]["title"]
 hits=[o for o in r["options"] if o.get("title")==title]
 if len(hits)!=1:
  raise SystemExit("新しい行き方が見つかりません: "+str((nr["from"],nr["to"],title)))
 if hits[0].get("verification_status")!="不明":
  raise SystemExit("状態が不明ではありません")

# 列車全般の外国人向け注意は今回確認し直していないので、以前の確認日に戻す。
for r in d["routes"]:
 for o in r["options"]:
  fn=o.get("foreigner_note")
  if isinstance(fn,dict) and fn.get("text")=="外国人には安全上の理由で列車の切符を売っていないとの報告があります（Seat61）。買う前に確認してください。" and fn.get("checked")=="2026-12-30":
   fn["checked"]="2026-12-29"

PATH.write_text(json.dumps(d,ensure_ascii=False,indent=1))
print("round23b softened",changed,"copied cautions",copied)
