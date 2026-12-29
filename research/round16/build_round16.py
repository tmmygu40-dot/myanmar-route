#!/usr/bin/env python3
import json
from pathlib import Path

CHECKED = "2026-12-29"

def src_bus(dest_label, dest_id):
    return {
        "name": f"MMBusTicket「Yangon→{dest_label}」（2026-12-30発の予約掲載）",
        "url": f"https://www.mmbusticket.com/main/tripResultsFragment?sourceId=Yangon&destId={dest_id}&date=2026-12-30&numSeats=1&isForeigner=false&vehicleType=express",
        "checked": CHECKED,
        "date": CHECKED,
    }

SRC_RAIL = {
    "name": "Myanma Railways 公式 列車時刻表（2026-12-29更新）",
    "url": "https://www.railways.gov.mm/train-schedule?lang=en",
    "checked": CHECKED,
    "date": CHECKED,
}
SRC_FARE = {
    "name": "Myanma Railways 公式 旅客運賃表",
    "url": "https://www.railways.gov.mm/fares?lang=en",
    "checked": CHECKED,
    "date": CHECKED,
}

def place(pid, ja, my, en, lat, lng, region, osm, aliases=None):
    return {
        "id": pid,
        "ja": ja,
        "my": my,
        "en": en,
        "kind": "town",
        "region": region,
        "aliases": aliases or [en],
        "lat": lat,
        "lng": lng,
        "coord_source": osm,
        "coord_checked": CHECKED,
    }

places = [
    place("zalun", "ザルン", "ဇလွန်", "Zalun", 17.4720874, 95.5523240, "エーヤワディ地域", "OpenStreetMap Nominatim: node 2573292737 「ဇလွန်」"),
    place("danubyu", "ダヌビュー", "ဓနုဖြူ", "Danubyu", 17.2641072, 95.5833025, "エーヤワディ地域", "OpenStreetMap Overpass: node 2573292738 「ဓနုဖြူမြို့」", ["Danubyu", "Danu Phyu"]),
    place("ingapu", "インガプー", "အင်္ဂပူ", "Ingapu", 17.8166866, 95.2666550, "エーヤワディ地域", "OpenStreetMap Nominatim: node 4345475065 「အင်္ဂပူမြို့」"),
    place("oktwin", "オウトウィン", "အုတ်တွင်း", "Oktwin", 18.8329280, 96.4136280, "バゴー地域", "OpenStreetMap Nominatim: node 4828224413 「အုတ်တွင်း」"),
    place("lewe", "レウェ", "လယ်ဝေး", "Lewe", 19.6346700, 96.1100690, "ネピドー連邦領", "OpenStreetMap Nominatim: node 4825763965 「လယ်ဝေး」"),
    place("tatkon", "タッコン", "တပ်ကုန်း", "Tatkon", 20.1312521, 96.2010657, "ネピドー連邦領", "OpenStreetMap Nominatim: node 2469592365 「တပ်ကုန်းမြို့」"),
    place("sintgaing", "シンガイン", "စဉ့်ကိုင်", "Sintgaing", 21.7322063, 96.1082034, "マンダレー地域", "OpenStreetMap Nominatim: node 4314022475 「စဉ့်ကိုင်」"),
    place("mahlaing", "マライン", "မလှိုင်", "Mahlaing", 21.0986690, 95.6469800, "マンダレー地域", "OpenStreetMap Nominatim: node 4820956040 「မလှိုင်」"),
    place("natogyi", "ナトジー", "နွားထိုးကြီး", "Natogyi", 21.4237020, 95.6544950, "マンダレー地域", "OpenStreetMap Overpass: node 4820956041 「နွားထိုးကြီး」"),
    place("taungtha", "タウンタ", "တောင်သာ", "Taungtha", 21.2760300, 95.4454120, "マンダレー地域", "OpenStreetMap Nominatim: node 4820956043 「တောင်သာ」"),
    place("natmauk", "ナトモウ", "နတ်မောက်", "Natmauk", 20.3533860, 95.3996580, "マグウェ地域", "OpenStreetMap Nominatim: node 4818653037 「နတ်မောက်」"),
    place("pwintbyu", "プウィンビュー", "ပွင့်ဖြူ", "Pwintbyu", 20.3633350, 94.6693340, "マグウェ地域", "OpenStreetMap Nominatim: node 4818653038 「ပွင့်ဖြူ」"),
    place("ayadaw", "アヤドー", "အရာတော်", "Ayadaw", 22.2852500, 95.4506770, "ザガイン地域", "OpenStreetMap Nominatim: node 4813580423 「အရာတော်」"),
    place("chaung_u", "チャウンウー", "ချောင်းဦး", "Chaung-U", 21.9568069, 95.2736280, "ザガイン地域", "OpenStreetMap Nominatim: node 4813580424 「ချောင်းဦး」", ["Chaung-U", "ChaungU"]),
    place("myinmu", "ミンムー", "မြင်းမူ", "Myinmu", 21.9251400, 95.5758510, "ザガイン地域", "OpenStreetMap Overpass: node 4813671432 「မြင်းမူ」"),
    place("lawksawk", "ローソク", "ရပ်စောက်", "Lawksawk", 21.2481030, 96.8673140, "シャン州", "OpenStreetMap Nominatim: node 2149922638 「ရပ်စောက်」"),
    place("nansang", "ナンサン", "နမ့်စန်", "Nansang", 20.8894099, 97.7218485, "シャン州", "OpenStreetMap Nominatim: node 3427959706 「နမ့်စန်」", ["Nansang", "Namsang"]),
    place("paukkaung", "パウカウン", "ပေါက်ခေါင်း", "Paukkaung", 18.9087198, 95.5490934, "バゴー地域", "OpenStreetMap Nominatim: node 2262689099 「ပေါက်ခေါင်း」", ["Paukkaung", "Paukkhaung"]),
    place("loilem", "ロイレム", "လွိုင်လင်", "Loilem", 20.9233242, 97.5632946, "シャン州", "OpenStreetMap Nominatim: node 3427995608 「လွိုင်လင်」"),
    place("minhla_bago", "ミンラ（バゴー）", "အောက်မင်းလှ", "Minhla", 17.9738523, 95.7086428, "バゴー地域", "OpenStreetMap Overpass: node 4828401050 「အောက်မင်းလှ」", ["Minhla", "Minhla Bago"]),
    place("okpho", "オクポ", "အုတ်ဖို", "Okpho", 18.1302220, 95.6717680, "バゴー地域", "OpenStreetMap Nominatim: node 4828401052 「အုတ်ဖို」"),
    place("gyobingauk", "チョービンガウ", "ကြို့ပင်ကောက်", "Gyobingauk", 18.2314748, 95.6443229, "バゴー地域", "OpenStreetMap Overpass: node 2234078140 「ကြို့ပင်ကောက်」"),
    place("zigon", "ジゴン", "ဇီးကုန်း", "Zigon", 18.3364370, 95.6226683, "バゴー地域", "OpenStreetMap Nominatim: node 2234078718 「ဇီးကုန်း」"),
    place("nattalin", "ナッタリン", "နတ်တလင်း", "Nattalin", 18.4287288, 95.5526552, "バゴー地域", "OpenStreetMap Nominatim: node 2234078715 「နတ်တလင်း」"),
    place("thegon", "テゴン", "သဲကုန်း", "Thegon", 18.6469750, 95.4172060, "バゴー地域", "OpenStreetMap Nominatim: node 4828213198 「သဲကုန်း」"),
    place("myothit", "ミョーティッ", "မြို့သစ်", "Myothit", 20.2017408, 95.4451482, "マグウェ地域", "OpenStreetMap Nominatim: node 4818653036 「မြို့သစ်」"),
    place("waw", "ウォー", "ဝေါ", "Waw", 17.4771259, 96.6756871, "バゴー地域", "OpenStreetMap Nominatim: node 3828149542 「ဝေါ」"),
    place("pyinmana", "ピンマナ", "ပျဉ်းမနား", "Pyinmana", 19.7389640, 96.2088371, "ネピドー連邦領", "OpenStreetMap Nominatim: node 26576208 「ပျဉ်းမနား」"),
    place("myittha", "ミッター", "မြစ်သား", "Myittha", 21.4242650, 96.1308590, "マンダレー地域", "OpenStreetMap Nominatim: node 4820878478 「မြစ်သား」"),
    place("ahtet_minhla", "アテッミンラ", "အထက်မင်းလှ", "Ahtet Minhla", 19.9655870, 95.0367000, "マグウェ地域", "OpenStreetMap Overpass: node 4819426966 「အထက်မင်းလှ」", ["Ahtet Minhla", "Minhla Magway"]),
]

def bus(pid, ja, dest_label, dest_id, fare, time, ops, detail, departure="ヤンゴン（乗り場は便による）", caution=None):
    notes = [
        detail,
        "会社：" + ops + "。",
        "料金・時間は目安です。確認日 2026-12-29。掲載は1つの予約サイトだけなので、運行確認にはしていません。",
    ]
    opt = {
        "title": "高速バス（MMBusTicketの掲載）",
        "steps": [{"from": "ヤンゴン", "to": ja, "mode": "バス", "fare": fare, "time": time, "depart": departure}],
        "fare": fare,
        "time": time,
        "departure": departure,
        "notes": notes,
        "sources": [src_bus(dest_label, dest_id)],
        "status": "目安",
        "checked": CHECKED,
        "verification_status": "不明",
        "flag": "new",
    }
    if caution:
        opt["caution"] = caution
    return {"from": "yangon", "to": pid, "both": False, "flag": "new", "options": [opt]}

def train(pid, ja, fare, time, detail):
    return {
        "from": "yangon",
        "to": pid,
        "both": False,
        "flag": "new",
        "options": [{
            "title": "列車（公式時刻表）",
            "steps": [{"from": "ヤンゴン", "to": ja, "mode": "列車", "fare": fare, "time": time, "depart": "ヤンゴン中央駅"}],
            "fare": fare,
            "time": time,
            "departure": "ヤンゴン中央駅",
            "notes": [
                detail,
                "公式時刻表と公式運賃表は同じミャンマー鉄道の情報です。確認日 2026-12-29。1つの発行元なので、運行確認にはしていません。",
                "外国人には安全上の理由で列車の切符を売っていないとの報告があります（Seat61）。買う前に駅で確認してください。",
                "料金・時間は目安です。",
            ],
            "sources": [SRC_RAIL, SRC_FARE],
            "status": "目安",
            "checked": CHECKED,
            "verification_status": "不明",
            "flag": "new",
        }],
    }

routes = []

delta_dep = "ダゴン・エーヤー・ハイウェイ・バスステーション（掲載の経路は Yangon-Dagonayar(Yangon)-Danubyu-Zalun-Hinthada）"
routes.append(bus("zalun", "ザルン", "Zalun", "Zalun", "25,000チャット", "掲載の所要約10時間", "Ayar Thitsar",
    "2026-12-30発のMMBusTicket掲載は4便。06:00、07:30、09:00、12:00発。料金は25,000チャット。経路はダゴン・エーヤー、ダヌビューを通りザルンへ向かいます。国民登録証と推薦状、外国人不可の表示があります。",
    delta_dep))
routes.append(bus("danubyu", "ダヌビュー", "Danubyu", "Danubyu", "25,000チャット", "掲載の所要約10時間", "Ayar Thitsar",
    "2026-12-30発のMMBusTicket掲載は4便。06:00、07:30、09:00、12:00発。料金は25,000チャット。経路はダゴン・エーヤーからダヌビューへ向かいます。国民登録証と推薦状、外国人不可の表示があります。",
    delta_dep))
routes.append(bus("ingapu", "インガプー", "Ingapu", "Ingapu", "35,000チャット", "約10時間（16:00発は約15時間30分）", "Ayar Thitsar",
    "2026-12-30発のMMBusTicket掲載は5便。06:00、07:30、09:00、12:00発は約10時間、16:00発は約15時間30分。料金は35,000チャット。経路はダゴン・エーヤー、ダヌビュー、ザルン、ヒンタダを通りインガプーへ向かいます。",
    delta_dep))
routes.append(bus("oktwin", "オウトウィン", "Oktwin", "Oktwin", "30,000チャット", "約5時間", "Say Ta Man Express",
    "2026-12-30発のMMBusTicket掲載は3便。07:00、09:00、14:00発。料金は30,000チャット、約5時間。経路はピュー、タウンングー方面のオウトウィンです。途中では乗せない、という表示がある便があります。"))
routes.append(bus("lewe", "レウェ", "Lewe", "Lewe", "33,000〜42,000チャット", "約5〜7時間", "Myat Mandalar Tun Express",
    "2026-12-30発のMMBusTicket掲載は3便。09:00発 42,000チャット 約7時間、17:30発 42,000チャット 約5時間、20:30発 33,000チャット 約7時間。経路はレウェのあとネピドー方面です。"))
routes.append(bus("tatkon", "タッコン", "Tatkon", "Tatkon", "35,000〜45,000チャット", "約8〜9時間（長い便は約12〜20時間）", "Mandalar Minn Express、Nan Htike San Express、Shwe Kyun Thit Express、Shwe Mandalar Express",
    "2026-12-30発のMMBusTicket掲載は8便。料金は35,000〜45,000チャット。朝の便は約8〜9時間。夜の便には約12〜20時間の表示もあります。"))
routes.append(bus("sintgaing", "シンガイン", "Sintgaing", "Sintgaing", "45,000〜60,000チャット", "約9時間30分〜12時間（長い便は約16〜20時間）", "High Class、Lin Mandalar Express、Mandalar Minn Express、Shwe Kyun Thit Express、Shwe Mandalar Express",
    "2026-12-30発のMMBusTicket掲載は9便。料金は45,000〜60,000チャット。経路はメイクテーラ、タウンタではなく、メイクテーラ、ウンドウィン、チャウッセー、シンガイン、マンダレー方面です。"))
routes.append(bus("mahlaing", "マライン", "Mahlaing", "Mahlaing", "45,000〜55,000チャット", "約9〜14時間30分", "Mahar Express、New Shwe Myint Mol Express、Ngwe Lamin Express、Shwe Set Kyar Express、Thitsar Oo",
    "2026-12-30発のMMBusTicket掲載は7便。料金は45,000〜55,000チャット。経路はマラインからタウンタ、ナトジー、ミンジャン方面です。"))
routes.append(bus("natogyi", "ナトジー", "Natogyi", "Natogyi", "45,000チャット", "約10〜14時間", "Mahar Express、Shwe Set Kyar Express",
    "2026-12-30発のMMBusTicket掲載は2便。07:00発 約10時間、17:00発 約14時間。料金は45,000チャット。経路はマライン、ナトジー、ミンジャン方面です。"))
routes.append(bus("taungtha", "タウンタ", "Taungtha", "Taungtha", "55,000〜65,000チャット", "約9〜14時間", "Mahar Express、New Shwe Myint Mol Express、Ngwe Lamin Express",
    "2026-12-30発のMMBusTicket掲載は4便。07:00発 65,000チャット 約9時間。夕方の便は55,000チャット、約12時間30分〜14時間。経路はマライン、タウンタ、ミンジャン方面です。"))
routes.append(bus("natmauk", "ナトモウ", "Natmauk", "Natmauk", "40,000チャット", "約10〜12時間", "Shwe Sin Express",
    "2026-12-30発のMMBusTicket掲載は2便。07:30発 約10時間、17:30発 約12時間。料金は40,000チャット。経路はナトモウからマグウェ方面です。"))
routes.append(bus("pwintbyu", "プウィンビュー", "Pwintbyu", "Pwintbyu", "50,000〜60,000チャット", "約11〜13時間30分", "Nan Htike Taw Win、Shwe Pyi Hein",
    "2026-12-30発のMMBusTicket掲載は4便。夕方発。料金は50,000〜60,000チャット、約11〜13時間30分。経路はマグウェ、ミンブ、プウィンビュー、サリン方面です。"))
routes.append(bus("ayadaw", "アヤドー", "Ayadaw", "Ayadaw", "60,000チャット", "約21時間", "New Swan",
    "2026-12-30発のMMBusTicket掲載は1便。16:00発、60,000チャット、約21時間。経路はザガイン、アヤドー、イェウー方面です。外国人不可の表示があります。"))
routes.append(bus("chaung_u", "チャウンウー", "ChaungU", "ChaungU", "55,000〜70,000チャット", "約15〜17時間", "Aung Gabar Express、Jing Hpaw Thu Express、New Mandalar Htun、New Swan",
    "2026-12-30発のMMBusTicket掲載は4便。いずれも17:00発。料金は55,000〜70,000チャット、約15〜17時間。経路はミンムー、チャウンウー、モンユワ方面です。"))
routes.append(bus("myinmu", "ミンムー", "Myinmu", "Myinmu", "55,000〜70,000チャット", "約15〜17時間", "Aung Gabar Express、Jing Hpaw Thu Express、New Mandalar Htun、New Swan",
    "2026-12-30発のMMBusTicket掲載は4便。いずれも17:00発。料金は55,000〜70,000チャット、約15〜17時間。経路はザガイン、ミンムー、チャウンウー、モンユワ方面です。"))
routes.append(bus("lawksawk", "ローソク", "Lawksawk", "Lawksawk", "50,000チャット", "約16時間", "Lumbini",
    "2026-12-30発のMMBusTicket掲載は1便。17:00発、50,000チャット、約16時間。経路はカロー、ピンダヤ、ローソクです。"))
restrict = "掲載に、旅行制限があるので事前に問い合わせが必要、という表示があります。出発前に会社へ確認してください。"
routes.append(bus("nansang", "ナンサン", "Namsang", "Namsang", "100,000〜140,000チャット", "約25時間（先へ行く便は約48〜69時間）", "Doe Nyi Naung、GI Express、High Class、Myat Mandalar Tun Express",
    "2026-12-30発のMMBusTicket掲載は4便。料金は100,000〜140,000チャット。ナンサンまでの表示は約25時間の便があります。ケンタン、タチレク方面へ続く便は約48〜69時間と出ています。",
    caution=restrict))
routes.append(bus("paukkaung", "パウカウン", "Paukkhaung", "Paukkhaung", "30,000チャット", "約9時間30分〜15時間", "New Generation Express、Phone Myat Paing",
    "2026-12-30発のMMBusTicket掲載は3便。08:30発 約9時間30分、09:00発 約11時間30分、18:00発 約15時間。料金は30,000チャット。経路はピィ、パウンデー、パウカウンです。"))
routes.append(bus("loilem", "ロイレム", "Loilem", "Loilem", "100,000〜140,000チャット", "約25〜52時間", "Doe Nyi Naung、GI Express、High Class、Myat Mandalar Tun Express",
    "2026-12-30発のMMBusTicket掲載は4便。料金は100,000〜140,000チャット。所要時間の表示は約25時間から約52時間まであります。経路はタウンジー、ホポン、ロイレム方面です。",
    caution=restrict))
routes.append(bus("ahtet_minhla", "アテッミンラ", "Ahtet Min Hla", "Ahtet Min Hla", "45,000チャット", "約12〜14時間30分", "Ayar Thitsar、Kaung Myat Thar Express、Nan Htike Taw Win",
    "2026-12-30発のMMBusTicket掲載は4便。料金は45,000チャット、約12〜14時間30分。経路はピィ、アウトラン、アテッミンラ、マグウェ方面です。マグウェ地域のミンラです。バゴー地域のミンラとは別の町です。"))

routes.append(train("minhla_bago", "ミンラ（バゴー）", "61列車 オーディナリー 4,000／アッパー 6,000／寝台 8,000チャット。71列車 オーディナリー 4,000／アッパー 7,000チャット",
    "61列車は約4時間11分。73列車は約3時間19分。71列車は約5時間7分",
    "公式時刻表（2026-12-29更新）：61列車 ヤンゴン16:15発、ミンラ20:26着。73列車 05:30発、08:49着。71列車 11:00発、16:07着。駅名は မင်းလှ。バゴー地域サヤワディ郡のミンラです。"))
routes.append(train("okpho", "オクポ", "61列車 オーディナリー 4,000／アッパー 7,000／寝台 9,000チャット。71列車 オーディナリー 5,000／アッパー 8,000チャット",
    "61列車は約4時間42分。73列車は約3時間44分。71列車は約5時間36分",
    "公式時刻表（2026-12-29更新）：61列車 ヤンゴン16:15発、オクポ20:57着。73列車 05:30発、09:14着。71列車 11:00発、16:36着。"))
routes.append(train("gyobingauk", "チョービンガウ", "61列車 オーディナリー 5,000／アッパー 7,000／寝台 10,000チャット。71列車 オーディナリー 5,000／アッパー 8,000チャット",
    "61列車は約5時間4分。73列車は約4時間3分。71列車は約5時間56分",
    "公式時刻表（2026-12-29更新）：61列車 ヤンゴン16:15発、チョービンガウ21:19着。73列車 05:30発、09:33着。71列車 11:00発、16:56着。"))
routes.append(train("zigon", "ジゴン", "61列車 オーディナリー 5,000／アッパー 8,000／寝台 10,000チャット。71列車 オーディナリー 5,000／アッパー 9,000チャット",
    "61列車は約5時間26分。73列車は約4時間21分。71列車は約6時間15分",
    "公式時刻表（2026-12-29更新）：61列車 ヤンゴン16:15発、ジゴン21:41着。73列車 05:30発、09:51着。71列車 11:00発、17:15着。"))
routes.append(train("nattalin", "ナッタリン", "61列車 オーディナリー 5,000／アッパー 8,000／寝台 11,000チャット。71列車 オーディナリー 5,000／アッパー 9,000チャット",
    "61列車は約5時間49分。73列車は約4時間40分。71列車は約6時間38分",
    "公式時刻表（2026-12-29更新）：61列車 ヤンゴン16:15発、ナッタリン22:04着。73列車 05:30発、10:10着。71列車 11:00発、17:38着。"))
routes.append(train("thegon", "テゴン", "61列車 オーディナリー 6,000／アッパー 10,000／寝台 12,000チャット。71列車 オーディナリー 6,000／アッパー 10,000チャット",
    "61列車は約6時間58分。73列車は約5時間23分。71列車は約7時間29分",
    "公式時刻表（2026-12-29更新）：61列車 ヤンゴン16:15発、テゴン（သဲကုန်း）23:13着。73列車 05:30発、10:53着。71列車 11:00発、18:29着。"))
routes.append(train("myothit", "ミョーティッ", "61列車 オーディナリー 11,000／アッパー 18,000／寝台 23,000チャット",
    "61列車は約14時間37分",
    "公式時刻表（2026-12-29更新）：61列車 ヤンゴン16:15発、ミョーティッ翌06:52着。マグウェ地域のミョーティッです。"))
routes.append(train("waw", "ウォー", "81列車 オーディナリー 3,000／アッパー 5,000チャット",
    "81列車は約2時間13分",
    "公式時刻表（2026-12-29更新）：81列車 ヤンゴン07:30発、ウォー09:43着。モーラミャイン方面の列車です。"))
routes.append(train("pyinmana", "ピンマナ", "11列車 オーディナリー 9,000／アッパー 16,000／エアコンアッパー 26,000チャット。3列車 ファースト 19,000／アッパー 27,000チャット",
    "3列車と5列車は約4時間53分。11列車は約8時間21分",
    "公式時刻表（2026-12-29更新）：3列車 ヤンゴン06:00発、ピンマナ10:53着。5列車 07:00発、11:53着。11列車 05:30発、13:51着。"))
routes.append(train("myittha", "ミッター", "11列車 オーディナリー 14,000／アッパー 25,000／エアコンアッパー 40,000チャット",
    "11列車は約12時間57分",
    "公式時刻表（2026-12-29更新）：11列車 ヤンゴン05:30発、ミッター18:27着。"))

# extra rail options on towns that also have buses
for pid, ja, fare, time, detail in [
    ("tatkon", "タッコン", "11列車 オーディナリー 11,000／アッパー 18,000／エアコンアッパー 30,000チャット。5列車 ファースト 22,000／アッパー 31,000チャット",
     "5列車は約5時間59分。11列車は約9時間29分",
     "公式時刻表（2026-12-29更新）：5列車 ヤンゴン07:00発、タッコン12:59着。11列車 05:30発、14:59着。"),
    ("natmauk", "ナトモウ", "61列車 オーディナリー 11,000／アッパー 19,000／寝台 24,000チャット",
     "61列車は約15時間3分",
     "公式時刻表（2026-12-29更新）：61列車 ヤンゴン16:15発、ナトモウ翌07:18着。"),
]:
    routes.append(train(pid, ja, fare, time, detail))

data = {
    "meta": {
        "title": "ミャンマー路線 追加調査データ 第16弾（郡の町）",
        "checked": CHECKED,
        "note": "料金・時間はすべて目安。新しい町の行き方は出典が1系統なので不明。既存の運休・危険はここでは触らない。",
        "preserve_direction": True,
    },
    "places": places,
    "stops": [],
    "routes": routes,
    "corrections_to_existing": [],
    "verification_log": [],
    "common_problems": [],
    "option_updates": [],
    "route_phone_updates": [],
}
out = Path("/workspace/myanmar-route-research16/routes_new.json")
out.write_text(json.dumps(data, ensure_ascii=False, indent=1))
print("places", len(places), "routes", len(routes), "options", sum(len(r["options"]) for r in routes))
