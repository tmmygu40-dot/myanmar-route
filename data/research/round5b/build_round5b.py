#!/usr/bin/env python3
# ミャンマー路線 第5b弾：ハットリくんの情報を原典で確認（デルタ6町）
# cd /workspace/myanmar-route-research5b && python3 build_round5b.py
import json, os, urllib.parse
HERE=os.path.dirname(os.path.abspath(__file__))
CHECKED="2026-12-29"
OLD="古い情報です。今の運行・料金とは違う可能性があります。"
app=json.load(open(os.path.join(HERE,"baseline_round5b.json"),encoding="utf-8"))
JA={p["id"]:p["ja"] for p in app["places"]}
EN={"yangon":"Yangon","mandalay":"Mandalay","wakema":"Wakema","myaungmya":"Myaungmya","maubin":"Maubin","pyapon":"Pyapon","bogale":"Bogale","labutta":"Labutta","pathein":"Pathein"}
places=[];stops=[];routes=[];corrections=[];log=[]

def mm(a,b):
 q=urllib.parse.urlencode(dict(sourceId=EN[a],destinationId=EN[b],departureDate="2026-12-30",numberOfSeats=1,isForeigner="false",searchType="express"))
 return {"name":f"MMBusTicket「{JA[a]}→{JA[b]}」（2026-12-30発の予約掲載）",
         "url":"https://www.mmbusticket.com/main/search?"+q,"checked":CHECKED,"date":CHECKED}

KIC={"name":"KIC News「ダゴン・エーヤーのバスターミナルで仲買人などが規定より高い料金を要求」（2025-05-30）",
 "url":"https://kicnews.org/2025/05/"+urllib.parse.quote("ရန်ကုန်မြို့-ဒဂုံဧရာအဝေ")+"/",
 "checked":CHECKED,"date":"2025-05-30"}

def tip(text,src):
 t={"text_ja":text,"source":src,"checked":CHECKED}
 if src.get("date"):t["date"]=src["date"]
 return t

def add(frm,to,title,fare,time,departure,notes,src,vstatus="不明",tk=None,boarding=None,tips=None,caution=None):
 existing=any({r["from"],r["to"]}=={frm,to} for r in app["routes"])
 notes=list(notes)
 if vstatus=="古い情報" and OLD not in notes:notes.append(OLD)
 o={"title":title,"steps":[{"from":departure or JA[frm],"to":JA[to],"mode":"長距離バス","fare":fare,"time":time,"depart":None}],
    "fare":fare,"time":time,"departure":departure,"notes":notes,"caution":caution,
    "sources":[src],"status":"目安","checked":CHECKED,"verification_status":vstatus,
    "ticket":tk or {"where_to_buy":None,"how":None,"advance_needed":None,"notes":"切符の買い方は出典に書かれていない。","source":[src]},
    "boarding_stops":boarding or [],"verification_evidence":[src]}
 flag="correction" if existing else "new"
 if existing:o["flag"]="correction"
 same=next((r for r in routes if r["from"]==frm and r["to"]==to),None)
 if same:
  same["options"].append(o);same["tips"].extend(tips or [])
 else:
  r={"from":frm,"to":to,"both":False,"flag":flag,"options":[o],"tips":list(tips or [])}
  if existing:r["merge_note"]="既存の同じ区間に、この情報を追加する。重複する路線として別に登録しない。"
  routes.append(r)

def booking(frm,to,op,dep,arr,price,time,itinerary,foreign=None):
 src=mm(frm,to)
 fare=f"{price:,}チャット（2026-12-30発）"
 notes=[f"運行会社：{op}。MMBusTicketに2026-12-30発の便として掲載。",
        f"{JA[frm]} {dep}発 → {JA[to]} 翌日{arr}着（到着は予定）。時刻・料金は目安です。",
        "予約サイトに表示された経由地："+itinerary+"。",
        "毎日運行しているかどうかは、この掲載だけでは確認できません。"]
 ft=None
 if foreign:
  ft=f"{JA[frm]}→{JA[to]}の{op}には、MMBusTicketで「外国人不可」（{foreign}）と表示されています。外国人は別の行き方を用意するか、事前に確認してください。"
 else:
  notes.append("この方向の掲載には外国人不可の表示はありませんでしたが、外国人が利用できるという記載もありません。予約前に確認してください。")
 tk={"where_to_buy":"MMBusTicket","how":"オンラインで便と座席を選ぶ画面があります。","advance_needed":None,
     "notes":[ft] if ft else [],"source":[src]}
 add(frm,to,f"長距離バス（{op}）",fare,time,JA[frm],notes,src,tk=tk,
     tips=[tip(ft,src)] if ft else [],caution=ft)

claims=[]
def claim(town,text,result,detail,src=None):
 e={"town":town,"claim":text,"result":result,"url":src["url"] if src else None,
   "date":src.get("date") if src else None,"checked":CHECKED,"detail":detail}
 claims.append(e)
 log.append({"town":town,"checked":CHECKED,"result":f"{result}：{text}。{detail}",
             "claim":text,"verification":result,"url":e["url"],"date":e["date"]})

def save():
 data={"meta":{"title":"ミャンマー路線 追加調査データ 第5b弾（デルタ6町の情報確認）","checked":CHECKED,
   "note":"第5弾と同じ形。料金・時間はすべて目安。方向が出典で片方向だけ確認できたものは both=false。",
   "merge_reverse_routes":True,"preserve_direction":True},
   "places":places,"stops":stops,"routes":routes,"corrections_to_existing":corrections,
   "verification_log":log,"common_problems":[]}
 tmp=os.path.join(HERE,"routes_new.json.tmp")
 with open(tmp,"w",encoding="utf-8") as f:json.dump(data,f,ensure_ascii=False,indent=1)
 os.replace(tmp,os.path.join(HERE,"routes_new.json"))

MMT="Myat Mandalar Tun Express"
GM="Golden Mandalay Express"
G_MDY="マンダレー → ヤンゴン → ダゴン・エーヤー（ヤンゴン） → マウビン → チャイクラッ → ピャポン"
G_PYA="ピャポン → チャイクラッ → マウビン → ダゴン・エーヤー（ヤンゴン） → ヤンゴン → マンダレー"
B_MDY="マンダレー → ヤンゴン → ダゴン・エーヤー（ヤンゴン） → ピャポン → ボガレ"
B_BOG="ボガレ → ピャポン → ヤンゴン → マンダレー"
save()

# 1. ワケーマ
claim("wakema","ヤンゴン発は13時頃まで（Facebookグループ、2026年10月）、所要5〜7時間","not found",
 "該当するFacebookグループの投稿、13時頃までの出発、5〜7時間を示す原典は見つからなかった。アプリには追加しない。")
save()

# 2. ミャウンミャ
kictip="2025年5月のKIC Newsは、ダゴン・エーヤーのターミナルで仲買人などが規定より高い金額を求めたと報じました。記事によると、事前にバスの窓口へ電話しておけば通常の運賃で買えると、ターミナルの職員が乗客に話していました。"
add("yangon","myaungmya","旅客バス（ဧရာဝတီသား／Ayeyarwady Thar）",None,None,
 "ダゴン・エーヤー・ハイウェイ・バスステーション（ラインタヤー）",
 ["2025年5月のKIC News：ヤンゴン〜ミャウンミャを走るဧရာဝတီသား（Ayeyarwady Thar）のバス窓口が、ラインタヤーのダゴン・エーヤー長距離バスターミナルにあった。",
  "料金・出発時刻・所要時間は記事にない。"],
 KIC,"古い情報",tk={"where_to_buy":"ဧရာဝတီသား（Ayeyarwady Thar）のバス窓口","how":None,"advance_needed":None,
 "notes":["2025年5月の記事の情報。"],"source":[KIC]},
 boarding=["stop_dagon_ayar"],tips=[tip(kictip,KIC)])
booking("mandalay","myaungmya",MMT,"18:00","09:00",65000,"15時間",
 "マンダレー → ヤンゴン → ダゴン・エーヤー（ヤンゴン） → ミャウンミャ","Foreigner Not Allow")
booking("myaungmya","mandalay",MMT,"13:00","02:30",65000,"13時間30分",
 "ミャウンミャ → ヤンゴン → マンダレー","Foreigner Not Allow")
claim("myaungmya","運行会社はAyeyarwady Thar（KIC News、2025年5月）、料金不明","confirmed",
 "2025-05-30のKIC Newsが、ヤンゴン〜ミャウンミャのဧရာဝတီသားのバス窓口を記載。この便の料金の記載なし。古い情報として追加。",KIC)
claim("myaungmya","所要4〜5時間","not found","KIC Newsにもほかに確認した原典にも、この所要時間はなかった。追加しない。")
save()

# 3. マウビン
booking("mandalay","maubin",GM,"18:30","10:00",55000,"15時間30分",G_MDY,"Foreign not allowed")
booking("maubin","mandalay",GM,"14:30","06:00",55000,"15時間30分",G_PYA,"Foreign not allowed")
claim("maubin","Myat Mandalar Htun Expressなどが運行","not found",
 "マウビンを走る同社の原典は見つからなかった。MMBusTicketでは別会社Golden Mandalay Expressのマンダレー〜マウビン便を確認し、そちらを追加した。",None)
claim("maubin","2026年の投稿でも料金に幅があり、確定値なし","not found","該当する2026年の投稿は見つからなかった。")
claim("maubin","パテイン発20,000チャット（2026年5月）","not found","原典が見つからなかった。追加しない。")
save()

# 4. ピャポン
booking("mandalay","pyapon",MMT,"18:00","06:00",60000,"12時間",B_MDY,"Foreigner Not Allow")
booking("mandalay","pyapon",GM,"18:30","10:00",55000,"15時間30分",G_MDY,"Foreign not allowed")
booking("pyapon","mandalay",GM,"13:30","06:00",55000,"16時間30分",G_PYA,"Foreign not allowed")
booking("pyapon","mandalay",MMT,"14:00","01:00",60000,"11時間",B_BOG)
claim("pyapon","Golden Mandalay Express、ピャポン13:30発→ヤンゴン18:00着（MMBusTicket）","partly",
 "MMBusTicketの2026-12-30発：Golden Mandalay Express、ピャポン13:30発。行き先はヤンゴン経由のマンダレーで、翌日06:00マンダレー着。ヤンゴン18:00着の記載はなく、ピャポン→ヤンゴン単独の検索では便が表示されなかった。",mm("pyapon","mandalay"))
claim("pyapon","MMBusTicketでオンライン購入可能、外国人不可の表示","confirmed",
 "ピャポン→マンダレーのGolden Mandalay Expressに座席選択画面と「Foreign not allowed」の表示あり。外国人不可のヒントを追加。",mm("pyapon","mandalay"))
save()

# 5. ボガレ
booking("mandalay","bogale",MMT,"18:00","06:00",65000,"12時間",B_MDY,"Foreigner Not Allow")
booking("bogale","mandalay",MMT,"13:00","01:00",65000,"12時間",B_BOG)
claim("bogale","Myat Mandalar Htun Express、ボガレ発13:00、マンダレー発17:30、毎日運行（2026年5月）","partly",
 "MMBusTicketではMyat Mandalar Tun Expressと表記。同社公式サイトも同じFacebookページにリンクしている。2026-12-30発はボガレ13:00発、マンダレー18:00発。17:30と毎日運行、2026年5月の投稿は確認できなかった。",mm("mandalay","bogale"))
claim("bogale","パテイン発30,000チャット","not found","原典が見つからなかった。追加しない。")
save()

# 6. ラプッタ
claim("labutta","Chan Myae Aung VIP Express（2021〜2022年）、2026年の運行は未確認、所要6〜9時間","not found",
 "同名のFacebook個人・旅行販売ページはあったが、ラプッタ行きバス会社とは確認できなかった。既存の2022年DVB記事は別表記のချမ်းမြေအေး。所要6〜9時間も未確認。追加しない。")
save()

# 共通：ヤンゴンの出発ターミナル
claim("all","6町すべてのヤンゴン発バスはアウンミンガラーではなくダゴン・エーヤー（ラインタヤー）発","partly",
 "ミャウンミャは2025年5月のKIC Newsでダゴン・エーヤー発を確認。ミャウンミャ・マウビン・ピャポン・ボガレへ行く一部のマンダレー発バスもダゴン・エーヤーを経由するが、ヤンゴンからそこで乗れるかは不明。ワケーマとラプッタは確認できず、6町すべての排他的な出発地とはいえない。",KIC)
save()

labels={"confirmed":"確認できた","partly":"一部確認","not found":"見つからない"}
names={k:v for k,v in JA.items()};names["all"]="6町共通"
lines=["# 第5b弾：ハットリくんのデルタ6町情報の確認（2026-12-29 日本時間）","",
 "ハットリくんの回答は未確認の手がかりとして扱い、原典で確認できた内容だけを、その原典を出典として登録した。","",
 "| 町 | 情報 | 結果 | 内容 | 出典 |","|---|---|---|---|---|"]
for e in claims:
 link=f'[{e["date"]}]({e["url"]})' if e["url"] else "—"
 lines.append(f'| {names[e["town"]]} | {e["claim"]} | {labels[e["result"]]}（{e["result"]}） | {e["detail"]} | {link} |')
lines += ["","## 補足",
 "- MMBusTicketの一部の検索はアクセス回数制限（HTTP 429）で取得できなかった。繰り返し大量に取得はしていない。",
 "- 運行状況：すべての追加路線は出典1件のため「不明」、2025年のKIC Newsは「古い情報」。",
 "- Myat Mandalar Tun Express公式サイト：https://myatmandalartun.com/ （確認日2026-12-29）。ボガレ行きの時刻や毎日運行はこのトップページにはない。"]
with open(os.path.join(HERE,"notes.md"),"w",encoding="utf-8") as f:f.write("\n".join(lines)+"\n")
