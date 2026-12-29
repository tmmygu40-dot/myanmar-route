#!/usr/bin/env python3
"""第18弾：独立した2つ目の日付つき出典が一致した不明を運行確認にする。運休・危険は触らない。"""
import json
from pathlib import Path

PATH = Path("/workspace/myanmar-route/data/routes.json")
CHECKED = "2026-12-29"

def src(name, url):
    return {"name": name, "url": url, "checked": CHECKED, "date": CHECKED}

SHWE_TATKON = src(
    "Shwe Mandalar Express 予約サイト Yangon→Tatkon（2026-12-30発）",
    "https://shwemandalarexpress.com.mm/buses/Yangon/Tatkon?departureDate=2026-12-30&passenger=local&seat=1",
)
MM_TATKON = src(
    "Mandalar Minn Express 予約サイト Yangon→Tatkon（2026-12-30発）",
    "https://operator-shopfront-prod.herokuapp.com/operator/mandalarminn?nationality=local&sourceId=194&destinationId=198&departureDate=2026-12-30&numberOfTravellers=1&lang=en",
)
ELITE = src(
    "Elite Express 公式 Today Trips（2026-12-29の当日便一覧）",
    "https://www.eliteexpressmyanmar.com/en/today-trips/todaybus",
)
SHWE_SINT = src(
    "Shwe Mandalar Express 予約サイト Yangon→Sintgaing（2026-12-30発）",
    "https://shwemandalarexpress.com.mm/buses/Yangon/Sintgaing?departureDate=2026-12-30&passenger=local&seat=1",
)
MM_SINT = src(
    "Mandalar Minn Express 予約サイト Yangon→Sintgaing（2026-12-30発）",
    "https://operator-shopfront-prod.herokuapp.com/operator/mandalarminn?nationality=local&sourceId=194&destinationId=1964&departureDate=2026-12-30&numberOfTravellers=1&lang=en",
)

def myat(label, source, dest, date="2026-12-30"):
    return src(
        f"Myat Mandalar Tun Express 予約サイト {label}（{date}発）",
        f"https://operator-shopfront-prod.herokuapp.com/operator/myatmandalartun?nationality=local&sourceId={source}&destinationId={dest}&departureDate={date}&numberOfTravellers=1&lang=en",
    )

UPGRADES = [
    {
        "from": "yangon", "to": "lewe", "title_has": "MMBusTicket",
        "sources": [myat("Yangon→Lewe", 150, 3307)],
        "note": "Myat Mandalar Tun Express の予約サイト（2026-12-30発）にも、ヤンゴン→レウェがあります。09:00発 42,000チャット 約7時間、17:30発 42,000チャット 約5時間。MMBusTicketの掲載（33,000〜42,000チャット、約5〜7時間）と料金・時間が一致したので、運行確認にしました。料金・時間は目安です。",
    },
    {
        "from": "yangon", "to": "tatkon", "title_has": "MMBusTicket",
        "sources": [SHWE_TATKON, MM_TATKON, ELITE],
        "fare": "35,000〜47,000チャット",
        "note": "独立した予約サイトでも、2026-12-30発または当日のヤンゴン→タッコンが出ています。Shwe Mandalar は08:00発と20:30発、約8時間、40,000〜45,000チャット。Mandalar Minn は07:00発 約9時間と11:00発 約8時間30分、37,000チャット。Elite Express の当日便一覧（2026-12-29）は19:00発 47,000チャットと20:00発 35,000チャット。料金はサイトにより違うので、35,000〜47,000チャットの幅で載せます。運行確認にしました。料金・時間は目安です。",
    },
    {
        "from": "yangon", "to": "sintgaing", "title_has": "MMBusTicket",
        "sources": [SHWE_SINT, MM_SINT],
        "note": "独立した予約サイトでも、2026-12-30発のヤンゴン→シンガインが出ています。Mandalar Minn は08:00発と19:00発、45,000チャット、約9時間30分。Shwe Mandalar は13:30発、45,000〜50,000チャット、表示は約16時間。MMBusTicketの掲載は45,000〜60,000チャット、約9時間30分〜12時間（長い便は約16〜20時間）。料金は重なり、運行確認にしました。所要時間の表示はサイトにより違います。料金・時間は目安です。",
    },
    {
        "from": "yangon", "to": "kunhing", "title_has": "MMBusTicket",
        "sources": [myat("Yangon→Kunhing", 150, 3564)],
        "note": "Myat Mandalar Tun Express の予約サイト（2026-12-30発）にも、ヤンゴン→クンヘン 11:00発、130,000チャット、約48時間があります。MMBusTicketの掲載（115,000〜160,000チャット、約48〜52時間）の範囲に入るので、運行確認にしました。料金・時間は目安です。",
    },
    {
        "from": "yangon", "to": "monghpayak", "title_has": "MMBusTicket",
        "sources": [myat("Yangon→Monghpyak", 150, 3561)],
        "note": "Myat Mandalar Tun Express の予約サイト（2026-12-30発）にも、ヤンゴン→モンパヤク 11:00発、190,000チャット、約48時間があります。MMBusTicketの掲載（175,000〜200,000チャット、約48〜52時間）の範囲に入るので、運行確認にしました。料金・時間は目安です。",
    },
    {
        "from": "yangon", "to": "loilem", "title_has": "MMBusTicket",
        "sources": [myat("Yangon→Loilem", 150, 3567)],
        "note": "Myat Mandalar Tun Express の予約サイト（2026-12-30発）にも、ヤンゴン→ロイレム 11:00発、130,000チャットがあります。料金はMMBusTicketの掲載（100,000〜140,000チャット）の範囲に入ります。所要時間は、会社サイトの表示が約67時間で、MMBusTicketの約25〜52時間より長く出ています。表示の到着は先の町までの可能性があります。運行はあるので運行確認にしましたが、時間は目安として幅を残します。",
    },
    {
        "from": "yangon", "to": "nansang", "title_has": "MMBusTicket",
        "sources": [myat("Yangon→Namsang", 150, 3566)],
        "note": "Myat Mandalar Tun Express の予約サイト（2026-12-30発）にも、ヤンゴン→ナンサン 11:00発、130,000チャットがあります。料金はMMBusTicketの掲載（100,000〜140,000チャット）の範囲に入ります。会社サイトの所要時間は約69時間で、ナンサンまでの約25時間ではなく、先へ続く便の表示の可能性があります。運行はあるので運行確認にしました。時間は目安です。",
    },
    {
        "from": "yangon", "to": "pwintbyu", "title_has": "MMBusTicket",
        "sources": [ELITE],
        "note": "Elite Express の公式当日便一覧（2026-12-29）に、ヤンゴン→プウィンビュー（Pwintphyu）19:00発、エコノミー 50,000チャットがあります。MMBusTicketの掲載（50,000〜60,000チャット）と料金が重なるので、運行確認にしました。料金・時間は目安です。",
    },
    {
        "from": "yangon", "to": "sagaing", "title_has": "MMBusTicket",
        "sources": [myat("Yangon→Sagaing", 150, 157)],
        "note": "Myat Mandalar Tun Express の予約サイト（2026-12-30発）にも、ヤンゴン→ザガインがあります。17:00発 50,000チャット 約11時間、19:30発 70,000チャット 約11時間。MMBusTicketの掲載（45,000〜75,000チャット、約11時間〜21時間）の範囲に入るので、運行確認にしました。料金・時間は目安です。",
    },
    {
        "from": "mandalay", "to": "myaungmya", "title_has": "マンダレー", "fare_has": "65,000", "time_has": "15時間",
        "sources": [myat("Mandalay→Myaungmya", 151, 2305)],
        "note": "Myat Mandalar Tun Express の予約サイト（2026-12-30発）にも、マンダレー→ミャウンミャ 18:00発、65,000チャット、約15時間があります。MMBusTicketの掲載と一致したので、運行確認にしました。料金・時間は目安です。",
    },
    {
        "from": "mandalay", "to": "myaungmya", "notes_has": "ミャウンミャ 13:00発",
        "sources": [myat("Myaungmya→Mandalay", 2305, 151)],
        "note": "Myat Mandalar Tun Express の予約サイト（2026-12-30発）にも、ミャウンミャ→マンダレー 13:00発、65,000チャット、約13時間30分があります。MMBusTicketの掲載と一致したので、運行確認にしました。料金・時間は目安です。",
        "notes_has": "ミャウンミャ 13:00発",
    },
    {
        "from": "mandalay", "to": "pyapon", "title_has": "Myat Mandalar Tun", "fare_has": "60,000", "notes_has": "マンダレー 18:00発",
        "sources": [myat("Mandalay→Pyapon", 151, 6084)],
        "note": "Myat Mandalar Tun Express の予約サイト（2026-12-30発）にも、マンダレー→ピャポン 18:00発、60,000チャット、約12時間があります。MMBusTicketの掲載と一致したので、運行確認にしました。料金・時間は目安です。",
    },
    {
        "from": "mandalay", "to": "pyapon", "title_has": "Myat Mandalar Tun", "notes_has": "ピャポン 14:00発",
        "sources": [myat("Pyapon→Mandalay", 6084, 151)],
        "note": "Myat Mandalar Tun Express の予約サイト（2026-12-30発）にも、ピャポン→マンダレー 14:00発、60,000チャット、約11時間があります。MMBusTicketの掲載と一致したので、運行確認にしました。料金・時間は目安です。",
    },
    {
        "from": "mandalay", "to": "bogale", "title_has": "Myat Mandalar Tun", "notes_has": "マンダレー 18:00発",
        "sources": [myat("Mandalay→Bogale", 151, 6085)],
        "note": "Myat Mandalar Tun Express の予約サイト（2026-12-30発）にも、マンダレー→ボガレ 18:00発、65,000チャット、約12時間があります。MMBusTicketの掲載と一致したので、運行確認にしました。料金・時間は目安です。",
    },
    {
        "from": "mandalay", "to": "bogale", "title_has": "Myat Mandalar Tun", "notes_has": "ボガレ 13:00発",
        "sources": [myat("Bogale→Mandalay", 6085, 151)],
        "note": "Myat Mandalar Tun Express の予約サイト（2026-12-30発）にも、ボガレ→マンダレー 13:00発、65,000チャット、約12時間があります。MMBusTicketの掲載と一致したので、運行確認にしました。料金・時間は目安です。",
    },
]

def add_source(op, s):
    srcs = op.setdefault("sources", [])
    if not any((x.get("url") if isinstance(x, dict) else x) == s["url"] for x in srcs):
        srcs.append(dict(s))

def matches(op, u):
    title = op.get("title") or ""
    notes = " ".join(op.get("notes") or [])
    if u.get("title_has") and u["title_has"] not in title and u["title_has"] not in notes:
        return False
    if u.get("fare_has") and u["fare_has"] not in str(op.get("fare") or ""):
        return False
    if u.get("time_has") and u["time_has"] not in str(op.get("time") or ""):
        return False
    if u.get("notes_has") and u["notes_has"] not in notes:
        return False
    return True

def main():
    d = json.loads(PATH.read_text())
    upgraded = 0
    for u in UPGRADES:
        hits = []
        for r in d["routes"]:
            if (r["from"], r["to"]) != (u["from"], u["to"]):
                continue
            for o in r["options"]:
                if matches(o, u):
                    hits.append(o)
        if len(hits) != 1:
            raise SystemExit(f"対象が1件ではありません: {u['from']}->{u['to']} {u.get('title_has')} {len(hits)}")
        op = hits[0]
        if op.get("verification_status") == "運休/危険":
            raise SystemExit("運休・危険は変更しません: " + u["to"])
        op["verification_status"] = "運行確認"
        if u.get("fare"):
            op["fare"] = u["fare"]
            if op.get("steps"):
                op["steps"][0]["fare"] = u["fare"]
        notes = op.setdefault("notes", [])
        if u["note"] not in notes:
            notes.append(u["note"])
        for s in u["sources"]:
            add_source(op, s)
        ev = op.setdefault("verification_evidence", [])
        for s in (op.get("sources") or []):
            if isinstance(s, dict) and not any((x.get("url") if isinstance(x, dict) else x) == s.get("url") for x in ev):
                ev.append(dict(s))
        op["checked"] = CHECKED
        upgraded += 1
    # バガン直通列車の解除が残っていること
    bagan = []
    for r in d["routes"]:
        if (r["from"], r["to"]) == ("yangon", "bagan"):
            for o in r["options"]:
                if o.get("title") == "列車":
                    bagan.append(o.get("verification_status"))
    if bagan != ["運行確認"]:
        raise SystemExit("バガン列車の状態が想定と違います: " + str(bagan))
    PATH.write_text(json.dumps(d, ensure_ascii=False, indent=1))
    print("upgraded", upgraded)

if __name__ == "__main__":
    main()
