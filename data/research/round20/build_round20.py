#!/usr/bin/env python3
import json
from pathlib import Path

CHECKED = "2026-12-29"
APP = json.loads(Path("/workspace/myanmar-route/data/routes.json").read_text())

SRC_MMBUS = {
    "name": "MMBusTicket「Yangon→Kyaikto」（2026-12-30発の予約掲載）",
    "url": "https://www.mmbusticket.com/main/tripResultsFragment?sourceId=Yangon&destId=Kyaikto&date=2026-12-30&numSeats=1&isForeigner=false&vehicleType=express",
    "checked": CHECKED, "date": CHECKED,
}
SRC_SHWE = {
    "name": "既存のヤンゴン→チャイトー（MMBusTicketとShwe Mandalar、2026-12-30発）",
    "url": "https://shwemandalarexpress.com.mm/buses/Yangon/Kyaikto?departureDate=2026-12-30&passenger=local&seat=1",
    "checked": CHECKED, "date": CHECKED,
}
SRC_MLM = {
    "name": "Myanma Railways 公式 列車時刻表 ヤンゴン〜モーラミャイン（2026-12-29更新）",
    "url": "https://www.railways.gov.mm/train-schedule?section=ygn-mlm&view=grid&lang=en",
    "checked": CHECKED, "date": CHECKED,
}
SRC_MDY = {
    "name": "Myanma Railways 公式 列車時刻表 ヤンゴン〜マンダレー（2026-12-29更新）",
    "url": "https://www.railways.gov.mm/train-schedule?section=ygn-mdy&view=grid&lang=en",
    "checked": CHECKED, "date": CHECKED,
}
SRC_PYAY = {
    "name": "Myanma Railways 公式 列車時刻表 ヤンゴン〜ピィ（2026-12-29更新）",
    "url": "https://www.railways.gov.mm/train-schedule?section=ygn-pyay&view=grid&lang=en",
    "checked": CHECKED, "date": CHECKED,
}
SRC_BGN = {
    "name": "Myanma Railways 公式 列車時刻表 ヤンゴン〜バガン（2026-12-29更新）",
    "url": "https://www.railways.gov.mm/train-schedule?section=ygn-bgn&view=grid&lang=en",
    "checked": CHECKED, "date": CHECKED,
}
SRC_FARE = {
    "name": "Myanma Railways 公式 旅客運賃表",
    "url": "https://www.railways.gov.mm/fares?lang=en",
    "checked": CHECKED, "date": CHECKED,
}
SRC_GNLM = {
    "name": "Global New Light of Myanmar「Yangon - Bagan Sleeper Train to begin operating on 20 November」（2026年11月13日）",
    "url": "https://www.gnlm.com.mm/yangon-bagan-sleeper-train-to-begin-operating-on-20-november/",
    "checked": CHECKED, "date": "2026-11-13",
}

def opt(title, frm, to, mode, fare, time, depart, notes, sources, status):
    return {
        "title": title,
        "steps": [{"from": frm, "to": to, "mode": mode, "fare": fare, "time": time, "depart": depart}],
        "fare": fare, "time": time, "departure": depart,
        "notes": notes,
        "sources": sources,
        "status": "目安",
        "checked": CHECKED,
        "verification_status": status,
        "flag": "new",
    }

bus_note = "2026-12-30発のMMBusTicketに、ヤンゴン→チャイトーのバスが8便あります。例：07:00発 Shwe Ohe Express 20,000チャット、チャイトー着予定11:00、約4時間。料金は20,000〜30,000チャットです。既存のヤンゴン→チャイトーは、MMBusTicketとShwe Mandalarの掲載で運行確認になっています。キンプンやゴールデンロックまでは、チャイトーからの続きの料金と便は新しく確認できていません。古い案内では、チャイトーからキンプンへ乗り合いピックアップがありました。料金・時間は目安です。"

routes = [
    {"from": "yangon", "to": "kinpun", "both": False, "flag": "new", "options": [
        opt("高速バス（ヤンゴン→チャイトー。キンプンへは乗り換え）", "ヤンゴン", "チャイトー", "バス", "20,000〜30,000チャット", "約4時間（便による）", "ヤンゴン",
            [bus_note, "掲載はチャイトーまでです。キンプン到着の運行確認にはしていません。"],
            [SRC_MMBUS, SRC_SHWE], "不明")
    ]},
    {"from": "yangon", "to": "kyaiktiyo", "both": False, "flag": "new", "options": [
        opt("高速バス（ヤンゴン→チャイトー。ゴールデンロックへは乗り換え）", "ヤンゴン", "チャイトー", "バス", "20,000〜30,000チャット", "約4時間（便による）", "ヤンゴン",
            [bus_note, "掲載はチャイトーまでです。ゴールデンロック到着の運行確認にはしていません。"],
            [SRC_MMBUS, SRC_SHWE], "不明"),
        opt("列車（チャイトー駅まで・公式時刻表）", "ヤンゴン", "チャイトー駅", "列車", "81列車 オーディナリー 4,000／アッパー 7,000チャット。83列車 ファースト 9,000／アッパー 13,000チャット", "81列車は約3時間56分。83列車は約3時間11分", "ヤンゴン中央駅",
            ["公式時刻表（2026-12-29更新）：81列車 ヤンゴン07:30発、チャイトー（ကျိုက်ထို）11:26着。83列車 05:00発、08:11着。",
             "公式運賃表：ヤンゴン→チャイトー 81列車 オーディナリー 4,000／アッパー 7,000チャット。83列車 ファースト 9,000／アッパー 13,000チャット。",
             "列車はチャイトー駅までです。ゴールデンロックへは駅からの続きがあります。続きの今の料金は新しく確認できていません。",
             "公式時刻表と公式運賃表は同じミャンマー鉄道の情報です。不明として追加します。料金・時間は目安です。"],
            [SRC_MLM, SRC_FARE], "不明"),
    ]},
    {"from": "yangon", "to": "taikkyi", "both": False, "flag": "new", "options": [
        opt("列車（公式時刻表・タイッヂー）", "ヤンゴン", "タイッヂー", "列車", "61列車 オーディナリー 2,000／アッパー 3,000／寝台 4,000チャット。71列車 オーディナリー 2,000／アッパー 3,000チャット", "61列車は約1時間37分。71列車は約2時間15分", "ヤンゴン中央駅",
            ["公式時刻表（2026-12-29更新）：61列車 ヤンゴン16:15発、タイッヂー（တိုက်ကြီး）17:52着。71列車 11:00発、13:15着。73列車 05:30発、06:57着。",
             "公式運賃表：ヤンゴン→タイッヂー 61列車 オーディナリー 2,000／アッパー 3,000／寝台 4,000チャット。71列車 オーディナリー 2,000／アッパー 3,000チャット。",
             "GNLM（2026年11月13日）は、ヤンゴン〜バガンの寝台列車61列車が2026年11月20日から運行を始めると報じています。公式時刻表では61列車がタイッヂーに止まります。2つの独立した日付つき情報なので、運行確認にしました。",
             "料金・時間は目安です。"],
            [SRC_BGN, SRC_PYAY, SRC_FARE, SRC_GNLM], "運行確認"),
    ]},
    {"from": "mandalay", "to": "kyaukse", "both": False, "flag": "new", "options": [
        opt("列車（公式時刻表・マンダレー→チャウッセー）", "マンダレー", "チャウッセー", "列車", "4列車 ファースト 3,000／アッパー 4,000チャット", "約55分", "マンダレー駅",
            ["公式時刻表（2026-12-29更新）：4列車 マンダレー06:00発、チャウッセー（ကျောက်ဆည်）06:55着。",
             "公式運賃表：マンダレー→チャウッセー 4列車 ファースト 3,000／アッパー 4,000チャット。",
             "公式時刻表と公式運賃表は同じミャンマー鉄道の情報です。不明として追加します。料金・時間は目安です。"],
            [SRC_MDY, SRC_FARE], "不明"),
    ]},
    {"from": "bago", "to": "mawlamyine", "both": False, "flag": "new", "options": [
        opt("列車（公式時刻表・バゴー→モーラミャイン）", "バゴー", "モーラミャイン", "列車", "81列車 オーディナリー 5,000〜6,000／アッパー 9,000〜10,000チャット。83列車 ファースト 12,000／アッパー 17,000チャット", "81列車は約6時間49分。83列車は約4時間49分", "バゴー駅",
            ["公式時刻表（2026-12-29更新）：81列車 バゴー09:01発、モーラミャイン15:50着。83列車 バゴー06:11発、モーラミャイン11:00着。",
             "公式運賃表：バゴー→モーラミャイン 81列車 オーディナリー 5,000または6,000チャット、アッパー 9,000または10,000チャット。83列車 ファースト 12,000／アッパー 17,000チャット。",
             "公式時刻表と公式運賃表は同じミャンマー鉄道の情報です。不明として追加します。料金・時間は目安です。"],
            [SRC_MLM, SRC_FARE], "不明"),
    ]},
    {"from": "mawlamyine", "to": "bago", "both": False, "flag": "new", "options": [
        opt("列車（公式時刻表・モーラミャイン→バゴー）", "モーラミャイン", "バゴー", "列車", "82列車 オーディナリー 6,000／アッパー 10,000チャット。84列車 ファースト 12,000／アッパー 17,000チャット", "82列車は約6時間32分。84列車は約4時間45分", "モーラミャイン駅",
            ["公式時刻表（2026-12-29更新）：82列車 モーラミャイン07:30発、バゴー14:02着。84列車 モーラミャイン12:00発、バゴー16:45着。",
             "公式運賃表：モーラミャイン→バゴー 82列車 オーディナリー 6,000／アッパー 10,000チャット。84列車 ファースト 12,000／アッパー 17,000チャット。",
             "公式時刻表と公式運賃表は同じミャンマー鉄道の情報です。不明として追加します。料金・時間は目安です。"],
            [SRC_MLM, SRC_FARE], "不明"),
    ]},
    {"from": "mawlamyine", "to": "kyaikto", "both": False, "flag": "new", "options": [
        opt("列車（公式時刻表・モーラミャイン→チャイトー）", "モーラミャイン", "チャイトー", "列車", "82列車 オーディナリー 4,000／アッパー 6,000チャット。84列車 ファースト 7,000／アッパー 10,000チャット", "82列車は約3時間53分。84列車は約2時間41分", "モーラミャイン駅",
            ["公式時刻表（2026-12-29更新）：82列車 モーラミャイン07:30発、チャイトー11:23着。84列車 モーラミャイン12:00発、チャイトー14:41着。",
             "公式運賃表：モーラミャイン→チャイトー 82列車 オーディナリー 4,000／アッパー 6,000チャット。84列車 ファースト 7,000／アッパー 10,000チャット。",
             "公式時刻表と公式運賃表は同じミャンマー鉄道の情報です。不明として追加します。料金・時間は目安です。"],
            [SRC_MLM, SRC_FARE], "不明"),
    ]},
    {"from": "mawlamyine", "to": "thaton", "both": False, "flag": "new", "options": [
        opt("列車（公式時刻表・モーラミャイン→タトン）", "モーラミャイン", "タトン", "列車", "82列車 オーディナリー 2,000／アッパー 3,000チャット。84列車 ファースト 4,000／アッパー 5,000チャット", "82列車は約1時間56分。84列車は約1時間22分", "モーラミャイン駅",
            ["公式時刻表（2026-12-29更新）：82列車 モーラミャイン07:30発、タトン09:26着。84列車 モーラミャイン12:00発、タトン13:22着。",
             "公式運賃表：モーラミャイン→タトン 82列車 オーディナリー 2,000／アッパー 3,000チャット。84列車 ファースト 4,000／アッパー 5,000チャット。",
             "公式時刻表と公式運賃表は同じミャンマー鉄道の情報です。不明として追加します。料金・時間は目安です。"],
            [SRC_MLM, SRC_FARE], "不明"),
    ]},
    {"from": "bago", "to": "naypyidaw", "both": False, "flag": "new", "options": [
        opt("列車（公式時刻表・バゴー→ネピドー）", "バゴー", "ネピドー", "列車", "3列車 ファースト 16,000／アッパー 23,000チャット", "3列車は約4時間13分", "バゴー駅",
            ["公式時刻表（2026-12-29更新）：3列車 バゴー07:04発、ネピドー11:17着。5列車 バゴー08:04発、ネピドー12:17着。",
             "公式運賃表：バゴー→ネピドー 3列車 ファースト 16,000／アッパー 23,000チャット。",
             "公式時刻表と公式運賃表は同じミャンマー鉄道の情報です。不明として追加します。料金・時間は目安です。"],
            [SRC_MDY, SRC_FARE], "不明"),
    ]},
]

added = {(r["from"], r["to"]) for r in routes}
tips = []
for r in APP["routes"]:
    sts = [o.get("verification_status") for o in r["options"]]
    if not sts or not all(s == "古い情報" for s in sts):
        continue
    if (r["from"], r["to"]) in added:
        continue
    tips.append({
        "from": r["from"], "to": r["to"], "type": "tip",
        "tip": {
            "text_ja": "2025年以降の情報が見つからない",
            "checked": CHECKED,
        },
    })

data = {
    "meta": {
        "title": "ミャンマー路線 追加調査データ 第20弾（古い情報だけの路線）",
        "checked": CHECKED,
        "note": "古い情報だけの路線に、今の日付つき掲載を新しい行き方として足す。古い行き方は残す。見つからない路線には短い注記を付ける。運休・危険は触らない。",
        "preserve_direction": True,
    },
    "places": [],
    "stops": [],
    "routes": routes,
    "corrections_to_existing": [],
    "verification_log": [],
    "common_problems": [],
    "option_updates": tips,
    "route_phone_updates": [],
}
out = Path("/workspace/myanmar-route-research20/routes_new.json")
out.write_text(json.dumps(data, ensure_ascii=False, indent=1))
print("new routes", len(routes), "tips", len(tips))
