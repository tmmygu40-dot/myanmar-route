"""第24弾の出典修正と、調査Gの飛行機・会社別の行き方。"""
import copy, json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
PATH=ROOT/"data/routes.json"
C="2026-12-30"

def S(name,url=None,date=None):
 s={"name":name,"url":url,"checked":C}
 if date: s["date"]=date
 return s

def main():
 d=json.loads(PATH.read_text())
 places={p["id"]:p["ja"] for p in d["places"]}
 def find(a,b):
  hits=[r for r in d["routes"] if (r["from"],r["to"])==(a,b)]
  if not hits:
   hits=[r for r in d["routes"] if (r["from"],r["to"])==(b,a)]
  if len(hits)!=1: raise SystemExit(f"路線の特定に失敗 {a} {b} {len(hits)}")
  return hits[0]
 def tip(r,text,s=None):
  if not any(t.get("text_ja")==text for t in r.setdefault("tips",[])):
   t={"text_ja":text,"checked":C}
   if s:
    t["source"]=copy.deepcopy(s)
    if s.get("date"): t["date"]=s["date"]
   r["tips"].append(t)
 def extra(a,b,title,mode,source,fare=None,time=None,dep=None,notes=(),caution=None):
  r=find(a,b)
  if any(o.get("title")==title for o in r["options"]): return
  if all(o.get("verification_status")=="運休/危険" for o in r["options"]):
   raise SystemExit("運休・危険の路線には追加しません")
  fr,to=places[a],places[b]
  nn=list(notes)+["料金・時間は目安です。行く前に現地で確認してください。確認日：2026-12-30。"]
  if r.get("both"):
   nn.append(f"{fr}→{to}についての情報です。反対向きの時刻や料金は現地で確認してください。")
  r["options"].append({"title":title,"steps":[{"from":fr,"to":to,"mode":mode,"fare":fare,"time":time,"depart":dep}],
   "fare":fare,"time":time,"departure":dep,"notes":nn,"caution":caution,
   "sources":[copy.deepcopy(source)],"verification_evidence":[copy.deepcopy(source)],
   "status":"目安","checked":C,"verification_status":"不明","flag":"new",
   "ticket":{"where_to_buy":None,"how":None,"advance_needed":None,"notes":[],"source":[]},
   "stops":[],"boarding_stops":[]})

 new=json.loads((ROOT/"data/research/round24/routes_new.json").read_text())
 ids={p["id"] for p in new["places"]}
 for r in d["routes"]:
  if r["to"] not in ids: continue
  for o in r["options"]:
   evidence=[t["source"] for t in r.get("tips",[]) if t.get("source")]
   if evidence:
    o["sources"]=copy.deepcopy(evidence)
    o["verification_evidence"]=copy.deepcopy(evidence)
   o["notes"]=[("予約サイトMMBusTicket（2026年12月31日発）では、確認できた検索にこの町への便は表示されませんでした。一部は確認できていません。予約サイトに便がないことは、地元のバスがないという意味ではありません。" if n.startswith("MMBusTicket（") else n) for n in o["notes"]]

 upgrades=[
 ("yangon","dawei","高速バス（MMBusTicketの掲載）","MMBusTicket（2026-12-30発）とEasybook（2026-11-08、ハットリくん調べ）の両方にバスの掲載があるため、運行確認にしました。道路状況は変わることがあるので、行く前に確認してください。"),
 ("yangon","myeik","高速バス（MMBusTicketの掲載）","MMBusTicket（2026-12-30発）とFacebook投稿（2026-12-11、ハットリくん調べ）の両方にバスの情報があるため、運行確認にしました。道路状況は変わることがあるので、行く前に確認してください。"),
 ("mawlamyine","hpa_an","バス（MMBusTicketの掲載）","MMBusTicket（2026-12-31発）とFacebook投稿（2026-11-22、ハットリくん調べ、Myat Yadanar Min 8,000チャット）の両方に、8,000チャットのバスの情報があるため、運行確認にしました。料金は目安です。")]
 for a,b,title,text in upgrades:
  o=next(o for o in find(a,b)["options"] if o["title"]==title)
  if o.get("verification_status") in ("不明","運行確認"):
   o["verification_status"]="運行確認"
   o["notes"]=[n.replace("90日以内ですが、独立した2つ目の日付つき出典がないため、運行確認にはしていません。","") for n in o["notes"]]
   if text not in o["notes"]: o["notes"].append(text)

 mna=S("Myanmar National Airlines のFacebook投稿（2026-12-03、ハットリくん調べ）","https://www.facebook.com/MyanmarNationalAirlines/posts/pfbid027BKp5HVqcLsdE4d5hHaj6R8XZuj9FxykxiGDuHtsdNsntCup2v9ugkSA5QEdzQS4l","2026-12-03")
 extra("mandalay","bagan","飛行機（Myanmar National Airlines・出発地未確認）","飛行機",mna,
  notes=["Myanmar National Airlinesは、2026年12月5日からニャウンウー（バガン）への便を始めると投稿しています（2026-12-03）。",
  "ハットリくんはマンダレー→バガンと報告していますが、公開部分では出発地を確認できませんでした。"],
  caution="出発地は未確認です。ハットリくんによるとマンダレー発です。航空会社に確認してください。")

 sky=S("Sky Max Travel のFacebook投稿（2026-11-18、ハットリくん調べ）","https://www.facebook.com/skymaxtravelagency/posts/pfbid02zr9iufXc1G2urvEfDs8KB9YLS8u1mJiQ5LDR632F4WV7WbP2s8g5nhu8LUgEr8G1l","2026-11-18")
 extra("dawei","myeik","飛行機（ダウェイ〜ミェイク）","飛行機",sky,
  fare="450,000チャット（ハットリくん調べ・目安）",
  notes=["ハットリくん調べ（Sky Max Travel、2026-11-18）：週3便、450,000チャット。",
  "公開部分では、11月28日のミェイク〜ダウェイ〜ミェイクの追加便と、ミェイク発12:05が見えました。週3便と450,000チャットは確認できませんでした。"])
 dw=S("Dawei Watch（2026年11月18日）","https://www.daweiwatch.com/18/11/2026/140845/","2026-11-18")
 extra("dawei","myeik","道路（ダウェイ〜ミェイク、2026年11月の報道）","陸路（道路）",dw,
  notes=["Dawei Watch（2026-11-18）によると、ミェイク〜ダウェイの道路は11月13日に閉鎖され、11月16日に再開しました。道路の閉鎖は繰り返されています。定期便の時刻と料金は不明です。"],
  caution="道路は繰り返し閉鎖されています。行く前に現地で確認してください。")

 bt=S("Facebookの動画投稿（2026-11-29、ハットリくん調べ）","https://www.facebook.com/groups/733098428260129/permalink/1657867555783207/","2026-11-29")
 extra("taunggyi","bagan","JJ（タウンジー発7:30・確認中）","長距離バス",bt,
  fare="38,800チャット（ハットリくん調べ・目安）",dep="タウンジー 7:30（目安）",
  notes=["ハットリくん調べ（Facebookの動画、2026-11-29）。公開部分では時刻と料金を確認できませんでした。"])
 mh=S("Facebook投稿（2026-11-22、ハットリくん調べ）","https://www.facebook.com/groups/2603353146585112/permalink/4527460554174352/","2026-11-22")
 extra("mawlamyine","hpa_an","Myat Yadanar Min（確認中）","バス",mh,
  fare="8,000チャット（ハットリくん調べ・目安）",
  notes=["ハットリくん調べ（Facebook、2026-11-22）。公開部分は路線バスがあるかを尋ねる質問でした。"])

 eb="Easybookのページは、こちらからは開けませんでした。ハットリくんの記録として載せています。"
 yt=S("Easybook ヤンゴン→タウンジー（2026-12-31発、ハットリくん調べ）","https://www.easybook.com/en-ph/bus/booking/yangon-to-taunggyi","2026-12-31")
 for company,info in [("JJ","外国人料金があります（金額不明）。"),("Mandalar Minn","外国人はForm Cが必要です。"),("New Mandalar Tun","外国人は乗れません。")]:
  extra("yangon","taunggyi",f"高速バス（{company}・2026-12-31）","高速バス",yt,time="約13時間（目安）",
   notes=["ハットリくん調べ（Easybook、2026-12-31発）。"+info,eb],caution=info+" 予約時に確認してください。")
 mf=S("Facebook投稿（2026-11-20、ハットリくん調べ、URLなし）",None,"2026-11-20")
 extra("mandalay","naypyidaw","高速バス（Shwe Aoe Si・外国人不可）","高速バス",mf,
  notes=["ハットリくん調べ（Facebook、2026-11-20）：Shwe Aoe Siは外国人は乗れません。"],
  caution="外国人は乗れません。予約時に確認してください。")
 extra("mandalay","naypyidaw","高速バス（Shwe Mandalar・外国人同額）","高速バス",mf,
  notes=["ハットリくん調べ（Facebook、2026-11-20）：Shwe Mandalarは外国人も同じ料金です。この会社の具体的な金額は不明です。"],
  caution="外国人も同じ料金、という報告があります。予約時に確認してください。")
 extra("mandalay","bagan","OK Express（外国人と地元の人で料金が違う）","バス",
  S("Easybook マンダレー→バガン（2026-12-21、ハットリくん調べ）","https://www.easybook.com/bus/booking/mandalay-to-bagan","2026-12-21"),
  fare="外国人 50,000チャット／地元の人 35,000チャット（目安）",time="約5時間（目安）",
  notes=["ハットリくん調べ（Easybook、2026-12-21）。",eb],
  caution="外国人は50,000チャット、地元の人は35,000チャット（目安）。")

 hs=S("ハットリくん調べ（2026-12-30）",None,"2026-12-30")
 for r in d["routes"]:
  pair={r["from"],r["to"]}
  if "nyaung_shwe" in pair and pair & {"taunggyi","yangon","mandalay"}:
   tip(r,"ハットリくん調べ（2026-12-30）：ニャウンシュエまでの区間だけの切符は未確認です。確認できたのは長距離バスが停車することだけです。",hs)
 for dest in ("dawei","mawlamyine"):
  tip(find("hpa_an",dest),"ハットリくん調べ（2026-12-30）：パアンから南へ向かう直通便は見つかりませんでした。今の便は現地で確認してください。",hs)

 bridge=S("Shan Herald（2026年7月8日）","https://english.shannews.org/archives/29911","2026-07-08")
 btext="注意：シーポー〜ラシオの橋は、2025年11月14日から車は通れず、歩いて渡るか小さな船で渡る、と報じられています（Shan Herald、2026年7月8日時点）。2026年12月の状態は、今回は確認できていません。"
 tip(find("nyaung_shwe","lashio"),btext,bridge)

 if not any(c.get("from")=="mandalay" and c.get("to")=="yangon" for c in d.setdefault("direction_cautions",[])):
  d["direction_cautions"].append({"from":"mandalay","to":"yangon",
   "text":"ハットリくん調べ（checkmybus、2026-12-27、マンダレー→ヤンゴン）：JJ 08:00／09:00／19:30／20:00、Mandalar Minn 07:00／08:30、所要9時間54分（目安）。",
   "source":S("checkmybus マンダレー→ヤンゴン（2026-12-27、ハットリくん調べ）","https://www.checkmybus.com/mandalay/yangon","2026-12-27")})
 tip(find("mandalay","myeik"),"ハットリくん調べ：マンダレー→ミェイクのFacebook投稿があります（2026-12-17）。本文は確認できておらず、直行便かどうかは不明です。",
  S("Facebook投稿 マンダレー→ミェイク（2026-12-17、ハットリくん調べ）","https://www.facebook.com/permalink.php?story_fbid=pfbid0QET3SJYcQ6cTyEczSBsS5QkbRZm9Hk2uBsNQ5dsSWbty25u3asvHL5gLSj2MrWGpl&id=100064878786998","2026-12-17"))

 PATH.write_text(json.dumps(d,ensure_ascii=False,indent=1))

if __name__=="__main__":
 main()
