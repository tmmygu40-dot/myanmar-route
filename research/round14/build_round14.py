#!/usr/bin/env python3
import json
from pathlib import Path

CHECKED = "2026-12-29"

def src(name, url, date="2026-12-29"):
    return {"name": name, "url": url, "checked": CHECKED, "date": date}

def mmbus(a, b, date):
    return src(
        f"MMBusTicket「{a}→{b}」（{date}発の予約掲載）",
        f"https://www.mmbusticket.com/main/search?sourceId={a}&destinationId={b}&departureDate={date}&numberOfSeats=1&isForeigner=false&searchType=express",
    )

def mms(a, b, sid, did, date):
    return src(
        f"Mandalar Minn Express 予約サイト {a}→{b}（{date}発）",
        f"https://operator-shopfront-prod.herokuapp.com/operator/mandalarminn?nationality=local&sourceId={sid}&destinationId={did}&departureDate={date}&numberOfTravellers=1&lang=en",
    )

def jj(a, b, date_dmy, date_iso):
    return src(
        f"JJ Express 公式予約 {a}→{b}（{date_iso}発）",
        f"https://www.jjexpress.net/buses/{a}/{b}?is_foreigner=false&passenger_type=male&departure_date={date_dmy}&adult=1&type=bus",
    )

def elite():
    return src(
        "Elite Express 公式 Today Trips（2026-12-29の当日便一覧）",
        "https://www.eliteexpressmyanmar.com/en/today-trips/todaybus",
    )

def sme(a, b, date):
    return src(
        f"Shwe Mandalar Express 予約サイト {a}→{b}（{date}発）",
        f"https://shwemandalarexpress.com.mm/buses/{a}/{b}?departureDate={date}&passenger=local&seat=1",
    )

FOREIGN = "多くの便に「Foreigner Not Allowed（外国人不可）」や国民登録証（NRC）の表示があります。便ごとに確認してください。"
MMS_FOREIGN = "Mandalar Minnの表示は、国民登録証（NRC）と、外国人はImmigration Form Cが必要、です。便ごとに確認してください。"

def option(title, frm, to, fare, time, departure, notes, sources, status, caution=None):
    return {
        "title": title,
        "steps": [{"from": frm, "to": to, "mode": "バス", "fare": fare, "time": time, "depart": None}],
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

def route(frm, to, opt):
    return {"from": frm, "to": to, "both": False, "flag": "new", "options": [opt], "tips": []}

routes = []

routes.append(route("yangon", "mawlamyine", option(
    "高速バス（MMBusTicketとMandalar Minnの掲載）",
    "ヤンゴン", "モーラミャイン",
    "28,000〜43,000チャット",
    "約7〜8時間30分",
    "ヤンゴン（乗り場は便による）",
    [
        "2026-12-31発のMMBusTicket掲載は12便。料金は28,000〜43,000チャット。2026-12-30発も便がありました。",
        "同じ日のMandalar Minn公式予約にも便があります。07:30 VIP 43,000チャット、約7時間。08:00 Standard 33,000チャット、約7時間30分。08:30 VIP 43,000チャット。",
        "以前から載っているバス6,000〜12,000チャットは古い情報です。消していません。",
        "列車の運行確認は、このバスとは別の行き方です。",
        FOREIGN,
        MMS_FOREIGN,
    ],
    [mmbus("Yangon", "Mawlamyine", "2026-12-31"), mms("Yangon", "Mawlamyine", "194", "220", "2026-12-31")],
    "運行確認",
    FOREIGN,
)))

routes.append(route("mawlamyine", "yangon", option(
    "高速バス（MMBusTicketとMandalar Minnの掲載）",
    "モーラミャイン", "ヤンゴン",
    "28,000〜43,000チャット",
    "約6時間30分〜7時間30分",
    "モーラミャイン（乗り場は便による）",
    [
        "2026-12-31発のMMBusTicket掲載は11便。料金は28,000〜43,000チャット。",
        "同じ日のMandalar Minn公式予約にも便があります。07:30 VIP 43,000チャット、08:00 Standard 33,000チャット。所要約6時間30分。",
        "以前から載っている列車の古い情報は消していません。",
        FOREIGN,
        MMS_FOREIGN,
    ],
    [mmbus("Mawlamyine", "Yangon", "2026-12-31"), mms("Mawlamyine", "Yangon", "220", "194", "2026-12-31")],
    "運行確認",
    FOREIGN,
)))

routes.append(route("mandalay", "bagan", option(
    "バス・小型車（MMBusTicketとJJ Expressの掲載）",
    "マンダレー", "バガン（ニャウンウー）",
    "MMBusTicket 40,000〜50,000チャット、JJ Express 36,800チャット",
    "約5〜6時間",
    "マンダレー（乗り場は便による）",
    [
        "2026-12-31発のMMBusTicket掲載は6便。料金は40,000〜50,000チャット。例：06:00 Sein Nan Soe 小型車、約5時間。",
        "同じ日のJJ Express公式予約は07:30と14:00、36,800チャット、約5時間。",
        "料金は会社と車種で違います。目安です。",
        "以前から載っている古いバス料金は消していません。",
        "国民登録証（NRC）の表示があります。便ごとに確認してください。",
    ],
    [mmbus("Mandalay", "Bagan/Nyaung-U", "2026-12-31"), jj("Mandalay", "Bagan", "31-12-2026", "2026-12-31")],
    "運行確認",
    "国民登録証（NRC）の表示があります。便ごとに確認してください。",
)))

elite_rows = [
    ("chauk", "チャウッ", "45,000チャット", "18:30", "Executive Class", "2026-12-31発のMMBusTicket掲載は2便。どちらも40,000チャット。17:00と18:00。"),
    ("magway", "マグウェ", "40,000チャット", "19:00", "Economy Class", "2026-12-31発のMMBusTicket掲載は16便。料金は40,000〜60,000チャット。"),
    ("minbu", "ミンブ", "40,000チャット", "19:00", "Economy Class", "以前のMMBusTicket掲載（2026-12-30発）は45,000〜60,000チャット。"),
    ("salin", "サリン", "50,000チャット", "19:00", "Economy Class", "以前のMMBusTicket掲載（2026-12-30発）は50,000〜60,000チャット。"),
    ("taungdwingyi", "タウンドウィンジー", "40,000チャット", "19:00", "Economy Class", "2026-12-30発のMMBusTicket掲載は40,000〜45,000チャット。Eliteの当日一覧にも、ヤンゴン→タウンドウィンジー 19:00発 40,000チャットがあります。"),
]
mm_names = {"chauk": "Chauk", "magway": "Magway", "minbu": "Minbu", "salin": "Salin", "taungdwingyi": "Taungdwingyi"}
for dest, ja, fare, dep, cls, mmnote in elite_rows:
    date = "2026-12-31" if dest in ("chauk", "magway") else "2026-12-30"
    routes.append(route("yangon", dest, option(
        "高速バス（MMBusTicketとElite Expressの掲載）",
        "ヤンゴン", ja,
        f"Elite Express {fare}。{mmnote.split('。')[0]}",
        "便による（目安）",
        "ヤンゴン（乗り場は便による）",
        [
            mmnote,
            f"Elite Express公式の当日便一覧（2026-12-29確認）に、ヤンゴン→{ja} {dep}発 {cls} {fare}があります。",
            "2つの日付つき掲載が同じ向きで一致したので、運行確認にしました。料金は目安です。",
            "以前から載っている行き方は消していません。",
        ],
        [mmbus("Yangon", mm_names[dest], date), elite()],
        "運行確認",
    )))

routes.append(route("yangon", "nyaung_shwe", option(
    "高速バス（Elite Expressの当日便一覧）",
    "ヤンゴン", "ニャウンシュエ（インレー湖）",
    "70,000チャット",
    "所要時間は一覧に表示なし",
    "ヤンゴン",
    [
        "Elite Express公式の当日便一覧（2026-12-29確認）に、ヤンゴン→ニャウンシュエ 18:00発と19:30発、Business Class 70,000チャットがあります。",
        "MMBusTicketでは2026-12-30発も2026-12-31発も、ヤンゴン→ニャウンシュエの便は見つかりませんでした。",
        "日付つきの出典はElite 1つなので、不明のままです。",
        "以前から載っている夜行バスの古い情報は消していません。",
    ],
    [elite()],
    "不明",
)))

routes.append(route("mandalay", "kalaw", option(
    "高速バス（MMBusTicketの掲載）",
    "マンダレー", "カロー",
    "40,000〜60,000チャット",
    "約6〜12時間30分",
    "マンダレー（乗り場は便による）",
    [
        "2026-12-31発のMMBusTicket掲載は10便。料金は40,000〜60,000チャット。",
        "Mandalar Minn公式予約では、同じ日のマンダレー→カローの便は見つかりませんでした。",
        "出典は予約サイト1つなので、不明のままです。",
        "以前から載っている古い情報は消していません。",
        FOREIGN,
    ],
    [mmbus("Mandalay", "Kalaw", "2026-12-31")],
    "不明",
    FOREIGN,
)))

routes.append(route("mawlamyine", "hpa_an", option(
    "バス（MMBusTicketの掲載）",
    "モーラミャイン", "パアン",
    "8,000チャット",
    "約2時間30分",
    "モーラミャイン（乗り場は便による）",
    [
        "2026-12-31発のMMBusTicket掲載は8便。料金はどれも8,000チャット。出発は06:00から15:30まで。所要約2時間30分。",
        "出典は予約サイト1つなので、不明として追加しました。",
        "以前から載っている古い情報は消していません。",
        FOREIGN,
    ],
    [mmbus("Mawlamyine", "Hpa-An", "2026-12-31")],
    "不明",
    FOREIGN,
)))

routes.append(route("mandalay", "taunggyi", option(
    "高速バス（MMBusTicketとJJ Expressの掲載）",
    "マンダレー", "タウンジー",
    "MMBusTicket 40,000〜100,000チャット、JJ Express 39,800〜56,800チャット",
    "約6〜14時間",
    "マンダレー（乗り場は便による）",
    [
        "2026-12-31発のMMBusTicket掲載は14便。料金は40,000〜100,000チャット。",
        "同じ日のJJ Express公式予約は09:00 39,800チャット、17:00 56,800チャット。",
        "この区間の路線は、これまでデータにありませんでした。新しく追加しました。",
        FOREIGN,
    ],
    [mmbus("Mandalay", "Taunggyi", "2026-12-31"), jj("Mandalay", "Taunggyi", "31-12-2026", "2026-12-31")],
    "運行確認",
    FOREIGN,
)))

routes.append(route("mandalay", "mawlamyine", option(
    "高速バス（Mandalar MinnとShwe Mandalarの掲載）",
    "マンダレー", "モーラミャイン",
    "Shwe Mandalar 50,000〜55,000チャット、Mandalar Minn 95,000チャット",
    "Shwe Mandalarの表示は約17時間30分、Mandalar Minnは約17時間",
    "マンダレー（乗り場は便による）",
    [
        "2026-12-31発のShwe Mandalar公式予約に、18:30発 50,000〜55,000チャットがあります。乗り場はChan Mya Shwe Pyi Highway Station。",
        "同じ日のMandalar Minn公式予約に、18:00発 VIP 95,000チャット、約17時間があります。",
        "料金は会社で大きく違います。どちらも目安です。",
        "この区間の路線は、これまでデータにありませんでした。新しく追加しました。",
        "Shwe Mandalarの表示に「Please bring your NRC」があります。Mandalar MinnはNRCと、外国人はImmigration Form Cが必要、と表示しています。",
    ],
    [sme("Mandalay", "Mawlamyine", "2026-12-31"), mms("Mandalay", "Mawlamyine", "195", "220", "2026-12-31")],
    "運行確認",
    "国民登録証（NRC）の表示があります。便ごとに確認してください。",
)))

jj_phone = [
    {"operator": "JJ Express", "label": "ホットライン", "phone": "+95 9772823000", "tel": "+959772823000", "source": {"name": "JJ Express 公式ページ", "url": "https://www.jjexpress.net/contact_us", "checked": CHECKED}, "checked": CHECKED},
    {"operator": "JJ Express", "label": "ヤンゴン アウンミンガラー窓口", "phone": "09-977181230", "tel": "+959977181230", "source": {"name": "JJ Express 公式ページ", "url": "https://www.jjexpress.net/contact_us", "checked": CHECKED}, "checked": CHECKED},
]
mms_phone = [
    {"operator": "Mandalar Minn Express", "label": "公式予約サイトの連絡先", "phone": "09772 889 998", "tel": "+959772889998", "source": {"name": "Mandalar Minn Express 公式予約サイト", "url": "https://operator-shopfront-prod.herokuapp.com/operator/mandalarminn", "checked": CHECKED, "date": CHECKED}, "checked": CHECKED},
]
elite_phone = [
    {"operator": "Elite Express", "label": "コールセンター", "phone": "09 977 838 311", "tel": "+959977838311", "source": {"name": "Elite Express 公式 Today Trips", "url": "https://www.eliteexpressmyanmar.com/en/today-trips/todaybus", "checked": CHECKED}, "checked": CHECKED},
]
sme_phone = [
    {"operator": "Shwe Mandalar Express", "label": "公式サイトの連絡先", "phone": "09765461126", "tel": "+959765461126", "source": {"name": "Shwe Mandalar Express 公式サイト", "url": "https://shwemandalarexpress.com.mm/contact", "checked": CHECKED, "date": CHECKED}, "checked": CHECKED},
    {"operator": "Shwe Mandalar Express", "label": "公式サイトの連絡先", "phone": "09760410430", "tel": "+959760410430", "source": {"name": "Shwe Mandalar Express 公式サイト", "url": "https://shwemandalarexpress.com.mm/contact", "checked": CHECKED, "date": CHECKED}, "checked": CHECKED},
]

phones = []
for pair, ps in [
    (("yangon", "mawlamyine"), mms_phone),
    (("mawlamyine", "yangon"), mms_phone),
    (("mandalay", "bagan"), jj_phone),
    (("mandalay", "taunggyi"), jj_phone),
    (("mandalay", "mawlamyine"), mms_phone + sme_phone),
    (("yangon", "chauk"), elite_phone),
    (("yangon", "magway"), elite_phone),
    (("yangon", "minbu"), elite_phone),
    (("yangon", "salin"), elite_phone),
    (("yangon", "taungdwingyi"), elite_phone),
    (("yangon", "nyaung_shwe"), elite_phone),
]:
    phones.append({"from": pair[0], "to": pair[1], "phones": ps})

data = {
    "meta": {
        "title": "ミャンマー路線 追加調査データ 第14弾（他社サイトで確認）",
        "checked": CHECKED,
        "note": "料金・時間はすべて目安。既存の運休・危険の表示は解除しない。古い行き方は消さない。",
        "preserve_direction": True,
    },
    "places": [],
    "stops": [],
    "routes": routes,
    "corrections_to_existing": [],
    "verification_log": [],
    "common_problems": [],
    "option_updates": [],
    "route_phone_updates": phones,
}
out = Path("/workspace/myanmar-route-research14/routes_new.json")
out.write_text(json.dumps(data, ensure_ascii=False, indent=1))
print("routes", len(routes), "phones", len(phones))
