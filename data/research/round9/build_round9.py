#!/usr/bin/env python3
import json
from pathlib import Path

CHECKED = "2026-12-29"
MM = "https://www.mmbusticket.com/main/search?sourceId={src}&destinationId={dst}&departureDate=2026-12-30&numberOfSeats=1&isForeigner=false&searchType=express"

def src(name, url, date="2026-12-29"):
    return {"name": name, "url": url, "checked": CHECKED, "date": date}

def mm(src_name, dst_name, label):
    return src(f"MMBusTicket「{label}」（2026-12-30発の予約掲載）", MM.format(src=src_name, dst=dst_name))

def sme(town, label):
    return src(f"Shwe Mandalar Express 予約サイト {label}（2026-12-30発）",
               f"https://shwemandalarexpress.com.mm/buses/Yangon/{town}?departureDate=2026-12-30&passenger=local&seat=1")

def opt(title, frm, to, mode, fare, time, departure, notes, sources, status, caution=None):
    return {
        "title": title,
        "steps": [{"from": frm, "to": to, "mode": mode, "fare": fare, "time": time, "depart": departure}],
        "fare": fare,
        "time": time,
        "departure": departure,
        "notes": notes,
        "caution": caution,
        "sources": sources,
        "status": "目安",
        "checked": CHECKED,
        "verification_status": status,
        "ticket": {"where_to_buy": None, "how": None, "advance_needed": None, "notes": ["切符の買い方は未確認です。"], "source": []},
        "boarding_stops": [],
        "verification_evidence": sources,
    }

NRC = "多くの便に「Foreigner Not Allowed（外国人不可）」や国民登録証（NRC）の表示があります。便ごとに確認してください。"

places = [
  {"id":"kawkareik","ja":"コカレイッ","my":"ကော့ကရိတ်","en":"Kawkareik","kind":"town","region":"カイン（カレン）州","aliases":["Kawkareik","Kawkarike","コウカレイッ"],"lat":16.555531,"lng":98.23996,"coord_source":"OpenStreetMap Nominatim: node 3888608257 「ကော့ကရိတ်မြို့」"},
  {"id":"kyaukkyi","ja":"チャウチー","my":"ကျောက်ကြီး","en":"Kyaukkyi","kind":"town","region":"バゴー地域","aliases":["Kyaukkyi","Kyauk Kyi"],"lat":18.32733,"lng":96.76947,"coord_source":"OpenStreetMap Nominatim: node 4828224412 「ကျောက်ကြီး」"},
  {"id":"hopong","ja":"ホーポン","my":"ဟိုပုံး","en":"Hopong","kind":"town","region":"シャン州","aliases":["Hopong","Hopong"],"lat":20.7946278,"lng":97.1723822,"coord_source":"OpenStreetMap Nominatim: node 4163387295 「ဟိုပုံး」"},
  {"id":"pekon","ja":"ペコン","my":"ဖယ်ခုံ","en":"Pekon","kind":"town","region":"シャン州","aliases":["Pekon"],"lat":19.8687118,"lng":97.0053025,"coord_source":"OpenStreetMap Nominatim: node 820844921 「ဖယ်ခုံမြို့」"},
  {"id":"pinlaung","ja":"ピンラウン","my":"ပင်လောင်း","en":"Pinlaung","kind":"town","region":"シャン州","aliases":["Pinlaung"],"lat":20.1230034,"lng":96.7821404,"coord_source":"OpenStreetMap Nominatim: node 4799637309 「ပင်လောင်းမြို့」"},
  {"id":"palaw","ja":"パロー","my":"ပုလော","en":"Palaw","kind":"town","region":"タニンダーリ地域","aliases":["Palaw","Palaw"],"lat":12.974613,"lng":98.6469248,"coord_source":"OpenStreetMap Nominatim: node 2658864301 「ပုလောမြို့」"},
  {"id":"shwegyin","ja":"シュエジン","my":"ရွှေကျင်","en":"Shwegyin","kind":"town","region":"バゴー地域","aliases":["Shwegyin","Shwekyin"],"lat":17.9230219,"lng":96.8781686,"coord_source":"OpenStreetMap Nominatim: node 2683141095 「ရွှေကျင်」"},
  {"id":"thandaunggyi","ja":"タンダウジー","my":"သံတောင်ကြီး","en":"Thandaunggyi","kind":"town","region":"カイン（カレン）州","aliases":["Thandaunggyi","Thandaung Gyi"],"lat":19.0703572,"lng":96.6775065,"coord_source":"OpenStreetMap Nominatim: node 4885254224 「သံတောင်ကြီးမြို့」"},
  {"id":"launglon","ja":"ラウンロン","my":"လောင်းလုံး","en":"Launglon","kind":"town","region":"タニンダーリ地域","aliases":["Launglon"],"lat":13.976059,"lng":98.1193776,"coord_source":"OpenStreetMap Nominatim: node 5043414974 「လောင်းလုံး」"},
  {"id":"maungmagan","ja":"マウンマガンビーチ","my":"မောင်းမကန်","en":"Maungmagan Beach","kind":"beach","region":"タニンダーリ地域","aliases":["Maungmagan","Maungmakan"],"lat":14.152269,"lng":98.0867744,"coord_source":"OpenStreetMap Nominatim: way 377887954 「Maungmagan Beach」（町の点ではなくビーチ）"},
  {"id":"inthein","ja":"インディン","my":"အင်းတိန်","en":"Inthein","kind":"village","region":"シャン州","aliases":["Inthein","Indein","インダイン"],"lat":20.4604279,"lng":96.8425533,"coord_source":"OpenStreetMap Nominatim: node 6090350486 「Inthein Village」（観光地の点）"},
]

routes = []

def add(frm, to, option, both=False, tips=None):
    routes.append({"from": frm, "to": to, "both": both, "flag": "new", "options": [option], "tips": tips or []})

# new towns with a booking listing
add("yangon", "hopong", opt(
  "高速バス（MMBusTicketの掲載）", "ヤンゴン", "ホーポン", "バス",
  "70,000〜90,000チャット", "掲載上は約25時間〜48時間",
  "ヤンゴン（乗り場は便による）",
  [
    "2026-12-30発の掲載は2便。09:45 Akarit Express VIP 90,000チャット、掲載の所要は48時間。12:00 Doe Nyi Naung 70,000チャット、掲載の所要は25時間。",
    "どちらもタウンジー、ホーポンを通り、ロイレム方面へ続く便です。到着欄は「Hopong」ですが、所要時間が長いので、表示時間は終点までの目安の可能性があります。",
    NRC,
    "料金・時間は目安です。出典は予約サイト1つなので、運行確認にはしていません。",
  ],
  [mm("Yangon", "Hopong", "Yangon→Hopong")],
  "不明", NRC,
))

add("yangon", "pinlaung", opt(
  "高速バス（MMBusTicketの掲載・ロイコー方面）", "ヤンゴン", "ピンラウン", "バス",
  "60,000チャット", "掲載上は約21時間",
  "ヤンゴン（乗り場は便による）",
  [
    "2026-12-30発の掲載は16:00 Shwe Keinnery Express Standard 60,000チャット。経路は Yangon-Kalaw-Ti Kyit-Naungtayar-Pinlaung-Pekon-Moebyel-Loikaw。",
    "到着欄は「Pinlaung」で所要約21時間ですが、便はピンラウンの先のロイコーまで続きます。ピンラウン到着がもっと早いかは、この掲載だけでは分かりません。",
    "この便はカヤー州のロイコー方面へ続きます。ロイコー方面は危険の表示がある路線です。ピンラウンで降りる場合も、最新の安全情報を確認してください。",
    NRC,
  ],
  [mm("Yangon", "Pinlaung", "Yangon→Pinlaung")],
  "不明",
  "便はロイコー方面へ続きます。カヤー州は戦闘が続いてきた地域です。" + NRC,
))

add("yangon", "pekon", opt(
  "高速バス（MMBusTicketの掲載・ロイコー方面）", "ヤンゴン", "ペコン", "バス",
  "65,000チャット", "掲載上は約21時間",
  "ヤンゴン（乗り場は便による）",
  [
    "2026-12-30発の掲載は16:00 Shwe Keinnery Express Standard 65,000チャット。経路は Yangon-Kalaw-Ti Kyit-Naungtayar-Pinlaung-Pekon-Moebyel-Loikaw。",
    "到着欄は「Pekon」で所要約21時間ですが、便はペコンの先のロイコーまで続きます。ペコン到着がもっと早いかは、この掲載だけでは分かりません。",
    "この便はカヤー州のロイコー方面へ続きます。ペコンで降りる場合も、最新の安全情報を確認してください。",
    NRC,
  ],
  [mm("Yangon", "Pekon", "Yangon→Pekon")],
  "不明",
  "便はロイコー方面へ続きます。カヤー州は戦闘が続いてきた地域です。" + NRC,
))

vom = src(
  "Voice of Myanmar「ခုနစ်နှစ်နီးပါး ရပ်နားထားတဲ့ ကော့ကရိတ် – ရန်ကုန် အဝေးပြေးယာဥ်လိုင်း ပြန်လည်ပြေးဆွဲ」（2026-08-27）",
  "https://voiceofmyanmarnews.com/news/2026/08/27/%e1%80%81%e1%80%af%e1%80%94%e1%80%85%e1%80%ba%e1%80%94%e1%80%be%e1%80%85%e1%80%ba%e1%80%94%e1%80%ae%e1%80%b8%e1%80%95%e1%80%ab%e1%80%b8-%e1%80%9b%e1%80%95%e1%80%ba%e1%80%94%e1%80%ac%e1%80%b8%e1%80%91/",
  "2026-08-27",
)
add("kawkareik", "yangon", opt(
  "高速バス「アシュエドー」（2026年8月に再開と報道）", "コカレイッ", "ヤンゴン", "バス",
  "料金は記事に記載なし", "所要時間は記事に記載なし",
  "コカレイッ 3区アウンミンガラー通り（記事の出発地点）",
  [
    "Voice of Myanmar（2026年8月27日）は、約7年止まっていたコカレイッ〜ヤンゴンの「အဆွေတော်（アシュエドー）」バスが、2026年8月26日から再開したと伝えました。8月26日朝7時45分に、コカレイッからヤンゴンへ出発したとあります。",
    "記事の日付は確認日（2026-12-29）から90日より前で、出典も1つです。そのため「古い情報」です。",
    "MMBusTicketの2026-12-30発、ヤンゴン→コカレイッ、パアン→コカレイッ、モーラミャイン→コカレイッでは、便が見つかりませんでした。今も走っているかは未確認です。",
    "料金と所要時間は記事にありません。",
  ],
  [vom],
  "古い情報",
  "コカレイッはパアンとミヤワディの間です。ミヤワディ地区は外務省レベル3（渡航中止勧告）です。出かける前に最新の安全情報を確認してください。",
))

# existing destinations: add current booking listings
add("yangon", "taungoo", opt(
  "高速バス（MMBusTicketの掲載・複数社）", "ヤンゴン", "タウンングー", "バス",
  "25,000〜33,000チャット（EV相乗りは60,000チャット以上）", "約5時間〜6時間30分（先へ続く便は長い）",
  "ヤンゴン（乗り場は便による）",
  [
    "2026-12-30発の掲載あり。例：07:00と09:00 Say Ta Man Express 30,000チャット、約5時間。08:00 Shwe Kyun Thit Express 33,000チャット。13:00 EV Ride Share 60,000チャット以上、約5時間。",
    "マンダレー方面へ続く便もあり、その場合の所要表示は長くなります。",
    NRC,
  ],
  [mm("Yangon", "Taungoo", "Yangon→Taungoo")],
  "不明", NRC,
))

add("yangon", "pyay", opt(
  "高速バス（MMBusTicketの掲載・複数社）", "ヤンゴン", "ピィ", "バス",
  "25,000〜35,000チャット（EVは90,000チャット）", "約6時間30分〜8時間（便による）",
  "ヤンゴン（乗り場は便による）",
  [
    "2026-12-30発の掲載は多数。多くは25,000チャット、約7時間前後。VIPは33,000〜35,000チャット。08:00と09:00のEVは90,000チャット、約5時間。",
    "マグウェ方面へ続く便もあります。",
    NRC,
  ],
  [mm("Yangon", "Pyay", "Yangon→Pyay")],
  "不明", NRC,
))

sme_hpa = sme("Hpa-An", "Yangon→Hpa-An")
add("yangon", "hpa_an", opt(
  "高速バス（MMBusTicketの掲載・複数社）", "ヤンゴン", "パアン", "バス",
  "20,000〜30,000チャット", "約7時間〜9時間",
  "ヤンゴン（乗り場は便による）",
  [
    "2026-12-30発のMMBusTicket掲載は複数便。例：08:00 Shwe Myanmar Standard 20,000チャット、約7時間。07:00は30,000チャットの便もあります。",
    "同じ日のShwe Mandalar Express公式予約にも、09:00発、17,000〜20,000チャット、チャイトー・タトン経由パアンの朝便が出ています（満席表示）。",
    NRC,
  ],
  [mm("Yangon", "Hpa-An", "Yangon→Hpa-An"), sme_hpa],
  "運行確認", NRC,
))

sme_thaton = sme("Thaton", "Yangon→Thaton")
add("yangon", "thaton", opt(
  "高速バス（MMBusTicketとShwe Mandalarの掲載）", "ヤンゴン", "タトン", "バス",
  "20,000〜30,000チャット", "約5時間〜9時間（便による）",
  "ヤンゴン（乗り場は便による）",
  [
    "2026-12-30発のMMBusTicket掲載は複数便。例：07:00 Shwe Ohe Express 20,000チャット、掲載所要約5時間。ほかに30,000チャットの便。経路はチャイトー経由が多いです。",
    "Shwe Mandalar Express公式予約のタトン検索にも、09:00発、17,000〜20,000チャットの朝便が出ています。表示の経路はパアンまでです。",
    NRC,
  ],
  [mm("Yangon", "Thaton", "Yangon→Thaton"), sme_thaton],
  "運行確認", NRC,
))

sme_kyaikto = sme("Kyaikto", "Yangon→Kyaikto")
add("yangon", "kyaikto", opt(
  "高速バス（MMBusTicketとShwe Mandalarの掲載）", "ヤンゴン", "チャイトー", "バス",
  "20,000〜30,000チャット", "約4時間（便による）",
  "ヤンゴン（乗り場は便による）",
  [
    "2026-12-30発のMMBusTicket掲載は複数便。例：07:00 Shwe Ohe Express VIP 20,000チャット、約4時間。",
    "Shwe Mandalar Express公式予約のチャイトー検索にも、09:00発、17,000〜20,000チャットの朝便が出ています。表示の経路はパアンまでです。",
    "ゴールデンロックへは、チャイトーまたはキンプンから乗り換える古い案内が別にあります。",
    NRC,
  ],
  [mm("Yangon", "Kyaikto", "Yangon→Kyaikto"), sme_kyaikto],
  "運行確認", NRC,
))

mm_mudon = mm("Yangon", "Mudon", "Yangon→Mudon")
mandalar = src(
  "Mandalar Minn Express 公式予約 Yangon→Mudon（2026-12-30発）",
  "https://operator-shopfront-prod.herokuapp.com/operator/mandalarminn?nationality=local&sourceId=194&destinationId=208&departureDate=2026-12-30&numberOfTravellers=1&lang=en",
)
add("yangon", "mudon", opt(
  "高速バス（Mandalar Minn公式予約とMMBusTicket）", "ヤンゴン", "ムドン", "バス",
  "30,000〜48,000チャット", "約7時間30分〜9時間",
  "ヤンゴン（乗り場は便による）",
  [
    "Mandalar Minn公式予約の2026-12-30発：08:00 Standard 38,000チャット、08:30 VIP 48,000チャット、所要約7時間30分。経路はヤンゴン（高速道路39マイル）〜モーラミャイン〜ムドン。",
    "MMBusTicketにも同じ日のムドン行きがあり、Mandalar Minnのほか Shwe Thanlwin 31,000、Golden Mandalay 30,000、Shwe Sin Set Kyar 1 40,000、Yar Zar Min 35,000、New Way 40,000チャットなど。",
    "Mandalar Minnの表示は「Foreigner: Immigration Form C」です。ほかの便には外国人不可やNRCの表示があります。",
  ],
  [mm_mudon, mandalar],
  "運行確認",
  "便によって外国人の扱いが違います。Mandalar Minnは入国フォームC、ほかの便は外国人不可の表示があります。",
))

add("yangon", "thanbyuzayat", opt(
  "高速バス（MMBusTicketの掲載・複数社）", "ヤンゴン", "タンビューザヤ", "バス",
  "34,000〜45,000チャット", "約8時間30分〜10時間（夜の便は長い）",
  "ヤンゴン（乗り場は便による）",
  [
    "2026-12-30発の掲載：07:00 Shwe Thanlwin 34,000チャット、約8時間30分。07:00 Shwe Sin Set Kyar 1 VIP 40,000チャット、約10時間。07:00 Golden Mandalay 35,000チャット、約9時間。16:00 New Way VIP 45,000チャット、約16時間。",
    "経路はモーラミャイン、ムドン経由です。",
    "Mandalar Minn公式予約の同じ日の検索では、タンビューザヤ行きの便は見つかりませんでした。",
    NRC,
  ],
  [mm("Yangon", "Thanbyuzayat", "Yangon→Thanbyuzayat")],
  "不明", NRC,
))

add("yangon", "ye", opt(
  "高速バス（MMBusTicketの掲載）", "ヤンゴン", "イェー", "バス",
  "45,000〜55,000チャット", "約11時間",
  "ヤンゴン（乗り場は便による）",
  [
    "2026-12-30発：07:00 Shwe Sin Set Kyar 1 VIP 45,000チャット、約11時間。07:00 Golden Mandalay First Class 55,000チャット、約11時間。",
    "経路はモーラミャイン、ムドン、タンビューザヤ経由です。",
    NRC,
  ],
  [mm("Yangon", "Ye", "Yangon→Ye")],
  "不明", NRC,
))

add("yangon", "bilin", opt(
  "高速バス（MMBusTicketの掲載・複数社）", "ヤンゴン", "ビリン", "バス",
  "30,000チャット", "約7時間30分〜9時間",
  "ヤンゴン（乗り場は便による）",
  [
    "2026-12-30発：08:00と09:00 HS Express VIP 30,000チャット、約9時間。08:30 Shwe Myitsone と Shwe Thoon Lay Express 30,000チャット、約7時間30分。",
    "経路はチャイトー、ビリン、タトン、パアン方面です。",
    NRC,
  ],
  [mm("Yangon", "Bilin", "Yangon→Bilin")],
  "不明", NRC,
))

add("yangon", "bilu_island", opt(
  "高速バス（MMBusTicketの掲載・チャウンゾン行き）", "ヤンゴン", "ビルー島（チャウンゾン）", "バス",
  "35,000チャット", "約9時間30分",
  "ヤンゴン（乗り場は便による）",
  [
    "2026-12-30発：08:00 Shwe Sin Set Kyar 1 Standard 35,000チャット、約9時間30分。経路は Yangon-Mawlamyine-Chaungzon。",
    "MMBusTicketの「Bilu Island」行き先では、同じ日の便は見つかりませんでした。チャウンゾン行きの掲載です。",
    "外国人不可の表示があります。",
  ],
  [mm("Yangon", "Chaungzon", "Yangon→Chaungzon")],
  "不明", "外国人不可の表示があります。",
))

add("yangon", "dawei", opt(
  "高速バス（MMBusTicketの掲載）", "ヤンゴン", "ダウェイ", "バス",
  "130,000チャット", "掲載上は約31時間",
  "ヤンゴン（乗り場は便による）",
  [
    "2026-12-30発：11:00 Golden Mandalay Express First Class 130,000チャット。到着欄はダウェイ、掲載所要約31時間。経路は Yangon-Dawei-Myeik。",
    "2026年2月27日のEleven Mediaは、戦闘でダウェイ〜ミェイク間の道路が2月8日から止まっていたと報じました。確認日から90日より前の記事です。今回の予約掲載だけでは、その後の道路状況は分かりません。",
    "Mandalar Minn公式予約の同じ日の検索では、ダウェイ行きの便は見つかりませんでした。",
    NRC,
  ],
  [mm("Yangon", "Dawei", "Yangon→Dawei"),
   src("Eleven Media「Fighting blocks Dawei-Myeik section of Yangon-Myeik Union Highway for 20 days」（2026-02-27）",
       "https://elevenmyanmar.com/news/fighting-blocks-dawei-myeik-section-of-yangon-myeik-union-highway-for-20-days",
       "2026-02-27")],
  "不明", NRC,
))

add("yangon", "myeik", opt(
  "高速バス（MMBusTicketの掲載）", "ヤンゴン", "ミェイク", "バス",
  "180,000チャット", "掲載上は約31時間",
  "ヤンゴン（乗り場は便による）",
  [
    "2026-12-30発：11:00 Golden Mandalay Express First Class 180,000チャット。経路は Yangon-Dawei-Myeik。到着欄はミェイクですが、表示の到着時刻はダウェイ行きと同じ12月31日18:00で、所要も同じ約31時間です。ミェイクまでの実際の時間は、この表示だけでは分けられません。",
    "2026年2月の報道では、ダウェイ〜ミェイク間の道路が戦闘で止まっていました。確認日から90日より前の記事です。",
    "Mandalar Minn公式予約の同じ日の検索では、ミェイク行きの便は見つかりませんでした。",
    NRC,
  ],
  [mm("Yangon", "Myeik", "Yangon→Myeik"),
   src("Eleven Media「Fighting blocks Dawei-Myeik section of Yangon-Myeik Union Highway for 20 days」（2026-02-27）",
       "https://elevenmyanmar.com/news/fighting-blocks-dawei-myeik-section-of-yangon-myeik-union-highway-for-20-days",
       "2026-02-27")],
  "不明", NRC,
))

add("yangon", "myawaddy", opt(
  "高速バス（MMBusTicketの掲載・複数社）", "ヤンゴン", "ミヤワディ", "バス",
  "60,000〜100,000チャット", "約9時間30分〜10時間30分（パアン経由の便は約20時間）",
  "ヤンゴン（乗り場は便による）",
  [
    "2026-12-30発の掲載は複数便。例：HS Express 90,000チャット、約10時間30分。New Way 80,000チャット、約10時間。Theingi Aung Express のハイエース 100,000チャット。15:00 New Way はパアン経由で60,000チャット、約20時間。",
    "予約サイトに便が出ていても、危険の表示は外しません。",
    "多くの便に、外国人不可、NRC、区と警察の推薦状が必要、と表示されています。",
  ],
  [mm("Yangon", "Myawaddy", "Yangon→Myawaddy")],
  "不明",
  "ミヤワディ地区は外務省レベル3（渡航中止勧告）。日本人の特殊詐欺関与や行方不明の事案あり。予約サイトに便が出ていても、危険の表示は外しません。",
))

sme_kalaw = sme("Kalaw", "Yangon→Kalaw")
add("yangon", "kalaw", opt(
  "高速バス（MMBusTicketの掲載・複数社）", "ヤンゴン", "カロー", "バス",
  "50,000〜60,000チャット", "約11時間30分〜16時間（便による）",
  "ヤンゴン（乗り場は便による）",
  [
    "2026-12-30発のMMBusTicket掲載は複数便。多くは50,000チャット。16:00 Shwe Keinnery は60,000チャットで、ロイコー方面へ続きます。17:00 Lumbini は50,000チャット、カロー、ピンダヤ、ロークソー方面。",
    "同じ日のShwe Mandalar Express公式予約にも、19:00発VIP、70,000〜75,000チャット、タウンジー行きでカローを通る便が出ています（満席表示）。",
    NRC,
  ],
  [mm("Yangon", "Kalaw", "Yangon→Kalaw"), sme_kalaw],
  "運行確認", NRC,
))

add("yangon", "pindaya", opt(
  "高速バス（MMBusTicketの掲載・Lumbini）", "ヤンゴン", "ピンダヤ", "バス",
  "50,000チャット", "約16時間",
  "ヤンゴン（乗り場は便による）",
  [
    "2026-12-30発：17:00 Lumbini Scania Standard 50,000チャット、約16時間。経路は Yangon-Kalaw-Pindaya-Lawksawk。",
    "原本の国民登録証（NRC）がないと乗れない、という表示があります。",
    "以前から載っているElite Expressの便とは別の掲載です。",
  ],
  [mm("Yangon", "Pindaya", "Yangon→Pindaya")],
  "不明", "原本の国民登録証（NRC）がないと乗れない、という表示があります。",
))

sme_taunggyi = sme("Taunggyi", "Yangon→Taunggyi（アウンバン経由）")
add("yangon", "aungban", opt(
  "高速バス（MMBusTicketの掲載・タウンジー方面）", "ヤンゴン", "アウンバン", "バス",
  "50,000チャット", "約11時間30分〜15時間",
  "ヤンゴン（乗り場は便による）",
  [
    "2026-12-30発のMMBusTicket掲載は5便、いずれも50,000チャット。例：07:30 Aung Thein Peik、約11時間30分。経路はカロー、アウンバンを通りタウンジー方面です。",
    "同じ日のShwe Mandalar Express公式予約のタウンジー行きにも、カロー、アウンパン経由の19:00発が出ています（満席表示）。",
    NRC,
  ],
  [mm("Yangon", "Aungpan", "Yangon→Aungpan"), sme_taunggyi],
  "運行確認", NRC,
))

phones = []
sme_phone_src = src("Shwe Mandalar Express 公式サイト", "https://shwemandalarexpress.com.mm/")
for dest in ["hpa_an", "thaton", "kyaikto", "kalaw", "aungban"]:
  phones.append({
    "from": "yangon", "to": dest,
    "phones": [
      {"operator":"Shwe Mandalar Express","label":"公式サイトの連絡先","phone":"09765461126","tel":"+959765461126","source":sme_phone_src,"checked":CHECKED},
      {"operator":"Shwe Mandalar Express","label":"公式サイトの連絡先","phone":"09760410430","tel":"+959760410430","source":sme_phone_src,"checked":CHECKED},
    ]
  })
phones.append({
  "from":"yangon","to":"mudon",
  "phones":[
    {"operator":"Mandalar Minn Express","label":"公式予約サイトの連絡先","phone":"09772 889 998","tel":"+959772889998",
     "source":src("Mandalar Minn Express 公式予約サイト","https://operator-shopfront-prod.herokuapp.com/operator/mandalarminn"),
     "checked":CHECKED}
  ]
})

data = {
  "meta": {
    "title": "ミャンマー路線 追加調査データ 第9弾（南部と南部シャン）",
    "checked": CHECKED,
    "note": "料金・時間はすべて目安。既存の運休・危険の表示は解除しない。",
    "preserve_direction": True,
  },
  "places": places,
  "stops": [],
  "routes": routes,
  "corrections_to_existing": [],
  "verification_log": [],
  "common_problems": [],
  "option_updates": [],
  "route_phone_updates": phones,
}
out = Path("/workspace/myanmar-route-research9/routes_new.json")
out.write_text(json.dumps(data, ensure_ascii=False, indent=2))
print("places", len(places), "routes", len(routes), "options", sum(len(r["options"]) for r in routes))
print("status", {})
from collections import Counter
print(Counter(o["verification_status"] for r in routes for o in r["options"]))
