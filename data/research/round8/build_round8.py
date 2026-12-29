#!/usr/bin/env python3
# 第8弾。使い方: python3 build_round8.py
import json, os
HERE=os.path.dirname(os.path.abspath(__file__))
C="2026-12-29"

def S(name, url, date=None):
    s={"name":name,"url":url,"checked":C}
    if date: s["date"]=date
    return s

def mmb(a,b):
    from urllib.parse import quote
    url=("https://www.mmbusticket.com/main/search?sourceId="+quote(a)+
         "&destinationId="+quote(b)+"&departureDate=2026-12-30&numberOfSeats=1&isForeigner=false&searchType=express")
    return S(f"MMBusTicket「{a}→{b}」（2026-12-30発の予約掲載）", url, "2026-12-29")

HC=S("High Class Express 公式サイト（行き先一覧と連絡先）","https://www.highclassexpress.com/")
HC_MG=S("High Class Express 予約サイト Mandalay→Mogok（2026-12-30発）","https://expressticket.innoveller.com/operator/highclass?nationality=local&sourceId=618&destinationId=617&departureDate=2026-12-30&numberOfTravellers=1","2026-12-29")
HC_YG=S("High Class Express 予約サイト Yangon→Gangaw（2026-12-30発、便なし）","https://expressticket.innoveller.com/operator/highclass?nationality=local&sourceId=137&destinationId=459&departureDate=2026-12-30&numberOfTravellers=1","2026-12-29")
DVB=S("DVB「ရွှေဘို-မန္တလေး ကားလမ်းပိုင်း စစ်ရေးအခြေအနေကြောင့် ယာဉ်စီးခနှင့် ကုန်တင်ခ မြင့်တက်」（2026-12-17）","https://burmese.dvb.no/post/927172","2026-12-17")
KAL=S("Eleven Media「Military Regains Full Control of Kalewa–Yagyi–Monywa Road, Reopens Key India–Myanmar Trade Route」（2026-07-08）","https://elevenmyanmar.com/news/military-regains-full-control-of-kalewa-yagyi-monywa-road-reopens-key-india-myanmar-trade-route","2026-07-08")
WV_MDY=S("Wikivoyage「Mandalay」（乗り合いピックアップの記載、更新は古い）","https://en.wikivoyage.org/wiki/Mandalay")
MM_ROUTES=S("Mandalar Minn Express 公式 Routes","https://www.mandalarminn.com.mm/page/routes")
ELITE=S("Elite Express 公式 Today Trips","https://www.eliteexpressmyanmar.com/mm/today-trips-mm")
FB_YEN=S("Facebookグループの投稿（ハットリくん確認）","https://www.facebook.com/groups/829391174360310/permalink/2179048579394556/")

JA={
 "yangon":"ヤンゴン","mandalay":"マンダレー","magway":"マグウェ","minbu":"ミンブ","yenangyaung":"イェナンジャウン",
 "sagaing":"ザガイン","taze":"タゼー","salin":"サリン","chauk":"チャウッ","taungdwingyi":"タウンドウィンジー",
 "aunglan":"アウンラン","myingyan":"ミャインジャン","mogok":"モゴック","amarapura":"アマラプラ","shwebo":"シュエボ",
 "monywa":"モンユワ","kalewa":"カレーワ","gangaw":"ガンゴー",
}

places=[
 {"id":"taze","ja":"タゼー","my":"တန့်ဆည်","en":"Taze","kind":"town","region":"ザガイン地域",
  "aliases":["Taze","Tantse"],"lat":22.944071,"lng":95.373607,
  "coord_source":"OpenStreetMap Nominatim: node 4813343986 「Taze;တန့်ဆည်မြို့」"},
 {"id":"salin","ja":"サリン","my":"စလင်း","en":"Salin","kind":"town","region":"マグウェ地域",
  "aliases":["Salin","Salin, Magway"],"lat":20.577200,"lng":94.659363,
  "coord_source":"OpenStreetMap Nominatim: relation 19647418 「စလင်း」（town）"},
]

routes=[]
def add(a,b,title,mode,fare,time,dep,depart,notes,sources,status="不明",caution=None,phones=None):
    o={"title":title,"steps":[{"from":JA[a],"to":JA[b],"mode":mode,"fare":fare,"time":time,"depart":depart}],
       "fare":fare,"time":time,"departure":dep,"notes":notes,"caution":caution,"sources":sources,
       "status":"目安","checked":C,"verification_status":status,
       "ticket":{"where_to_buy":None,"how":None,"advance_needed":None,"notes":["切符の買い方は未確認です。"],"source":[]},
       "boarding_stops":[],"verification_evidence":sources}
    if phones: o["operator_phones"]=phones
    routes.append({"from":a,"to":b,"both":False,"flag":"new","options":[o],"tips":[]})

FN="多くの便に「Foreigner Not Allowed（外国人不可）」や国民登録証（NRC）の表示があります。便ごとに確認してください。"

add("yangon","magway","高速バス（MMBusTicketの掲載・複数社）","バス","40,000〜60,000チャット","約10時間〜14時間30分","ヤンゴン（乗り場は便による）",None,
 ["2026-12-30発の掲載は17便。料金は40,000〜60,000チャット。",
  "例：05:30 Kaung Myat Thar Express 45,000、07:35 Golden Mandalay Express VIP 60,000、19:30 Khaing Mandalay Express 40,000。",
  "Mandalar Minn公式の路線一覧にはヤンゴン〜マグウェ（カンビャ経由、ナットマウ経由）がありますが、2026-12-30発の予約検索では便が見つかりませんでした。",
  FN],
 [mmb("Yangon","Magway"), MM_ROUTES], caution=FN)

add("mandalay","magway","高速バス（MMBusTicketの掲載）","バス","40,000〜55,000チャット","約7時間〜10時間","マンダレー", "08:00",
 ["2026-12-30発の掲載は3便。",
  "08:00 Golden Mandalay Express、ファーストクラス40,000チャット、アッパークラス55,000チャット、約7時間。経路はマンダレー〜チャウパダウン〜イェナンジャウン〜マグウェ〜ミンブ。",
  "17:30 Mya Palae Express 40,000チャット、約10時間。",
  "NRCの表示があります。"],
 [mmb("Mandalay","Magway")])

add("yangon","minbu","高速バス（MMBusTicketの掲載・複数社）","バス","45,000〜60,000チャット","約11時間〜15時間","ヤンゴン（乗り場は便による）",None,
 ["2026-12-30発の掲載は9便。",
  "07:35 Golden Mandalay Express VIP 60,000チャット、約11時間。経路はヤンゴン〜マグウェ〜ミンブ。",
  "Facebook投稿の「Shwe Mandalay Express」07:35 VIP 70,000チャットとは、会社名も料金も違います。同じ会社とはしていません。",
  FN],
 [mmb("Yangon","Minbu")], caution=FN)

add("mandalay","minbu","高速バス（Golden Mandalay Express・ミンブまで）","バス","40,000〜55,000チャット","表示は約7時間（マグウェ方面の便）","マンダレー","08:00",
 ["2026-12-30発の掲載は2便。Golden Mandalay Express 08:00。ファーストクラス40,000チャット、アッパークラス55,000チャット。",
  "経路はマンダレー〜チャウパダウン〜イェナンジャウン〜マグウェ〜ミンブ。表示時間は便全体のものです。",
  "NRCの表示があります。"],
 [mmb("Mandalay","Minbu")])

add("yangon","yenangyaung","高速バス（Lin Htet Kyal・MMBusTicket）","バス","45,000チャット","約13時間","ヤンゴン（乗り場は不明）","18:00",
 ["MMBusTicketの2026-12-30発に、Lin Htet Kyal 18:00発、45,000チャット、約13時間の掲載があります。",
  "Facebook投稿（ハットリくん確認）も Lin Htet Kyal Express 18:00発ですが、料金は50,000チャットで、投稿によって少し違うとのことです。",
  "同じ会社・同じ出発時刻が、別々の最近の出典に出ているため、この便は運行確認にしています。料金は出典で違います。",
  "同じ検索には Nan Htike Taw Win、Tun Ayar Express、Shwe Sin Express の便もあります（45,000〜55,000チャット）。",
  "NRCと、区や警察の推薦状の表示があります。"],
 [mmb("Yangon","Yenangyaung"), FB_YEN], status="運行確認",
 caution="NRCと推薦状が必要と表示されています。")

add("mandalay","yenangyaung","高速バス（Golden Mandalay Express・イェナンジャウン経由）","バス","40,000〜55,000チャット","表示は約7時間（マグウェ方面の便）","マンダレー","08:00",
 ["2026-12-30発の掲載は2便。Golden Mandalay Express 08:00。経路はマンダレー〜チャウパダウン〜イェナンジャウン〜マグウェ〜ミンブ。",
  "表示時間は便全体のものです。イェナンジャウンまでの時間は確認できていません。",
  "NRCの表示があります。"],
 [mmb("Mandalay","Yenangyaung")])

add("yangon","sagaing","高速バス（MMBusTicketの掲載・複数社）","バス","45,000〜75,000チャット","約11時間〜21時間","ヤンゴン（乗り場は便による）",None,
 ["2026-12-30発の掲載は10便。ザガインを通るモンユワ方面やイェーウー方面の便です。",
  "例：17:00 Myat Mandalar Tun Express 50,000チャット、経路はヤンゴン〜マンダレー〜ザガイン、約11時間。",
  "17:00 Tat Nay Won の普通45,000チャット、VIP 55,000チャット。経路はヤンゴン〜ザガイン〜モンユワ。",
  FN],
 [mmb("Yangon","Sagaing")], caution=FN)

add("yangon","taze","高速バス（Jing Hpaw Thu Express）","バス","90,000チャット","約23時間30分","ヤンゴン（乗り場は不明）","16:00",
 ["2026-12-30発の掲載は1便。16:00発、VIP、90,000チャット。",
  "経路：ヤンゴン〜シュエボ〜セイッククン〜ムーカンジー〜コウッカウン〜タピャカウン〜ニャウンラー〜イェーウー〜ポンナカー〜タゼー。",
  "シュエボを通りますが、この料金はタゼーまでの表示です。"],
 [mmb("Yangon","Taze")])

add("yangon","salin","高速バス（MMBusTicketの掲載）","バス","50,000〜60,000チャット","約12時間30分〜13時間30分","ヤンゴン（乗り場は便による）",None,
 ["2026-12-30発の掲載は3便。",
  "16:30 Shwe Pyi Hein VIP 60,000チャット。経路はヤンゴン〜マグウェ〜ミンブ〜サリンなど。",
  "18:00 Nan Htike Taw Win VIP 60,000チャット。",
  FN],
 [mmb("Yangon","Salin")], caution=FN)

add("mandalay","salin","高速バス（Mya Palae Express・サリン経由）","バス","40,000チャット","表示は約10時間（便全体）","マンダレー","17:30",
 ["2026-12-30発の掲載は1便。17:30発、40,000チャット。",
  "経路：マンダレー〜チャウパダウン〜マグウェ〜サリン〜シンビュージュン。表示時間は便全体です。",
  "NRCの表示があります。"],
 [mmb("Mandalay","Salin")])

add("yangon","chauk","高速バス（MMBusTicketの掲載）","バス","40,000チャット","約11時間〜14時間","ヤンゴン（乗り場は便による）",None,
 ["2026-12-30発の掲載は2便。どちらも40,000チャット。",
  "17:00 Ngwe Taunggyi、約11時間。18:00 Wai Phyo Aung Express、約14時間。",
  "経路はヤンゴン〜チャウパダウン〜チャウッ〜セイッピュー方面。",
  "NRCと推薦状の表示があります。"],
 [mmb("Yangon","Chauk")])

add("yangon","taungdwingyi","高速バス（MMBusTicketの掲載）","バス","40,000〜45,000チャット","約10時間〜11時間30分","ヤンゴン（乗り場は便による）",None,
 ["2026-12-30発の掲載は2便。",
  "06:30 Kaung Myat Thar Express 45,000チャット、約11時間30分。",
  "19:30 Khaing Mandalay Express 40,000チャット、約10時間。経路はヤンゴン〜タウンドウィンジー〜マグウェ。",
  "Elite Expressの当日便一覧には、タウンドウィンジー→ヤンゴン 17:30発、エコノミー40,000チャットがありました。向きが逆なので、この行き方の運行確認には使っていません。"],
 [mmb("Yangon","Taungdwingyi"), ELITE])

add("yangon","aunglan","高速バス（MMBusTicketの掲載・複数社）","バス","25,000〜35,000チャット","約7時間30分〜12時間","ヤンゴン（乗り場は便による）",None,
 ["2026-12-30発の掲載は10便。料金は25,000〜35,000チャット。",
  "例：07:30 New Asia 25,000チャット、07:00 Gandawun Thit Express 30,000チャット、08:30 Thiri Yadanar VIP 35,000チャット。",
  "ピィ経由の便があります。",
  "一部の便に外国人不可やNRCの表示があります。"],
 [mmb("Yangon","AungLan")])

add("yangon","myingyan","高速バス（MMBusTicketの掲載・複数社）","バス","55,000〜65,000チャット","約9時間〜14時間30分","ヤンゴン（乗り場は便による）",None,
 ["2026-12-30発の掲載は7便。",
  "07:00 Ngwe Lamin Express VIP 65,000チャット、約9時間。",
  "07:00 Mahar Express 55,000チャット、約10時間。",
  "経路はヤンゴン〜マライン〜タウンター〜ミャインジャン方面。",
  FN],
 [mmb("Yangon","Myingyan")], caution=FN)

add("mandalay","mogok","小型車（Sein Nan Soe）","小型車","80,000チャット","約8時間","マンダレー","07:00",
 ["MMBusTicketの2026-12-30発に、Sein Nan Soe の小型車、07:00発、80,000チャット、約8時間、マンダレー〜モゴックの掲載があります。",
  "NRCの表示があります。",
  "以前の高い料金（2025年11月の1人800,000チャット）とは別の掲載です。"],
 [mmb("Mandalay","Mogok")])

add("mandalay","mogok","バス（High Class Expressの予約サイト・Min Mahar Express）","バス","90,000チャット","表示は約21時間（ヤンゴンからの便全体）","表示の出発は04:30",
 "04:30",
 ["マンダレー→モゴックの検索に、04:30発、90,000チャットの掲載がありました。",
  "便の経路表示は「Yangon-Naypyitaw-Mandalay(Highway)-Madaya-…-Mogok」で、ヤンゴンから来る便です。04:30がマンダレー出発とは限りません。",
  "到着表示は翌日16:00。",
  "外国人不可、NRC必要、NRCの種類は連絡して確認、と表示されています。",
  "同じサイトのヤンゴン→モゴックは19:00発、150,000チャットでした。"],
 [HC_MG], caution="外国人不可の表示があります。")

add("mandalay","amarapura","乗り合いピックアップ（8番）","乗り合いピックアップ","通常1人500チャット（古い記載）",None,"マンダレー中心部の市場（84番通りと29番通り）",None,
 ["Wikivoyageのマンダレー：中心部からアマラプラへ、マンダレー〜ザガイン道路沿いに8番の乗り合いピックアップが走るとあります。",
  "料金は通常1人500チャットという古い記載です。今の料金ではありません。",
  "古い情報です。"],
 [WV_MDY], status="古い情報")

# phones for High Class on Gangaw route
hc_phones=[]
for label,num,tel in [
  ("ヤンゴン アウンミンガラー","09420225777","+959420225777"),
  ("ヤンゴン アウンミンガラー","09420225888","+959420225888"),
  ("ヤンゴン アウンミンガラー","09793211170","+959793211170"),
  ("ガンゴー窓口（Gantgaw）","09 427212913","+959427212913"),
]:
  hc_phones.append({"operator":"High Class Express","label":label,"phone":num,"tel":tel,
                    "source":HC,"checked":C})

updates=[]
def tip(a,b,text,src):
  t={"text_ja":text,"source":src,"checked":C}
  if src.get("date"): t["date"]=src["date"]
  updates.append({"type":"tip","from":a,"to":b,"tip":t})

detour=("DVB（2026年12月17日）：マンダレー〜シュエボは、以前は3〜4時間でしたが、戦闘のため直行できず、"
        "ザガイン〜アウトウ分岐〜モンユワ〜ミンムー〜ティーサウン、またはアラドー〜ナウンジーアイン〜デパイェイン〜ムーカンジー〜セイッククン方面の回り道になり、"
        "丸一日、または1泊2日かかると報じられました。料金は以前の35,000〜50,000チャットから、65,000、90,000、100,000チャット程度まで上がったとされています（目安）。"
        "12月28日時点でもシュエボ〜マンダレー道路は再開していないとの警告があります。")
tip("mandalay","shwebo",detour,DVB)
tip("yangon","shwebo","DVB（2026年12月17日）：シュエボへは直行のザガイン〜ウェットレ経由が使えず、モンユワ・ミンムー方面などの回り道になっていると報じられました。ヤンゴンからの直行便も、出発前に道路を確認してください。",DVB)
tip("yangon","gangaw","High Class Express公式サイトの行き先一覧にガンゴーがあります。ただし予約サイトでは、2026-12-29、12-30、12-31、2027-01-02発のヤンゴン→ガンゴーは便が見つかりませんでした。Facebook投稿の15:00発・180,000チャットは、公式予約では確認できていません。",HC)
tip("monywa","kalewa","Eleven Media（2026年7月8日）：カレーワ〜ヤギ〜モンユワ道路は7月7日に再開し、民間の移動も戻ったと報じられました。バスの時刻・料金は書かれていません。モンユワ〜カレーワの急行船の運休表示は変えていません。",KAL)
tip("yangon","yenangyaung","料金の違い：Facebook投稿は50,000チャット、MMBusTicketの2026-12-30発は45,000チャットです。どちらも目安です。",mmb("Yangon","Yenangyaung"))

route_phones=[{"from":"yangon","to":"gangaw","phones":hc_phones}]

data={
 "meta":{"title":"ミャンマー路線 追加調査データ 第8弾（中部の町）","checked":C,
         "note":"料金・時間はすべて目安。既存の運休・危険の表示は解除しない。","preserve_direction":True},
 "places":places,"stops":[],"routes":routes,"corrections_to_existing":[],"verification_log":[],
 "common_problems":[],
 "option_updates":updates,
 "route_phone_updates":route_phones,
}
json.dump(data, open(os.path.join(HERE,"routes_new.json"),"w"), ensure_ascii=False, indent=1)
print("places",len(places),"routes",len(routes),"options",sum(len(r["options"]) for r in routes),"tips",len(updates))
