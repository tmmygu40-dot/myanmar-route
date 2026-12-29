#!/usr/bin/env python3
"""第21弾：新しい行き方が付いた路線から「2025年以降の情報が見つからない」を外し、道の注意とターミナルの注記を足す。運休・危険は外さない。"""
import json
from pathlib import Path

PATH = Path("/workspace/myanmar-route/data/routes.json")
CHECKED = "2026-12-29"
TIP = "2025年以降の情報が見つからない"

def src(name, url, date):
    return {"name": name, "url": url, "checked": CHECKED, "date": date}

def tip(text, source, date):
    return {"text_ja": text, "source": source, "date": date, "checked": CHECKED}

UPDATED = {
    ("bagan", "mount_popa"),
    ("mandalay", "mingun"),
    ("mandalay", "inwa"),
    ("yangon", "twante"),
    ("yangon", "thanlyin"),
    ("bago", "kyaiktiyo"),
    ("heho", "nyaung_shwe"),
    ("dawei", "myeik"),
    ("myeik", "kawthaung"),
    ("kalaw", "shwenyaung"),
}

CAUTIONS = [
    (("mandalay", "myitkyina"), tip(
        "ハットリくん確認：マンダレー〜ミッチーナー道路は、2026年12月に戦闘と封鎖があり、迂回できない、足止めがある、と報じられています（2026年12月9日）。運賃は通常270,000チャットから、中型バン370,000チャット、小型車650,000〜700,000チャットに上がった、という報道もあります。運休・危険の表示は外していません。",
        src("CRPH Support Group「Myanmar junta closes Mandalay-Myitkyina highway」（2026年12月9日）", "https://www.crphsupportgroup.no/post/myanmar-junta-closes-mandalay-myitkyina-highway-stranding-residents-and-travelers", "2026-12-09"),
        "2026-12-09")),
    (("mandalay", "shwebo"), tip(
        "ハットリくん確認：ザガイン〜シュエボー、シュエボー〜モンユワ方面が2026年12月10日・15日から封鎖された、という報道があります（2026年12月16日、元はDVB）。迂回の運賃は35,000〜50,000チャットから65,000〜100,000チャットになった、という報道もあります（2026年12月17日）。",
        src("Myanmar Economic Insights 日次まとめ（2026年12月16日、元報道 DVB）", "https://www.myanmareconomicinsights.com/p/2026-12-16-daily", "2026-12-16"),
        "2026-12-16")),
    (("yangon", "shwebo"), tip(
        "ハットリくん確認：シュエボー方面の道路封鎖と、迂回運賃の上昇が2026年12月に報じられています。",
        src("Myanmar Economic Insights 日次まとめ（2026年12月17日）", "https://www.myanmareconomicinsights.com/p/2026-12-17-daily", "2026-12-17"),
        "2026-12-17")),
    (("ye_u", "shwebo"), tip(
        "ハットリくん確認：シュエボー方面の道路封鎖が2026年12月に報じられています。",
        src("Myanmar Economic Insights 日次まとめ（2026年12月16日、元報道 DVB）", "https://www.myanmareconomicinsights.com/p/2026-12-16-daily", "2026-12-16"),
        "2026-12-16")),
    (("mandalay", "lashio"), tip(
        "ハットリくん確認：モメイク〜トゥインニーはバイクだけ、検問が多く金銭を求められる、という報道があります（2026年12月23日、元はMandalay Free Press 12月22日）。ラショー〜ムセでは、MNDAAの検問が貨物に税をかける、という報道があります（2026年12月28日）。",
        src("Myanmar Economic Insights 日次まとめ（2026年12月23日）", "https://www.myanmareconomicinsights.com/p/2026-12-23-daily", "2026-12-23"),
        "2026-12-23")),
    (("mongla", "muse"), tip(
        "ハットリくん確認：ラショー〜ムセで、MNDAAの検問が貨物に税をかける、という報道があります（2026年12月28日、元はShwe Phee Myay）。",
        src("Myanmar Economic Insights 日次まとめ（2026年12月28日）", "https://www.myanmareconomicinsights.com/p/2026-12-28-daily", "2026-12-28"),
        "2026-12-28")),
    (("yangon", "mudon"), tip(
        "ハットリくん確認：ムドン〜タンビュザヤッ（国道8号）に検問が2か所増え、夜間にカンカライで抜き打ち検問がある、という報道があります（BNI 2026年12月18日）。",
        src("BNI「Myanmar junta expands checkpoints along key road, Mon State」（2026年12月18日）", "https://www.bnionline.net/en/news/myanmar-junta-expands-checkpoints-along-key-road-mon-state", "2026-12-18"),
        "2026-12-18")),
    (("yangon", "thanbyuzayat"), tip(
        "ハットリくん確認：ムドン〜タンビュザヤッに検問が増え、夜間の抜き打ち検問がある、という報道があります（BNI 2026年12月18日）。パヤトンズー〜ムドンには検問・料金ゲートが9か所ある、という報道もあります（BNI 2026年12月17日）。",
        src("BNI「Myanmar junta expands checkpoints along key road, Mon State」（2026年12月18日）", "https://www.bnionline.net/en/news/myanmar-junta-expands-checkpoints-along-key-road-mon-state", "2026-12-18"),
        "2026-12-18")),
    (("hpa_an", "myawaddy"), tip(
        "ハットリくん確認：ミャワディ〜パアンで、軍の検問が貨物を押収し、路線が4〜5か月止まっている、という証言があります（2026年12月25日、元はDVB）。運休・危険の表示は外していません。",
        src("Myanmar Economic Insights 日次まとめ（2026年12月25日、元報道 DVB）", "https://www.myanmareconomicinsights.com/p/2026-12-25-daily", "2026-12-25"),
        "2026-12-25")),
    (("yangon", "dawei"), tip(
        "ハットリくん確認：ナブレー〜ダウェイで、旅客車両に月300,000チャットを求める、という報道があります（2026年12月15日、元はDawei Watch）。",
        src("Myanmar Economic Insights 日次まとめ（2026年12月15日、元報道 Dawei Watch）", "https://www.myanmareconomicinsights.com/p/2026-12-15-daily", "2026-12-15"),
        "2026-12-15")),
    (("kalay", "tedim"), tip(
        "ハットリくん確認：カレー〜ティディム道路は地雷に注意、というFacebook投稿があります（2026年12月17日）。Facebookの投稿なので不明です。運休・危険の表示は外していません。",
        src("ハットリくん確認：Facebook投稿（2026年12月17日）カレー〜ティディムの地雷注意", "https://www.facebook.com/permalink.php?story_fbid=pfbid0N3skCeSvFryhGFzU6hVtKhJxSGuLooWAww9HxxnaNjsrYEf8SF42YL9LT2fDzVjEl&id=61556633261986", "2026-12-17"),
        "2026-12-17")),
    (("yangon", "pathein"), tip(
        "ハットリくん確認：DVB（2026年4月2日）は、ヤンゴン〜パテインのバス運賃が普段12,000チャットから、2026年3月の第2週以降は25,000チャットになった、切符は3〜5日前に買う必要がある、と書いています。ラインタヤーの長距離バスターミナルにも触れています。料金は目安です。",
        src("DVB ヤンゴン〜パテインの運賃値上げ（2026年4月2日）", "https://burmese.dvb.no/post/968538", "2026-04-02"),
        "2026-04-02")),
    (("yangon", "monywa"), tip(
        "ターミナル案内：ヤンゴンの北方面の長距離バスは、アウンミンガラーから出ることが多いです。市内中心部からタクシーで60〜90分、約15,000〜20,000チャット（目安）。出典：Arrivals Desk（2026年10月30日更新）。",
        src("Arrivals Desk「Aung Mingalar Bus Station」（2026年10月30日更新）", "https://arrivalsdesk.com/en/myanmar/bus-stations-ports/aung-mingalar-bus-station/", "2026-10-30"),
        "2026-10-30")),
    (("mandalay", "monywa"), tip(
        "ハットリくん確認：村からモンユワへのオーダー車ピックアップの番号として、09 782613531（MIN HTUN）がFacebook投稿（2026年11月9日）にあります。販売所の番号（FB投稿・目安）です。公式の番号ではありません。Facebookの投稿なので不明です。",
        src("ハットリくん確認：Facebook投稿（2026年11月9日）村からモンユワのオーダー車", "https://www.facebook.com/zaw.oo.685855/posts/pfbid0etr7aPpqRy3YgZ5VCbCWihKMR7kHnuhUsDcZwzXxRbZbHteCzjhrn8Pk1V35aGPQl", "2026-11-09"),
        "2026-11-09")),
    (("yangon", "taunggyi"), tip(
        "ターミナル案内：Famous Travellerのヤンゴン→タウンジーは、アウンミンガラー発、タウンジーのエーダヤー着です。2026年10月23日発のページでは19:00発、13時間、60,000チャットでした。",
        src("Famous Traveller公式予約 ヤンゴン→タウンジー", "https://famoustravellerinternational.com/bus/route-details/615/184383/Yangon/Taunggyi?departureDate=2026-10-23&passenger=local&seat=1&tabKey=sector_68R5Rz3nC0TM", "2026-10-23"),
        "2026-10-23")),
    (("mandalay", "yangon"), tip(
        "ターミナル案内：Shwe Mandalarのマンダレー→ヤンゴンは、チャンミャシュエピィ・ハイウェイ・ステーション（チェーセーカン）から出る掲載があります。2026年12月30日発の16:00スタンダードは45,000〜50,000チャットです。",
        src("Shwe Mandalar公式予約 マンダレー→ヤンゴン", "https://shwemandalarexpress.com.mm/buses/Mandalay/Yangon?departureDate=2026-12-30&passenger=local&seat=1", "2026-12-30"),
        "2026-12-30")),
]

def find_route(routes, a, b):
    hit = [r for r in routes if (r["from"], r["to"]) == (a, b)]
    if hit:
        return hit
    return [r for r in routes if (r["from"], r["to"]) == (b, a)]

def main():
    d = json.loads(PATH.read_text())
    removed = 0
    for r in d["routes"]:
        if (r["from"], r["to"]) not in UPDATED and (r["to"], r["from"]) not in UPDATED:
            continue
        fresh = [o for o in r["options"] if o.get("verification_status") != "古い情報"]
        if not fresh:
            continue
        before = len(r.get("tips") or [])
        r["tips"] = [t for t in (r.get("tips") or []) if not (isinstance(t, dict) and t.get("text_ja") == TIP)]
        removed += before - len(r["tips"])
    added = 0
    missing = []
    for (a, b), item in CAUTIONS:
        hits = find_route(d["routes"], a, b)
        if not hits:
            missing.append(a + "->" + b)
            continue
        for r in hits:
            tips = r.setdefault("tips", [])
            if not any(isinstance(t, dict) and t.get("text_ja") == item["text_ja"] for t in tips):
                tips.append(item)
                added += 1
    # 危険の表示が残っているか
    danger = sum(1 for r in d["routes"] for o in r["options"] if o.get("verification_status") == "運休/危険")
    bagan = []
    for r in d["routes"]:
        if (r["from"], r["to"]) == ("yangon", "bagan"):
            bagan = [(o.get("title"), o.get("verification_status")) for o in r["options"]]
    PATH.write_text(json.dumps(d, ensure_ascii=False, indent=1))
    print("removed missing tips", removed, "added notes", added, "missing routes", missing, "danger options", danger)
    print("bagan", bagan)

if __name__ == "__main__":
    main()
