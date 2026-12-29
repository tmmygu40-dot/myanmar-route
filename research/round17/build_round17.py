#!/usr/bin/env python3
import json
from pathlib import Path

CHECKED = "2026-12-29"

def bus_src(label, dest):
    return {
        "name": f"MMBusTicket「Yangon→{label}」（2026-12-30発の予約掲載）",
        "url": f"https://www.mmbusticket.com/main/tripResultsFragment?sourceId=Yangon&destId={dest}&date=2026-12-30&numSeats=1&isForeigner=false&vehicleType=express",
        "checked": CHECKED,
        "date": CHECKED,
    }

SRC_RAIL = {
    "name": "Myanma Railways 公式 列車時刻表（2026-12-29更新）",
    "url": "https://www.railways.gov.mm/train-schedule?section=ygn-mlm&view=grid&lang=en",
    "checked": CHECKED,
    "date": CHECKED,
}
SRC_FARE = {
    "name": "Myanma Railways 公式 旅客運賃表",
    "url": "https://www.railways.gov.mm/fares?lang=en",
    "checked": CHECKED,
    "date": CHECKED,
}

def wiki(title, page):
    return {
        "name": f"Wikipedia「{title}」",
        "url": "https://en.wikipedia.org/wiki/" + page,
        "checked": CHECKED,
    }

def place(pid, ja, my, en, lat, lng, region, osm, aliases=None, caution=None):
    p = {
        "id": pid, "ja": ja, "my": my, "en": en, "kind": "town", "region": region,
        "aliases": aliases or [en], "lat": lat, "lng": lng,
        "coord_source": osm, "coord_checked": CHECKED,
    }
    if caution:
        p["caution"] = caution
    return p

places = [
    place("yedashe", "イエダシェ", "ရေတာရှည်", "Yedashe", 19.1569250, 96.3423390, "バゴー地域", "OpenStreetMap Nominatim: node 4828224414 「ရေတာရှည်」"),
    place("paung", "パウン", "ပေါင်", "Paung", 16.6192913, 97.4562500, "モン州", "OpenStreetMap Nominatim: node 5065154859 「ပေါင်」"),
    place("kunhing", "クンヘン", "ကွန်ဟိန်း", "Kunhing", 21.3046935, 98.4283692, "シャン州", "OpenStreetMap Nominatim: node 2149922677 「ကွန်ဟိန်း」"),
    place("mongping", "モンピン", "မိုင်းပြင်း", "Mong Ping", 21.350414, 99.0225863, "シャン州", "OpenStreetMap Overpass: node 4799156885 「မိုင်းပြင်း」", ["Mong Ping", "Mongping"]),
    place("mongyai", "モンヤイ", "မိုင်းရယ်", "Mongyai", 22.4267906, 98.0390793, "シャン州", "OpenStreetMap Nominatim: node 4799584054 「မိုင်းရယ်」"),
    place("monghpayak", "モンパヤク", "မိုင်းဖြတ်", "Mong Hpayak", 20.8785968, 99.9226581, "シャン州", "OpenStreetMap Nominatim: node 1219279080 「မိုင်းဖြတ်」", ["Mong Hpayak", "Monghpyak"]),
    place("seikphyu", "セイッピュー", "ဆိပ်ဖြူ", "Seikphyu", 20.9069916, 94.7895505, "マグウェ地域", "OpenStreetMap Nominatim: node 4818592850 「ဆိပ်ဖြူ」"),
    place("kyonpyaw", "チョンピョー", "ကျုံပျော်", "Kyonpyaw", 17.3025490, 95.1935310, "エーヤワディ地域", "OpenStreetMap Nominatim: node 2569928856 「Kyonpyaw」",
          caution="行き方の便は、MMBusTicketでは見つかりませんでした（町名が行き先一覧になく、検索はエラー）。Wikipedia「Kyonpyaw Township」は、ヤンゴン〜パテイン道路ができる前は、ダカ川がヤンゴンからの主な行き方だったと書いています。今の道路便の料金と時間は未確認です。近い大きな町はパテイン方面です。"),
    place("budalin", "ブダリン", "ဘုတလင်", "Budalin", 22.3871145, 95.1436405, "ザガイン地域", "OpenStreetMap Overpass: node 487047261 「ဘုတလင်」",
          caution="ヤンゴンおよびマンダレー、モンユワからのMMBusTicket（2026-12-30発）では便が見つかりませんでした。Wikipedia「Budalin Township」は、ブダリンの町がモンユワ、タバイン、キンウー、イェウーと道路と鉄道でつながっていると書いています。近い大きな町はモンユワです。料金と時間は未確認です。"),
    place("kangyidaunt", "カンジダウ", "ကန်ကြီးတောင့်", "Kangyidaunt", 16.9339085, 94.8972290, "エーヤワディ地域", "OpenStreetMap Nominatim: node 4342152469 「ကန်ကြီးတောင့်မြို့」",
          caution="MMBusTicketのヤンゴン→カンジダウは、町名が行き先として使えず検索エラーでした。Wikipedia「Kangyidaunt Township」は、ヤンゴンからパテインへ向かう道路がこの郡を通ると書いています。近い大きな町はパテインです。料金と時間は未確認です。"),
    place("lemyethna", "レメッナー", "လေးမျက်နှာ", "Lemyethna", 17.600007, 95.1773645, "エーヤワディ地域", "OpenStreetMap Overpass: node 12989812810 「လေးမျက်နှာ」",
          caution="直行便は見つかっていません。Wikipedia「Lemyethna Township」は、米などが水路と道路でヒンタダ、パテイン、ヤンゴン方面へ運ばれると書いています。近い大きな町はヒンタダまたはパテインです。料金と時間は未確認です。"),
    place("yekyi", "イェーチー", "ရေကြည်", "Yekyi", 17.3422261, 95.1133498, "エーヤワディ地域", "OpenStreetMap Overpass: node 7194931739 「ရေကြည်မြို့」",
          caution="直行便は見つかっていません。Wikipedia「Yekyi Township」は、グワ〜ガティンジャン道路がこの郡を通ると書いています。近い大きな町の目安はガティンジャン方面です。料金と時間は未確認です。"),
    place("myaung", "ミャウン", "မြောင်", "Myaung", 21.8318746, 95.4224842, "ザガイン地域", "OpenStreetMap Nominatim: node 4813671431 「မြောင်」",
          caution="直行便は見つかっていません。Wikipedia「Myaung Township」は、モンユワ〜マンダレー道路から分かれるミャウン〜パインマー道路で行けると書いています。近い大きな町はモンユワ方面です。料金と時間は未確認です。"),
    place("hlegu", "レグー", "လှည်းကူး", "Hlegu", 17.0946935, 96.2198530, "ヤンゴン地域", "OpenStreetMap Nominatim: node 13461544395 「လှည်းကူးမြို့」",
          caution="MMBusTicketのヤンゴン→レグー（2026-12-30発）では便が見つかりませんでした。同じ日のヤンゴン→シンガインの掲載経路には、Yangon-Hlegu-Inn Ta Kaw-Bago とレグーが入っています。レグーで降りられるか、料金は未確認です。近い大きな町はヤンゴンです。"),
]

def bus(pid, ja, label, dest, fare, time, ops, detail, caution=None):
    opt = {
        "title": "高速バス（MMBusTicketの掲載）",
        "steps": [{"from": "ヤンゴン", "to": ja, "mode": "バス", "fare": fare, "time": time, "depart": "ヤンゴン（乗り場は便による）"}],
        "fare": fare, "time": time, "departure": "ヤンゴン（乗り場は便による）",
        "notes": [detail, "会社：" + ops + "。", "料金・時間は目安です。確認日 2026-12-29。掲載は1つの予約サイトだけなので、運行確認にはしていません。"],
        "sources": [bus_src(label, dest)],
        "status": "目安", "checked": CHECKED, "verification_status": "不明", "flag": "new",
    }
    if caution:
        opt["caution"] = caution
    return {"from": "yangon", "to": pid, "both": False, "flag": "new", "options": [opt]}

routes = [
    bus("yedashe", "イエダシェ", "Yedashe", "Yedashe", "33,000チャット", "約6時間30分〜8時間（長い便は約16〜20時間30分）", "Shwe Kyun Thit Express",
        "2026-12-30発のMMBusTicket掲載は5便。08:00発は約8時間、09:00発と10:30発は約6時間30分、13:00発は約16時間、17:00発は約20時間30分。料金は33,000チャット。経路はタウンングー、イエダシェ方面です。"),
    bus("kunhing", "クンヘン", "Kunhing", "Kunhing", "115,000〜160,000チャット", "約48〜52時間", "GI Express、High Class、Myat Mandalar Tun Express",
        "2026-12-30発のMMBusTicket掲載は3便。10:00発と11:00発。料金は115,000〜160,000チャット、約48〜52時間。経路はロイレム、ナンサン、クンヘン方面です。",
        caution="掲載に、国民登録証の種類を確認してから買う、旅行制限があるので事前に問い合わせる、という表示があります。出発前に会社へ確認してください。"),
    bus("mongping", "モンピン", "Mongping", "Mongping", "190,000チャット", "約52時間", "High Class",
        "2026-12-30発のMMBusTicket掲載は1便。10:00発、190,000チャット、約52時間。経路はロイレム、クンヘン、モンピン、ケンタン方面です。",
        caution="掲載に、国民登録証の種類を確認してから買う、という表示があります。出発前に会社へ確認してください。"),
    bus("mongyai", "モンヤイ", "Mongyai", "Mongyai", "200,000チャット", "約22時間", "Ayeyarwaddy",
        "2026-12-30発のMMBusTicket掲載は1便。17:00発、200,000チャット、約22時間。経路はナウンチョー、チャウメ、シーポー、モンヤイ、ラシオ方面です。外国人不可の表示があります。",
        caution="経路はチャウメ、シーポー方面を通ります。このあたりは情勢が変わりやすいので、出発前に道路の状況を確認してください。"),
    bus("monghpayak", "モンパヤク", "Monghpyak", "Monghpyak", "175,000〜200,000チャット", "約48〜52時間", "GI Express、High Class、Myat Mandalar Tun Express",
        "2026-12-30発のMMBusTicket掲載は3便。10:00発と11:00発。料金は175,000〜200,000チャット、約48〜52時間。経路はクンヘン、モンピン、ケンタン、モンパヤク、タチレク方面です。",
        caution="掲載に、国民登録証の種類を確認してから買う、という表示があります。出発前に会社へ確認してください。"),
    bus("seikphyu", "セイッピュー", "Seikphyu", "Seikphyu", "40,000チャット", "約11〜14時間", "Ngwe Taunggyi、Wai Phyo Aung Express",
        "2026-12-30発のMMBusTicket掲載は2便。17:00発は約11時間、18:00発は約14時間。料金は40,000チャット。経路はチャウッパンダウン、チョーク、セイッピュー方面です。"),
    {
        "from": "yangon", "to": "paung", "both": False, "flag": "new",
        "options": [{
            "title": "列車（公式時刻表）",
            "steps": [{"from": "ヤンゴン", "to": "パウン", "mode": "列車", "fare": "81列車 オーディナリー 7,000／アッパー 11,000〜12,000チャット", "time": "81列車は約6時間59分。83列車は約5時間10分", "depart": "ヤンゴン中央駅"}],
            "fare": "81列車 オーディナリー 7,000／アッパー 11,000〜12,000チャット",
            "time": "81列車は約6時間59分。83列車は約5時間10分",
            "departure": "ヤンゴン中央駅",
            "notes": [
                "公式時刻表（2026-12-29更新）：81列車 ヤンゴン07:30発、パウン（ပေါင်）14:29着。83列車 05:00発、10:10着。",
                "公式運賃表：ヤンゴン→パウン 81列車 オーディナリー 7,000チャット、アッパー 11,000または12,000チャット。83列車 ファースト 14,000／アッパー 20,000チャット。",
                "公式時刻表と公式運賃表は同じミャンマー鉄道の情報です。1つの発行元なので、運行確認にはしていません。",
                "外国人には安全上の理由で列車の切符を売っていないとの報告があります（Seat61）。買う前に駅で確認してください。",
                "料金・時間は目安です。",
            ],
            "sources": [SRC_RAIL, SRC_FARE],
            "status": "目安", "checked": CHECKED, "verification_status": "不明", "flag": "new",
        }],
    },
]

data = {
    "meta": {
        "title": "ミャンマー路線 追加調査データ 第17弾（郡の町その2）",
        "checked": CHECKED,
        "note": "料金・時間はすべて目安。行き方が1系統のものは不明。便が見つからない町は、出典のある近い町のヒントだけを付けた。既存の運休・危険は触らない。",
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
out = Path("/workspace/myanmar-route-research17/routes_new.json")
out.write_text(json.dumps(data, ensure_ascii=False, indent=1))
print("places", len(places), "routes", len(routes))
