#!/usr/bin/env python3
# ミャンマー路線 第5弾（エーヤワディー・デルタ6町）
# cd /workspace/myanmar-route-research5 && python3 build_round5.py
import json, os, math
HERE=os.path.dirname(os.path.abspath(__file__))
CHECKED="2026-12-29"
OLD="古い情報です。今の運行・料金とは違う可能性があります。"

def S(name,url,date=None):
    s={"name":name,"url":url,"checked":CHECKED}
    if date:s["date"]=date
    return s
def dna(i,title,date):
    return S(f"Delta News Agency「{title}」（{date}）",f"https://deltanewsagency.com/{i}/",date)

DNA_NOV=dna(61789,"エーヤワディー〜ヤンゴンの運賃値上げ","2026-11-20")
DNA_APR=dna(60165,"ティンジャン後もヤンゴン〜エーヤワディーの運賃が上昇","2026-04-20")
DNA_APR11=dna(60112,"ヤンゴン〜エーヤワディーの高速船の運賃が2倍以上に","2026-04-11")
DNA_JAN=dna(58978,"エーヤワディー〜ヤンゴンの路線バス運賃が上昇","2026-01-13")
DNA_MAUBIN=dna(62097,"マウビン〜モーラミャインジュン道路の橋と路面がひどく損傷","2026-12-10")
IWT=S("IWT公式（ミャンマー語）デルタ部門ページ（2026-12-28 更新）","https://www.iwt.gov.mm/my/delta_division","2026-12-28")
ZORMOR=S("Zormor「Wakema」（2026-11-27、内容があいまいな旅行サイト）","https://zormor.com/destinations/asia-myanmar-burma-ayeyarwady-wakema","2026-11-27")

def osm(kind,i):
    return S(f"OpenStreetMap {kind} {i}",f"https://www.openstreetmap.org/{kind}/{i}")
def ticket(where=None,src=None,how=None,adv=None,notes=None):
    return {"where_to_buy":where,"how":how,"advance_needed":adv,"notes":notes,"source":src or []}
def tip(text,src):
    t={"text_ja":text,"source":src,"checked":CHECKED}
    if src.get("date"):t["date"]=src["date"]
    return t

app=json.load(open(os.path.join(HERE,"baseline_round5.json")))
extra=[]
p4="/workspace/myanmar-route-research4/routes_new.json"
if os.path.exists(p4):extra=json.load(open(p4))["routes"]
JA={p["id"]:p["ja"] for p in app["places"]}

places=[];stops=[];routes=[];corrections=[];log=[]

def stop(id,name,name_my,lat,lng,city,kind,serves,node):
    src=osm("node",node)
    stops.append({"id":id,"name":name,"name_my":name_my,"lat":lat,"lng":lng,"city":city,"kind":kind,"type":"stop",
                  "serves":serves,"source":src,"coord_source":f"OpenStreetMap: node {node}",
                  "flag":"new","checked":CHECKED})

def add(town,frm,to,title,mode,fare,time,departure,notes,sources,vstatus="不明",tk=None,boarding=None,tips=None,both=False,flag=None):
    assert vstatus in ["不明","古い情報","運行確認","運休"]
    existing=[r for r in app["routes"] if {r["from"],r["to"]}=={frm,to} and ((r["from"]==frm) or r.get("both"))]
    if flag is None:flag="correction" if existing else "new"
    notes=list(notes)
    if vstatus=="古い情報" and OLD not in notes:notes.append(OLD)
    step={"from":departure or JA.get(frm,frm),"to":JA.get(to,to),"mode":mode,"fare":fare,"time":time,"depart":None}
    o={"title":title,"steps":[step],"fare":fare,"time":time,"departure":departure,"notes":notes,"caution":None,
       "sources":sources,"status":"目安","checked":CHECKED,"verification_status":vstatus,
       "ticket":tk or ticket(src=sources,notes="切符の買い方は出典に書かれていない。"),
       "boarding_stops":boarding or [],"verification_evidence":sources}
    if existing:o["flag"]="correction"
    same=next((r for r in routes if r["from"]==frm and r["to"]==to),None)
    if same:
        same["options"].append(o);same["tips"].extend(tips or [])
    else:
        r={"from":frm,"to":to,"both":both,"flag":flag,"options":[o],"tips":tips or []}
        if existing:
            r["merge_note"]="既存の同じ区間に、この情報を追加・置き換える。重複する路線として別に登録しない。"
        routes.append(r)

def save(town):
    data={"meta":{"title":"ミャンマー路線 追加調査データ 第5弾（エーヤワディー・デルタ）","checked":CHECKED,
                  "note":"第4弾と同じ形。料金・時間はすべて目安。flag=correction は既存路線への補足。方向が出典で片方向だけ確認できたものは both=false。","merge_reverse_routes":True},
          "places":places,"stops":stops,"routes":routes,"corrections_to_existing":corrections,
          "verification_log":log,"common_problems":[]}
    tmp=os.path.join(HERE,"routes_new.json.tmp")
    with open(tmp,"w") as f:json.dump(data,f,ensure_ascii=False,indent=1)
    os.replace(tmp,os.path.join(HERE,"routes_new.json"))

def coord_corrections():
    old=json.load(open(os.path.join(HERE,"sources/centroid_places.json")))
    nodes=json.load(open(os.path.join(HERE,"sources/centroids_osm.json")))["elements"]
    mapping={"myaungmya":264017058,"pakokku":26576197,"myanaung":26576216,"ngapudaw":13461718936,
             "nyaunglebin":26576147,"pyu":26576155,"kyauktaga":4828452174,"daik_u":4828452172,
             "letpadan":26576221,"tharrawaddy":26576143,"paungde":26576141,"shwedaung":4828213197,
             "kawhmu":11945048815,"kyaunggon":5205521076,"kungyangon":3069767222,"kayan":26576226,"hmawbi":9694019441}
    byid={n["id"]:n for n in nodes}
    current={p["id"]:p for p in app["places"]}
    for k,nid in mapping.items():
        n=byid.get(nid);p=current.get(k) or old.get(k)
        if not n or not p or n["tags"].get("place") not in ["town","city"]:continue
        lat,lng=round(n["lat"],6),round(n["lon"],6)
        dist=math.hypot((lat-p["lat"])*111,(lng-p["lng"])*111*math.cos(math.radians(lat)))
        if dist<0.05 and not (p.get("coord_approx") or p.get("coord_note")):continue
        src=osm("node",nid)
        corrections.append({"type":"coordinates","place":k,"flag":"correction",
            "route":f"{p['ja']}の地図上の位置",
            "issue":f"郡・郡区などの代表点を、町の中心（OSM place={n['tags']['place']}）に修正する。移動距離は約{dist:.1f}km。",
            "old":{"lat":p["lat"],"lng":p["lng"]},
            "new":{"lat":lat,"lng":lng,"coord_source":f"OpenStreetMap: place={n['tags']['place']} '{n['tags'].get('name:en',p.get('en'))}'（node {nid}）"},
            "sources":[src],"checked":CHECKED,"verification_status":"地図データ確認"})

# 1. ワケーマ
add("wakema","yangon","wakema","バス","バス",None,None,None,
    ["ワケーマとヤンゴンをバスが結んでいる、という短い記載だけ。乗り場・料金・時刻・所要時間は書かれていない。",
     "同じ出典は、エーヤワディー川の船は便が少ないとしているが、航路は特定していない。"],
    [ZORMOR],both=True)
log.append({"town":"wakema","checked":CHECKED,"result":"ヤンゴン〜ワケーマのバスについて、あいまいな出典1件のみ。不明。"})
coord_corrections()
save("wakema")

# 2. ミャウンミャ
stop("stop_myaungmya_bus","ミャウンミャ バスステーション","မြောင်းမြ",16.5868711,94.9253045,"myaungmya","bus","行き先・運行状況は地図データに記載なし",4845192823)
log.append({"town":"myaungmya","checked":CHECKED,"result":"町の中心座標を修正。バスターミナルを追加。パテイン〜ミャウンミャの既存情報は重複させない。ヤンゴンからの直通便の確かな詳細は未確認。"})
save("myaungmya")

# 3. マウビン
MAUBIN_TIP=tip("2026年12月10日の報道：マウビンとモーラミャインジュンを結ぶ道路のチャイッピ村（ကျိုက်ပိ）の橋と路面が大きく傷んでいる。橋の木の板が折れ、道路に大きな穴が多い。バイクがよく転ぶという話もあり、移動時間が延びる。",DNA_MAUBIN)
log.append({"town":"maubin","checked":CHECKED,"result":"マウビン〜モーラミャインジュンの道路・橋の損傷を確認。","tips":[MAUBIN_TIP]})
save("maubin")

DNA_MAUBIN_OLD=dna(36759,"マウビンなど3郡区の出入口の検問所","2023-06-08")
DNA_MAUBIN_CP=dna(56480,"マウビン郡区とヤンゴンを結ぶ道路の検問","2025-07-14")
add("maubin","yangon","maubin","旅客バス","旅客バス",None,None,None,
 ["2023年6月のDelta Newsに、マウビン〜ヤンゴンの旅客路線の運転手の証言がある。現在の運行は確認できない。",
  "料金・出発ターミナル・時刻・所要時間は記載なし。既存のヤンゴン〜マウビン情報への補足。"],
 [DNA_MAUBIN_OLD],"古い情報",both=True,
 tips=[MAUBIN_TIP,tip("マウビン郡区とヤンゴンを結ぶヤンゴン〜パテイン道路には、パンタイン（ပန်တိုင်）、X線検査所、タントビン分岐（ထန်းတပင်）などの検問所があると2025年7月に報じられた。",DNA_MAUBIN_CP)])
corrections.append({"type":"tips","flag":"correction","route":"マウビン周辺の道路（マウビン〜モーラミャインジュン）",
 "from":"yangon","to":"maubin","issue":MAUBIN_TIP["text_ja"],"sources":[DNA_MAUBIN],"checked":CHECKED,"verification_status":"不明"})
save("maubin")

# 4. ピャポン
stop("stop_pyapon_express","ピャポン 長距離バス乗り場（Pyapon Express）","ဖျာပုံ အဝေးပြေးကားဝင်း",16.3005251,95.6783859,"pyapon","bus","長距離バス乗り場。ヤンゴン便がここを発着するかは未確認",5918638189)
PY_TIPS=[
 tip("2026年11月の報道：燃料代の値上がりを理由に、ヤンゴンとエーヤワディー地域の間の運賃が上がった。地域内の町と町、町と村を結ぶ運賃も2〜3倍になったという。",DNA_NOV),
 tip("道沿いに検問所が増え、身分証の確認や、運転手・乗客への金銭要求が報告されている（2026年11月）。",DNA_NOV),
]
PY_TIPS[1]["text_ja"]="道沿いに検問所が増え、身分証の確認や、運転手・乗客への金銭要求が報告されている（2026年11月）。身分証明書を持って、時間に余裕を持って移動する。"
add("pyapon","yangon","pyapon","路線バス","バス",
    "目安 約40,000チャット〜100,000チャット近く（2026年11月）",None,None,
    ["2026年11月20日の記事は、ヤンゴン〜ヒンタダ、ヤンゴン〜ピャポン、ヤンゴン〜ミャナウンなどをまとめて、約40,000チャットから100,000チャット近くとしており、ピャポン単独の金額ではない。",
     "過去の料金（目安）：2026年1月はピャポン→ヤンゴンが最大30,000チャット、2026年4月11日はヤンゴン→ピャポンが最大70,000チャット、4月20日はピャポン→ヤンゴンが75,000チャット。",
     "ヤンゴンでの出発ターミナル、運行会社、出発時刻、所要時間は今回の出典では確認できなかった。",
     "現在の運行を示す90日以内の出典は1件のみ。"],
    [DNA_NOV,DNA_APR11,DNA_APR,DNA_JAN],"不明",
    ticket("ピャポン〜ヤンゴン便の切符売り場",[DNA_APR],
           "2026年4月の報道では、切符売り場で事前に買う必要があった。オンライン購入の可否は不明。",
           True,"2026年4月は切符が事前に売り切れることが多かった。現在も事前購入が必要かは出発前に確認。"),
    tips=PY_TIPS)
log.append({"town":"pyapon","checked":CHECKED,"result":"最近の出典はDelta News 1件のみのため不明。既存のヤンゴン〜ピャポンを補足。"})
save("pyapon")

DNA_ID=dna(60339,"エーヤワディー地域の検問所で金銭要求","2026-05-06")
pr=next(r for r in routes if r["from"]=="yangon" and r["to"]=="pyapon")
pr["tips"].append(tip("2026年5月の報道：ピャポン、デーダェ、パテインの出入口にも検問所があり、身分証がない・古いと金銭を求められたという。ピャポン出身者は、身分証がないとバスの切符を買うのも難しいと話している。",DNA_ID))
DNA_RAIN=dna(60758,"エーヤワディー地域の大雨・洪水と道路の損傷","2026-06-15")
pr["tips"].append(tip("2026年6月、ピャポン郡区アマー（အမာ）などで、大雨により道路が傷み、運賃や物価がさらに上がるのではという声が報じられた。雨季は道路状況を確認する。",DNA_RAIN))
save("pyapon")

# 5. ボガレ
boat_note="2026年4月11日の報道：ヤンゴンからボガレ、မြင်းကကုန်း、モーラミャインジュンへ高速船が運航していた。"
for dest in ["bogale","mawlamyinegyun"]:
    fare="目安 約25,000チャット（2026年4月）" if dest=="bogale" else "目安 約25,000〜26,000チャット（2026年4月）"
    add("bogale","yangon",dest,"高速船（国営以外）","船",fare,None,None,
        [boat_note,
         "モーラミャインジュンまでの航路では、ပုသိမ်သူ（Pathein Thu）、ရွှေင်စင်ကြယ်、ရွှေမော်ကျွန်း（Shwe Mawkyun）などの高速船が交替で運航していた。",
         "以前は約10,000〜12,000チャットだった。2026年4月13日は販売されたが、14日のティンジャン期間は運休すると売り場が説明していた。",
         "IWT公式によると国営のデルタ長距離航路は現在運休中。この記事の船はそれとは別の高速船で、2026年12月現在も運航しているかは不明。",
         "ヤンゴンの乗船場所、出発時刻、所要時間は出典に書かれていない。"],
        [DNA_APR11,IWT],"古い情報",
        ticket("各高速船の切符売り場（Pathein Thu などの売り場）",[DNA_APR11],
               "事前に購入できた（2026年4月）。",False,"2026年4月時点では、船の切符はバスほど混んでいなかった。"))
log.append({"town":"bogale","checked":CHECKED,"result":"高速船の情報は2026年4月のもので、90日より前。古い情報。"})
save("bogale")

for r in routes:
 if r["to"]=="bogale":
  r["tips"].append(tip("2026年4月の報道：ボガレとモーラミャインジュンの住民は、ヤンゴンからの物資輸送に主に船を使い、陸路より水路に頼っている。",DNA_APR11))
save("bogale")
save("labutta")
DVB_LAB=S("DVB Burmese「ラプッタ発ヤンゴン行き旅客車が転覆」（2022-05-21）","https://burmese.dvb.no/post/534590","2022-05-21")
add("labutta","labutta","yangon","旅客バス（ချမ်းမြေအေး）","旅客バス",None,None,None,
 ["2022年5月のDVB報道：ချမ်းမြေအေး（チャンミェエー）の旅客車がラプッタ〜ヤンゴン間を運行していた。その日の車両はミャウンミャの手前で転覆した。ミャウンミャで乗降できるかは不明。",
  "料金・乗り場・出発時刻・所要時間は記載なし。ヤンゴン発の逆方向も同じ会社が運行していたかは不明。",
  "既存のヤンゴン〜ラプッタ情報への補足。"],
 [DVB_LAB],"古い情報",flag="correction")
log.append({"town":"labutta","checked":CHECKED,"result":"2022年のDVBでラプッタ〜ヤンゴンの旅客車の運行者名を確認。パテイン〜ラプッタの確かな公共交通情報は見つからず。"})
save("labutta")

print(json.dumps({"places":len(places),"stops":len(stops),"routes":len(routes),
 "options":sum(len(r["options"]) for r in routes),"corrections":len(corrections)},ensure_ascii=False))
