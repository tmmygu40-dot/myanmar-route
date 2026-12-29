#!/usr/bin/env python3
import json
from pathlib import Path

def fb_source(date, url):
    return {"name": f"Facebookグループの投稿（{date}）（ハットリくん確認）", "url": url, "checked": "2026-12-29", "date": date}

def agent(operator, phone, tel, date, url):
    return {
        "operator": operator, "type": "agent", "label": "切符販売所",
        "phone": phone, "tel": tel, "source": fb_source(date, url),
        "post_date": date, "checked": "2026-12-29",
        "note": "Facebook投稿に書かれた切符販売所の番号です。バス会社の公式ページで確認した番号ではありません。ハットリくん確認・FB投稿。",
    }

def opt(title, frm, to, mode, notes, source, phones, caution=None):
    return {
        "title": title,
        "steps": [{"from": frm, "to": to, "mode": mode, "fare": "料金・時刻は電話で確認", "time": "料金・時刻は電話で確認", "depart": None}],
        "fare": "料金・時刻は電話で確認",
        "time": "料金・時刻は電話で確認",
        "departure": None,
        "notes": notes,
        "caution": caution,
        "sources": [source],
        "status": "目安",
        "checked": "2026-12-29",
        "verification_status": "不明",
        "ticket": {"where_to_buy": None, "how": None, "advance_needed": None, "notes": ["切符の買い方は未確認です。"], "source": []},
        "boarding_stops": [],
        "verification_evidence": [source],
        "agent_phones": phones,
    }

moh_url = "https://www.facebook.com/groups/1493219367918864/permalink/2327194081188051/"
mong_url = "https://www.facebook.com/groups/736814311237942/permalink/1751696179749745/"
moh_src = fb_source("2026-12-26", moh_url)
mong_src = fb_source("2026-12-28", mong_url)
routes = [{
    "from": "mandalay", "to": "mohnyin", "both": False, "flag": "new",
    "options": [opt(
        "小型車・ハイエース（Facebook投稿）", "マンダレー", "モーニン", "小型車・ハイエース",
        [
            "マンダレーのティリマンダラ乗り場から、モーニンへ小型車・ハイエースが毎日出ている、というFacebook投稿です。投稿日は2026-12-26。ハットリくん確認・FB投稿。",
            "投稿に料金と時刻は書かれていません。料金・時刻は電話で確認。",
            "出典は1つなので、不明です。目安です。",
        ],
        moh_src,
        [agent("モーニン行きの切符販売所", "09-976 247 771", "+959976247771", "2026-12-26", moh_url)],
    )],
    "tips": [],
}]
for to, ja in [("mandalay", "マンダレー"), ("lashio", "ラシオ"), ("muse", "ムセ")]:
    caution = None
    if to in ("muse", "lashio"):
        caution = "シャン州北部は情勢が変わることがあります。出発前に現地の状況を確認してください。"
    routes.append({
        "from": "mongla", "to": to, "both": False, "flag": "new",
        "options": [opt(
            "ハイエース（Facebook投稿・モンラー発）", "モンラー", ja, "ハイエース",
            [
                f"モンラーから{ja}へ、ハイエースが毎日出ている、というFacebook投稿です。投稿はモンラー発で、ムセ、マンダレー、ラシオなど14の行き先があると書かれています。投稿日は2026-12-28。ハットリくん確認・FB投稿。",
                "投稿に料金と時刻は書かれていません。料金・時刻は電話で確認。",
                "出典は1つなので、不明です。目安です。",
                "この向き（モンラー発）の情報です。反対向きの運行は、この投稿だけでは分かりません。",
            ],
            mong_src,
            [agent("モンラー発の切符販売所", "09-256724072", "+959256724072", "2026-12-28", mong_url)],
            caution,
        )],
        "tips": [],
    })

data = {
    "meta": {"title": "ミャンマー路線 追加調査データ 第14弾追加（ハットリくんのFB投稿）", "checked": "2026-12-29", "note": "料金・時間はすべて目安。1出典なので不明。既存の運休・危険の表示は解除しない。", "preserve_direction": True},
    "places": [], "stops": [], "routes": routes,
    "corrections_to_existing": [], "verification_log": [], "common_problems": [],
    "option_updates": [], "route_phone_updates": [],
}
Path("/workspace/myanmar-route-research14/routes_hattori.json").write_text(json.dumps(data, ensure_ascii=False, indent=1))
print("routes", len(routes))
