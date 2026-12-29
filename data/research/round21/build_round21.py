#!/usr/bin/env python3
import json
from pathlib import Path

CHECKED = "2026-12-29"

def src(name, url, date):
    return {"name": name, "url": url, "checked": CHECKED, "date": date}

def opt(title, frm, to, mode, fare, time, depart, notes, sources, status):
    return {
        "title": title,
        "steps": [{"from": frm, "to": to, "mode": mode, "fare": fare, "time": time, "depart": depart}],
        "fare": fare,
        "time": time,
        "departure": depart,
        "notes": notes,
        "sources": sources,
        "status": "目安",
        "checked": CHECKED,
        "verification_status": status,
        "flag": "new",
    }

TYB_POPA = src("Take Your Backpack「Mount Popa National Park Guide」（2026年12月15日更新）", "https://www.takeyourbackpack.com/backpacking-in-myanmar/visit-mount-popa/", "2026-12-15")
BOOTS = src("BootsnAll「Bagan Travel Guide」（2026年10月4日）", "https://www.bootsnall.com/myanmar/bagan", "2026-10-04")
DVB_POPA = src("DVB「Rising crime threatens tourism in Bagan’s UNESCO World Heritage Site」（2026年5月21日）", "https://english.dvb.no/rising-crime-threatens-tourism-in-bagans-unesco-world-heritage-site/", "2026-05-21")
TASTES = src("Tastes from the Road「The Real Guide to Mandalay, Myanmar」（2026年12月27日更新）", "https://www.tastesfromtheroad.com/post/real-guide-mandalay-myanmar", "2026-12-27")
DANANA = src("Danana GO!「Mingun Travel Guide 2026」（2026年4月26日）", "https://dananago.com/myanmar/mandalay/mingun/", "2026-04-26")
TWANTE = src("YouTube「Yangon to Twante Day Trip」（A Traveling Journal、2026年9月6日公開）", "https://www.youtube.com/watch?v=22KaRlQKA54", "2026-09-06")
THANLYIN = src("TravelDojo「Thanlyin Travel Guide 2026」（2026年10月18日更新）", "https://www.traveldojo.com/thanlyin/", "2026-10-18")
KYAIK = src("Take Your Backpack「Kyaiktiyo Pagoda (Golden Rock) Guide」（2026年12月23日更新）", "https://www.takeyourbackpack.com/backpacking-in-myanmar/visit-kyaiktiyo-pagoda-golden-rock/", "2026-12-23")
HEHO = src("Way4i「Taunggyi Transport Hub」（2026年7月17日）", "https://way4i.com/taunggyi-transport-hub/", "2026-07-17")
COAST = src("Eleven Media「Rising demand for water travel drives expansion of coastal fast vessel services」（2026年4月24日）", "https://elevenmyanmar.com/news/rising-demand-for-water-travel-drives-expansion-of-coastal-fast-vessel-services", "2026-04-24")
KALAW = src("Eleven Media「Sightseeing train routes on PyinOoLwin–Goteik, Kalaw–Shwenyaung and Taunggyi–Pawmu sectors attract many passengers in February」（2026年2月19日）", "https://elevenmyanmar.com/news/sightseeing-train-routes-on-pyinoolwin-goteik-kalaw-shwenyaung-and-taunggyi-pawmu-sectors", "2026-02-19")
MDN = src("Myanmar Digital News「Boat services expanded for Mawtinsun Pagoda festival pilgrims」（2026年2月28日）", "https://mdn.gov.mm/en/boat-services-expanded-mawtinsun-pagoda-festival-pilgrims", "2026-02-28")
GNLM_MAW = src("Global New Light of Myanmar「Tourist surge expected at Mawtinsun Pagoda Festival」（2026年2月22日）", "https://www.gnlm.com.mm/tourist-surge-expected-at-mawtinsun-pagoda-festival-fast-ferries-to-run-daily-on-taboung-full-moon/", "2026-02-22")

routes = [
  {"from": "bagan", "to": "mount_popa", "both": True, "flag": "new", "options": [
    opt("乗り合いピックアップ・タクシー（2026年の案内）", "バガン（ニャウンウー）", "ポッパ山", "乗り合いピックアップ・タクシー", "この案内にはチャットの料金なし", "約1時間30分", "バガン",
        ["Take Your Backpack（2026年12月15日更新）は、バガンからポッパ山へ乗り合いピックアップやタクシーで約1時間30分、と書いています。",
         "BootsnAll（2026年10月4日）も、ポッパ山は約50km南東、道路で約90分の日帰り、と書いています。",
         "2つの独立した案内が、90日以内に同じくらいの所要時間を書いているので、運行確認にしました。料金は新しいチャットの数字が見つからないので書いていません。",
         "DVB（2026年5月21日）は、バガン〜ポッパ道路で誘拐や強盗があったと報じています。出かける前に現地で安全を確認してください。",
         "料金・時間は目安です。"],
        [TYB_POPA, BOOTS, DVB_POPA], "運行確認")
  ]},
  {"from": "mandalay", "to": "mingun", "both": False, "flag": "new", "options": [
    opt("船（マンダレーからミングォン）", "マンダレー", "ミングォン", "船", "Danana GO!（2026年4月26日）では約5,000チャット。12月の案内には料金なし", "約1時間", "マンダレーの船着き場",
        ["Tastes from the Road（2026年12月27日更新）は、ミングォンへは船で約1時間、と書いています。",
         "Danana GO!（2026年4月26日）は、西の船着き場（26丁目付近）から朝9:00ごろ出発、45〜60分、船賃は1人約5,000チャット、と書いています。4月の情報は90日より前です。",
         "12月の案内は1つなので、不明として追加します。料金・時間は目安です。"],
        [TASTES, DANANA], "不明")
  ]},
  {"from": "mandalay", "to": "inwa", "both": False, "flag": "new", "options": [
    opt("車＋小さなフェリー（インワ）", "マンダレー", "インワ", "車＋フェリー", "料金の記載なし", "車で向かったあと小さなフェリー", "マンダレー",
        ["Tastes from the Road（2026年12月27日更新）は、インワへは車と小さなフェリーで行く、と書いています。インワの中は馬車、ともあります。",
         "料金は書かれていません。出典は1つなので不明です。"],
        [TASTES], "不明")
  ]},
  {"from": "yangon", "to": "twante", "both": False, "flag": "new", "options": [
    opt("フェリー（パンソーダン→ダラ）＋YBSバス（ダラ→トゥワンテ）", "ヤンゴン（パンソーダン船着き場）", "トゥワンテ", "フェリー＋YBSバス", "船は1人400チャット。動画の説明では交通費の合計5,000チャット", "船は近い。バスの時間は動画になし", "パンソーダン船着き場",
        ["2026年9月6日公開の旅行動画です。パンソーダン船着き場からダラへ船で渡り、ダラからトゥワンテ行きのYBSバスに乗り、終点のシュエサンドー・パゴダまで行く、と話しています。",
         "船は1人400チャット。船は約20分おき。ダラからヤンゴンへ戻る最終便は夜7時、と聞いた、と話しています。",
         "動画の説明では、ヤンゴンからトゥワンテまでの交通費は5,000チャットです。",
         "ラインタヤー側からトゥワンテ橋を渡る行き方もある、とも話しています。",
         "出典は1つなので不明です。料金・時間は目安です。"],
        [TWANTE], "不明")
  ]},
  {"from": "yangon", "to": "thanlyin", "both": False, "flag": "new", "options": [
    opt("フェリーまたは橋（ヤンゴン→タンリン）", "ヤンゴン（パンソーダン）", "タンリン", "フェリー・バス・タクシー", "料金の記載なし", "時間の記載なし", "パンソーダン",
        ["TravelDojo（2026年10月18日更新）は、パンソーダンからヤンゴン〜タンリンの定期フェリーがある、道路ではタンリン橋を使う、と書いています。",
         "市内からはタクシー、バス、フェリーでタンリンへ行く、ともあります。料金は書かれていません。",
         "出典は1つなので不明です。"],
        [THANLYIN], "不明")
  ]},
  {"from": "bago", "to": "kyaiktiyo", "both": True, "flag": "new", "options": [
    opt("バス・乗り合いタクシー（バゴー→キンプン）", "バゴー", "キンプン（チャイティーヨーのふもと）", "バス・乗り合いタクシー", "バゴーまたはヤンゴンからキンプンまで 8〜15米ドル（案内の記載）", "時間の記載なし", "バゴー",
        ["Take Your Backpack（2026年12月23日更新）は、キンプンへはバゴーまたはヤンゴンからバスか乗り合いタクシー、片道の交通費は8〜15米ドル、と書いています。",
         "キンプンから山頂近くまではトラックです。ゴールデンロックそのものまでの新しい料金ではありません。",
         "出典は1つなので不明です。料金は目安です。"],
        [KYAIK], "不明")
  ]},
  {"from": "heho", "to": "nyaung_shwe", "both": True, "flag": "new", "options": [
    opt("タクシー（ヘーホー空港→ニャウンシュエ）", "ヘーホー空港", "ニャウンシュエ", "タクシー", "約25,000〜35,000チャット（案内が引用した目安）", "約45〜60分", "ヘーホー空港",
        ["Way4i（2026年7月17日）は、ヘーホー空港からニャウンシュエまでタクシー、乗り合い、ホテル送迎があるとし、Kupiの目安として25,000〜35,000チャット、と書いています。料金は先に決めるよう勧めています。",
         "Kupiの案内も、ニャウンシュエまで約45〜60分、約25,000〜35,000チャット、と書いています。日付はページで確認できていません。",
         "2026年7月の案内なので、不明として追加します。料金・時間は目安です。"],
        [HEHO], "不明")
  ]},
  {"from": "dawei", "to": "myeik", "both": True, "flag": "new", "options": [
    opt("高速船（ダウェイ〜ミェイク）", "ダウェイ", "ミェイク", "高速船", "1人 200,000チャット", "約5時間", "ダウェイ",
        ["Eleven Media（2026年4月24日）は、4月の第3週から、高速船 Express 999 がミェイク〜ダウェイを結ぶ、と報じています。週1回、潮の具合で日程が決まるとあります。",
         "料金は1人200,000チャット、所要時間は約5時間です。",
         "2026年4月の情報で、90日より前です。その後も続いているかは、今回は確認できていません。不明として追加します。",
         "同じころ、ダウェイ〜ミェイクの道路が戦闘で通れない、という報道もあります。道路の古い行き方の表示は変えていません。",
         "料金・時間は目安です。"],
        [COAST], "不明")
  ]},
  {"from": "myeik", "to": "kawthaung", "both": True, "flag": "new", "options": [
    opt("高速船（ミェイク〜コータウン）", "ミェイク", "コータウン", "高速船", "1人 300,000チャット", "約6時間", "ミェイク",
        ["Eleven Media（2026年4月24日）は、高速船 Express 555 がミェイク〜コータウンを結ぶ、と報じています。週1回、潮の具合で日程が決まるとあります。",
         "料金は1人300,000チャット、所要時間は約6時間です。",
         "2026年4月の情報で、90日より前です。その後も続いているかは、今回は確認できていません。不明として追加します。料金・時間は目安です。"],
        [COAST], "不明")
  ]},
  {"from": "kalaw", "to": "shwenyaung", "both": True, "flag": "new", "options": [
    opt("観光列車（カロー〜シュエニャウン、貸し切りの案内）", "カロー", "シュエニャウン", "列車", "料金の記載なし", "時間の記載なし", "カロー駅",
        ["Eleven Media（2026年2月19日）は、2026年2月14日にカロー〜アウンバン〜ヘーホー〜シュエニャウンの往復観光列車が、貸し切りの特別列車として走り、民間ツアーの47人が乗った、と報じています。",
         "普通の毎日の列車として確認できたわけではありません。駅長を通して貸し切りを手配する、とあります。",
         "2026年2月の情報です。不明として追加します。"],
        [KALAW], "不明")
  ]},
  {"from": "pathein", "to": "mawtinsun", "both": False, "flag": "new", "options": [
    opt("船（パテイン港→モーティンソン）", "パテイン港", "モーティンソン", "船", "祭り期間の案内では1人 12,000〜40,000または50,000チャット", "夕方6時発、翌午前1時ごろ着（別の記事は午前1時30分ごろ）", "パテイン港 18:00",
        ["Myanmar Digital News（2026年2月28日）は、普段はパテイン港を午後6時に出て、モーティンソンに午前1時に着く、と書いています。祭りは2026年2月16日から3月2日まで、とあります。",
         "Global New Light of Myanmar（2026年2月22日）は、船はたいてい午後6時に出て午前1時30分ごろ着く、と書いています。パテイン港からカマウモー港へ高速船で行き、そこから車でパゴダへ行く、ともあります。",
         "GNLMの料金は、2人部屋・3人部屋などの種類により1人12,000〜40,000チャット、または50,000チャットです。",
         "2つの記事は2026年2月で、確認日の90日より前です。不明として追加します。料金・時間は目安です。"],
        [MDN, GNLM_MAW], "不明")
  ]},
]

places = [{
    "id": "mawtinsun",
    "ja": "モーティンソン",
    "my": "မော်တင်စွန်း",
    "en": "Mawtinsun",
    "kind": "town",
    "region": "エーヤワディ地域",
    "aliases": ["Mawtinsun", "Mawtinsoon", "Maw Tin Sun", "モーティンソン"],
    "lat": 15.9548598,
    "lng": 94.2435778,
    "coord_source": "OpenStreetMap node 4732404900 「Mahā Makuṭaraṁsī Myat Maw Tin Pagoda」",
    "coord_checked": CHECKED,
}]

data = {
    "meta": {
        "title": "ミャンマー路線 追加調査データ 第21弾（旅行記とターミナル案内）",
        "checked": CHECKED,
        "note": "古い情報だけの路線に、2025〜2026年の旅行案内や記事を新しい行き方として足す。古い行き方は残す。運休・危険は触らない。",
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
out = Path("/workspace/myanmar-route-research21/routes_new.json")
out.write_text(json.dumps(data, ensure_ascii=False, indent=1))
print("routes", len(routes), "places", len(places))
