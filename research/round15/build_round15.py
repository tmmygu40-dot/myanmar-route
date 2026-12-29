#!/usr/bin/env python3
import json
from pathlib import Path

C = "2026-12-29"
MR_SCHED = "https://www.railways.gov.mm/train-schedule?lang=en"
MR_FARE = "https://www.railways.gov.mm/fares?lang=en"
GNLM = "https://www.gnlm.com.mm/yangon-bagan-railway-service-resumes-after-being-paused-for-more-than-a-year/"
TECH = "https://en.myanmartechpress.com/myanmar-rail-eticket-ortp-thadingyut/"
IWT = "https://www.iwt.gov.mm/en/delta_division"
NRC = "オンラインで買った切符で乗るときは、携帯の電子切符と国民登録証（NRC）の原本が必要、という2026年10月23日の案内があります。外国人の扱いは駅で確認してください。"

def src(name, url, date):
    return {"name": name, "url": url, "checked": C, "date": date}

def opt(title, frm, to, mode, fare, time, departure, notes, sources, status, caution=None):
    return {
        "title": title,
        "steps": [{"from": frm, "to": to, "mode": mode, "fare": fare, "time": time, "depart": None}],
        "fare": fare, "time": time, "departure": departure,
        "notes": notes, "caution": caution, "sources": sources,
        "status": "目安", "checked": C, "verification_status": status,
        "ticket": {"where_to_buy": "駅、または公式のオンライン切符（ORTP）", "how": None, "advance_needed": None,
                   "notes": ["切符の買い方の細部は未確認です。"], "source": []},
        "boarding_stops": [],
        "verification_evidence": sources,
    }

def route(frm, to, option):
    return {"from": frm, "to": to, "both": False, "flag": "new", "options": [option], "tips": []}

sched = src("Myanma Railways 公式 列車時刻表（2026-12-29更新）", MR_SCHED, "2026-12-29")
fare = src("Myanma Railways 公式 旅客運賃表", MR_FARE, "2026-12-29")
gnlm = src("Global New Light of Myanmar「Yangon-Bagan railway service resumes after being paused for more than a year」（2026年10月23日）", GNLM, "2026-10-23")
tech = src("Myanmar Tech Press「Myanmar Railways Drops Paper Ticket Exchange for Thadingyut」（2026年10月23日、Eleven Mediaの報道を紹介）", TECH, "2026-10-23")
iwt = src("Inland Water Transport 公式 デルタ部門の運航表（2026-12-28掲載）", IWT, "2026-12-28")

routes = []

routes.append(route("yangon", "mandalay", opt(
    "列車（公式時刻表のエアコン急行など）", "ヤンゴン", "マンダレー", "列車",
    "エアコン急行（3・5・9列車）アッパー 48,000チャット／ファースト 34,000チャット。11列車はオーディナリー 16,000／アッパー 27,000／エアコンアッパー 45,000チャット",
    "エアコン急行は約10時間。11列車は約14時間30分",
    "ヤンゴン中央駅",
    [
        "公式時刻表（2026-12-29更新）：3列車 06:00発 16:00着、5列車 07:00発 17:00着、9列車 08:30発 18:30着。11列車 05:30発 20:00着。",
        "公式運賃表の全区間料金です。途中駅までの料金は駅で確認してください。",
        "GNLM（2026年10月23日）も、ヤンゴン〜マンダレー線の旅客列車があると書いています。",
        "以前から載っている列車の古い料金は消していません。",
        NRC,
        "料金・時刻は目安です。",
    ],
    [sched, fare, gnlm], "運行確認", NRC,
)))

routes.append(route("yangon", "naypyidaw", opt(
    "列車（公式時刻表・ヤンゴン〜ネピドー）", "ヤンゴン", "ネピドー", "列車",
    "アッパー 28,000チャット／ファースト 19,000チャット",
    "約5時間",
    "ヤンゴン中央駅",
    [
        "公式時刻表（2026-12-29更新）：7列車 12:30発 17:30着、31列車 10:00発 15:00着。どちらも約5時間。",
        "2026年10月23日の報道では、タディンジュ期間にヤンゴン〜ネピドーの臨時列車があったとされています。",
        "以前の「約9時間」という列車の記載とは、所要時間が違います。古い記載は消していません。",
        NRC,
        "料金・時刻は目安です。",
    ],
    [sched, fare, tech], "運行確認", NRC,
)))

routes.append(route("mawlamyine", "yangon", opt(
    "列車（公式時刻表・モーラミャイン→ヤンゴン）", "モーラミャイン", "ヤンゴン", "列車",
    "83・84列車（DEMU）アッパー 22,000チャット／ファースト 16,000チャット。82列車はアッパー 12,000〜13,000チャット／オーディナリー 7,000〜8,000チャット",
    "DEMUは約6時間。82列車は約8時間30分",
    "モーラミャイン駅",
    [
        "公式時刻表（2026-12-29更新）：84列車 モーラミャイン 12:00発 ヤンゴン 18:00着、約6時間。82列車 07:30発 16:00着、約8時間30分。",
        "GNLM（2026年10月23日）も、ヤンゴン〜モーラミャイン線の旅客列車があると書いています。",
        "以前から載っている北行き列車の古い時刻は消していません。",
        NRC,
        "料金・時刻は目安です。",
    ],
    [sched, fare, gnlm], "運行確認", NRC,
)))

routes.append(route("yangon", "pyay", opt(
    "普通の急行（公式時刻表・71列車）", "ヤンゴン", "ピィ", "列車",
    "アッパー 12,000チャット／オーディナリー 7,000チャット",
    "約8時間30分",
    "ヤンゴン中央駅",
    [
        "公式時刻表（2026-12-29更新）：71列車 ヤンゴン 11:00発 ピィ 19:30着、約8時間30分。帰り72列車はピィ 09:00発 ヤンゴン 17:10着。",
        "同じ公式時刻表に、DEMUの73列車 05:30発もあります。DEMUはすでに運行確認として載っています。",
        "71・72列車を別に確かめた2つ目の日付つき出典は、今回は見つかっていません。不明として追加します。",
        "以前の古い普通列車の料金は消していません。",
        "料金・時刻は目安です。",
    ],
    [sched, fare], "不明",
)))

routes.append(route("yangon", "bago", opt(
    "列車（公式時刻表の途中駅・バゴー）", "ヤンゴン", "バゴー", "列車",
    "エアコン急行 アッパー 6,000チャット／ファースト 4,000チャット（ヤンゴン〜バゴー）",
    "約1時間",
    "ヤンゴン中央駅",
    [
        "公式時刻表（2026-12-29更新）のヤンゴン〜マンダレー線で、3列車はヤンゴン 06:00発、バゴー 07:04着です。",
        "公式運賃表のヤンゴン〜バゴーは、アッパー 6,000チャット、ファースト 4,000チャットです。",
        "出典は公式サイトだけなので、不明として追加します。",
        "以前から載っている列車の古い料金は消していません。",
        "料金・時刻は目安です。",
    ],
    [sched, fare], "不明",
)))

routes.append(route("yangon", "taungoo", opt(
    "列車（公式時刻表の途中駅・タウンングー）", "ヤンゴン", "タウンングー", "列車",
    "エアコン急行 アッパー 20,000チャット／ファースト 14,000チャット（ヤンゴン〜タウンングー）",
    "約3時間20分",
    "ヤンゴン中央駅",
    [
        "公式時刻表（2026-12-29更新）のヤンゴン〜マンダレー線で、3列車はヤンゴン 06:00発、タウンングー 09:24着です。",
        "公式運賃表のヤンゴン〜タウンングーは、アッパー 20,000チャット、ファースト 14,000チャットです。",
        "出典は公式サイトだけなので、不明として追加します。",
        "以前から載っている列車の古い情報は消していません。",
        "料金・時刻は目安です。",
    ],
    [sched, fare], "不明",
)))

routes.append(route("yangon", "tharrawaddy", opt(
    "列車（公式運賃表・タヤワディ）", "ヤンゴン", "タヤワディ", "列車",
    "DEMU 73列車 アッパー 9,000チャット／ファースト 7,000チャット（ヤンゴン〜タヤワディ）",
    "途中駅までの所要時間は運賃表になし",
    "ヤンゴン中央駅",
    [
        "公式運賃表のDEMU 73列車で、ヤンゴン〜タヤワディ（သာယာဝတီ）はアッパー 9,000チャット、ファースト 7,000チャットです。",
        "公式時刻表（2026-12-29更新）に、ヤンゴン〜ピィ線の列車が載っています。",
        "出典は公式サイトだけなので、不明として追加します。",
        "以前の「料金は記事に記載なし」という記載は消していません。",
        "料金は目安です。",
    ],
    [fare, sched], "不明",
)))

routes.append(route("yangon", "paungde", opt(
    "列車（公式運賃表・パウンデー）", "ヤンゴン", "パウンデー", "列車",
    "DEMU 73列車 アッパー 17,000チャット／ファースト 12,000チャット（ヤンゴン〜パウンデー）",
    "途中駅までの所要時間は運賃表になし",
    "ヤンゴン中央駅",
    [
        "公式運賃表のDEMU 73列車で、ヤンゴン〜パウンデーはアッパー 17,000チャット、ファースト 12,000チャットです。",
        "公式時刻表（2026-12-29更新）に、ヤンゴン〜ピィ線の列車が載っています。",
        "出典は公式サイトだけなので、不明として追加します。",
        "以前の「料金は記事に記載なし」という記載は消していません。",
        "料金は目安です。",
    ],
    [fare, sched], "不明",
)))

routes.append(route("yangon", "khanaungto", opt(
    "フェリー（IWT公式・ランティット〜カナウントー）", "ヤンゴン", "カナウントー", "フェリー",
    "料金は公式の運航表に記載なし",
    "所要時間は公式の運航表に記載なし",
    "ランティット",
    [
        "IWT公式のデルタ部門運航表（2026-12-28掲載）に、ヤンゴン〜カナウントーは毎日1往復、週末を除く、とあります。乗り場はランティットです。",
        "出典は公式サイト1つなので、不明のままです。",
        "以前から載っているフェリーの記載は消していません。",
    ],
    [iwt], "不明",
)))

data = {
    "meta": {
        "title": "ミャンマー路線 追加調査データ 第15弾（列車と船）",
        "checked": C,
        "note": "料金・時間はすべて目安。既存の運休・危険の表示は解除しない。古い行き方は消さない。",
        "preserve_direction": True,
    },
    "places": [], "stops": [], "routes": routes,
    "corrections_to_existing": [], "verification_log": [], "common_problems": [],
    "option_updates": [], "route_phone_updates": [],
}
Path("/workspace/myanmar-route-research15/routes_new.json").write_text(json.dumps(data, ensure_ascii=False, indent=1))
print("routes", len(routes))
