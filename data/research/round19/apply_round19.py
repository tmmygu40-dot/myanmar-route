#!/usr/bin/env python3
"""第19弾：独立した2つ目の日付つき出典が一致した不明を運行確認にする。運休・危険は触らない。"""
import json
from pathlib import Path

PATH = Path("/workspace/myanmar-route/data/routes.json")
CHECKED = "2026-12-29"

def src(name, url, date=CHECKED):
    return {"name": name, "url": url, "checked": CHECKED, "date": date}

LUM_LAW = src(
    "Lumbini 予約サイト Yangon→Lawksawk（2026-12-30発）",
    "https://operator-shopfront-prod.herokuapp.com/operator/lumbini?nationality=local&sourceId=85&destinationId=110&departureDate=2026-12-30&numberOfTravellers=1&lang=en",
)
LUM_PIN = src(
    "Lumbini 予約サイト Yangon→Pindaya（2026-12-30発）",
    "https://operator-shopfront-prod.herokuapp.com/operator/lumbini?nationality=local&sourceId=85&destinationId=111&departureDate=2026-12-30&numberOfTravellers=1&lang=en",
)
DNN_HOP = src(
    "Doe Nyi Naung Express 予約サイト Yangon→Hopong（2026-12-30発）",
    "https://operator-shopfront-prod.herokuapp.com/operator/doenyinaung?nationality=local&sourceId=1149&destinationId=1193&departureDate=2026-12-30&numberOfTravellers=1&lang=en",
)
DNN_PAN = src(
    "Doe Nyi Naung Express 予約サイト Yangon→Mong Pawn（2026-12-30発）",
    "https://operator-shopfront-prod.herokuapp.com/operator/doenyinaung?nationality=local&sourceId=1149&destinationId=1192&departureDate=2026-12-30&numberOfTravellers=1&lang=en",
)
GNLM_SLEEPER = src(
    "Global New Light of Myanmar「Yangon - Bagan Sleeper Train to begin operating on 20 November」（2026年11月13日）",
    "https://www.gnlm.com.mm/yangon-bagan-sleeper-train-to-begin-operating-on-20-november/",
    "2026-11-13",
)
GNLM_NY = src(
    "Global New Light of Myanmar「MR to Operate Special Trains for New Year Holiday Rush」（2026年12月26日）",
    "https://www.gnlm.com.mm/mr-to-operate-special-trains-for-new-year-holiday-rush/",
    "2026-12-26",
)
STAR = src(
    "The Star / Eleven Media「Myanmar Railways to operate additional special trains during Tazaungdaing holiday period」（2026年11月13日）",
    "https://www.thestar.com.my/aseanplus/aseanplus-news/2026/11/13/myanmar-railways-to-operate-additional-special-trains-during-tazaungdaing-holiday-period",
    "2026-11-13",
)

PHONE_DNN = {
    "operator": "Doe Nyi Naung Express",
    "label": "予約サイトに載っている番号",
    "phone": "09792652441",
    "tel": "+959792652441",
    "source": {"name": "Doe Nyi Naung Express 予約サイト", "url": "https://operator-shopfront-prod.herokuapp.com/operator/doenyinaung", "checked": CHECKED},
    "checked": CHECKED,
}
PHONE_RAIL = {
    "operator": "Myanma Railways",
    "label": "鉄道ホットライン",
    "phone": "1188",
    "tel": "1188",
    "source": {"name": "Global New Light of Myanmar「MR to Operate Special Trains for New Year Holiday Rush」（2026年12月26日）", "url": "https://www.gnlm.com.mm/mr-to-operate-special-trains-for-new-year-holiday-rush/", "checked": CHECKED},
    "checked": CHECKED,
}

BAGAN_NOTE = "GNLM（2026年11月13日）は、ヤンゴン〜バガンの寝台列車61列車が2026年11月20日から運行を始めると報じています。出発はヤンゴン16:15、バガン着は翌日12:00で、公式時刻表（2026-12-29更新）の61列車と一致します。公式時刻表では、この61列車がこの町に止まります。2つの独立した日付つき情報なので、運行確認にしました。料金・時間は目安です。"
PYAY_NOTE = "GNLM（2026年12月26日）は、年末年始（2026年12月31日〜2027年1月5日）にヤンゴン〜ピィの特別列車を走らせると報じています。公式時刻表（2026-12-29更新）にもヤンゴン〜ピィ線の列車があります。2つの独立した日付つき情報なので、運行確認にしました。特別列車の記事は途中駅の名前までは書いていません。途中駅に止まることは公式時刻表によります。料金・時間は目安です。"
MLM_NOTE = "GNLM（2026年12月26日）は、年末年始（2026年12月31日〜2027年1月5日）にヤンゴン〜モーラミャインの特別列車を走らせると報じています。公式時刻表（2026-12-29更新）にもこの方面の列車があります。2つの独立した日付つき情報なので、運行確認にしました。特別列車の記事は途中駅の名前までは書いていません。途中駅に止まることは公式時刻表によります。料金・時間は目安です。"
NPT_NOTE = "GNLM（2026年12月26日）は、年末年始（2026年12月31日〜2027年1月5日）にヤンゴン〜ネピドーの特別列車を走らせると報じています。公式時刻表（2026-12-29更新）にもこの方面の列車があります。2つの独立した日付つき情報なので、運行確認にしました。特別列車の記事は途中駅の名前までは書いていません。途中駅に止まることは公式時刻表によります。料金・時間は目安です。"

UPGRADES = [
    {"from": "yangon", "to": "lawksawk", "title_has": "MMBusTicket", "sources": [LUM_LAW],
     "note": "Lumbini の予約サイト（2026-12-30発）にも、ヤンゴン→ロークソー 17:00発、50,000チャット、約16時間があります。MMBusTicketの掲載（50,000チャット、約16時間）と一致したので、運行確認にしました。料金・時間は目安です。"},
    {"from": "yangon", "to": "pindaya", "title_has": "Lumbini", "sources": [LUM_PIN],
     "note": "Lumbini の予約サイト（2026-12-30発）にも、ヤンゴン→ピンダヤ 17:00発、50,000チャット、約16時間があります。経路は Yangon-Kalaw-Pindaya-Lawksawk です。MMBusTicketのLumbini掲載（50,000チャット、約16時間）と一致したので、運行確認にしました。料金・時間は目安です。"},
    {"from": "yangon", "to": "hopong", "title_has": "MMBusTicket", "sources": [DNN_HOP], "phone": PHONE_DNN,
     "note": "Doe Nyi Naung Express の予約サイト（2026-12-30発）にも、ヤンゴン→ホポン 12:00発、70,000チャット、約25時間があります。MMBusTicketの掲載（70,000〜90,000チャット、約25時間〜48時間）の範囲に入るので、運行確認にしました。料金・時間は目安です。"},
    {"from": "yangon", "to": "mongpan", "title_has": "MMBusTicket", "sources": [DNN_PAN], "phone": PHONE_DNN,
     "note": "Doe Nyi Naung Express の予約サイト（2026-12-30発）にも、ヤンゴン→モンパン 12:00発、80,000チャット、約25時間があります。MMBusTicketの掲載（80,000チャット、約25時間）と一致したので、運行確認にしました。料金・時間は目安です。"},
]

for dest in ["tharrawaddy", "minhla_bago", "okpho", "gyobingauk", "zigon", "nattalin", "paungde", "thegon", "myothit", "natmauk"]:
    UPGRADES.append({"from": "yangon", "to": dest, "title_has": "列車", "sources": [GNLM_SLEEPER], "note": BAGAN_NOTE, "phone": PHONE_RAIL})

UPGRADES += [
    {"from": "yangon", "to": "pyay", "title_has": "71列車", "sources": [GNLM_NY, STAR], "note": PYAY_NOTE, "phone": PHONE_RAIL},
    {"from": "yangon", "to": "waw", "title_has": "列車", "sources": [GNLM_NY, STAR], "note": MLM_NOTE, "phone": PHONE_RAIL},
    {"from": "yangon", "to": "paung", "title_has": "列車", "sources": [GNLM_NY, STAR], "note": MLM_NOTE, "phone": PHONE_RAIL},
    {"from": "yangon", "to": "thanbyuzayat", "title_has": "列車", "sources": [GNLM_NY, STAR], "note": MLM_NOTE, "phone": PHONE_RAIL},
    {"from": "yangon", "to": "bago", "title_has": "列車（公式時刻表の途中駅・バゴー）", "sources": [GNLM_NY, STAR], "note": MLM_NOTE, "phone": PHONE_RAIL},
    {"from": "yangon", "to": "naypyidaw", "title_has": "列車", "sources": [GNLM_NY, STAR], "note": NPT_NOTE, "phone": PHONE_RAIL},
    {"from": "yangon", "to": "pyinmana", "title_has": "列車", "sources": [GNLM_NY], "note": NPT_NOTE, "phone": PHONE_RAIL},
    {"from": "yangon", "to": "tatkon", "title_has": "列車", "sources": [GNLM_NY], "note": NPT_NOTE, "phone": PHONE_RAIL},
    {"from": "yangon", "to": "taungoo", "title_has": "列車（公式時刻表の途中駅・タウンングー）", "sources": [GNLM_NY], "note": NPT_NOTE, "phone": PHONE_RAIL},
]

def add_source(op, s):
    srcs = op.setdefault("sources", [])
    if not any((x.get("url") if isinstance(x, dict) else x) == s["url"] for x in srcs):
        srcs.append(dict(s))

def add_phone(op, phone):
    phones = op.setdefault("operator_phones", [])
    if not any(p.get("phone") == phone["phone"] and p.get("operator") == phone["operator"] for p in phones if isinstance(p, dict)):
        phones.append(dict(phone))

def matches(op, u):
    title = op.get("title") or ""
    if u.get("title_has") and u["title_has"] not in title:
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
                if matches(o, u) and o.get("verification_status") in ("不明", "古い情報", "運行確認"):
                    hits.append(o)
        # prefer currently unknown
        unknown = [o for o in hits if o.get("verification_status") == "不明"]
        if len(unknown) == 1:
            hits = unknown
        if len(hits) != 1:
            raise SystemExit(f"対象が1件ではありません: {u['from']}->{u['to']} {u.get('title_has')} hits={len(hits)} unknown={len(unknown)}")
        op = hits[0]
        if op.get("verification_status") == "運休/危険":
            raise SystemExit("運休・危険は変更しません")
        op["verification_status"] = "運行確認"
        notes = op.setdefault("notes", [])
        if u["note"] not in notes:
            notes.append(u["note"])
        for s in u["sources"]:
            add_source(op, s)
        if u.get("phone"):
            add_phone(op, u["phone"])
        ev = op.setdefault("verification_evidence", [])
        for s in u["sources"]:
            if not any((x.get("url") if isinstance(x, dict) else x) == s["url"] for x in ev):
                ev.append(dict(s))
        op["checked"] = CHECKED
        upgraded += 1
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
