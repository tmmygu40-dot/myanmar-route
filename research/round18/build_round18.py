#!/usr/bin/env python3
import json
from pathlib import Path

CHECKED = "2026-12-29"
SRC = {
    "name": "MMBusTicket「Yangon→Mong Pawn」（2026-12-30発の予約掲載）",
    "url": "https://www.mmbusticket.com/main/tripResultsFragment?sourceId=Yangon&destId=Mong%20Pawn&date=2026-12-30&numSeats=1&isForeigner=false&vehicleType=local",
    "checked": CHECKED,
    "date": CHECKED,
}
place = {
    "id": "mongpan",
    "ja": "モンパン",
    "my": "မိုင်းပန်",
    "en": "Mong Pan",
    "kind": "town",
    "region": "シャン州",
    "aliases": ["Mong Pan", "Mongpan", "Mong Pawn", "モンパン"],
    "lat": 20.3186811,
    "lng": 98.3619030,
    "coord_source": "OpenStreetMap Overpass: node 1177393937 town 「မိုင်းပန်」 name:en Mongpan",
    "coord_checked": CHECKED,
}
route = {
    "from": "yangon",
    "to": "mongpan",
    "both": False,
    "flag": "new",
    "options": [{
        "title": "バス（MMBusTicketの掲載）",
        "steps": [{"from": "ヤンゴン", "to": "モンパン", "mode": "バス", "fare": "80,000チャット", "time": "約25時間", "depart": "ヤンゴン 12:00"}],
        "fare": "80,000チャット",
        "time": "約25時間",
        "departure": "ヤンゴン 12:00",
        "notes": [
            "2026-12-30発のMMBusTicket掲載は1便。Doe Nyi Naung、12:00発、80,000チャット、約25時間。到着予定は翌日13:00。",
            "経路はピョーベ、カロー、アウンパン、ヘーホー、タウンジー、ホポン、モンパン、ロイレム、ピンロン、ナンサン方面です。",
            "外国人不可の表示があります。国民登録証と、区の推薦状、警察の推薦状が必要という表示があります。",
            "料金・時間は目安です。確認日 2026-12-29。掲載は1つの予約サイトだけなので、運行確認にはしていません。",
        ],
        "sources": [SRC],
        "status": "目安",
        "checked": CHECKED,
        "verification_status": "不明",
        "flag": "new",
        "caution": "外国人不可の表示があります。出発前に会社へ確認してください。",
    }],
}
data = {
    "meta": {
        "title": "ミャンマー路線 追加調査データ 第18弾（モンパン追加と運行確認）",
        "checked": CHECKED,
        "note": "モンパンを追加。不明の運行確認への変更は apply_round18.py で行う。",
        "preserve_direction": True,
    },
    "places": [place],
    "stops": [],
    "routes": [route],
    "corrections_to_existing": [],
    "verification_log": [],
    "common_problems": [],
    "option_updates": [],
    "route_phone_updates": [],
}
out = Path("/workspace/myanmar-route-research18/routes_new.json")
out.write_text(json.dumps(data, ensure_ascii=False, indent=1))
print("wrote", out)
