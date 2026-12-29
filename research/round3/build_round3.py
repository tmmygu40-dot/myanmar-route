#!/usr/bin/env python3
# ミャンマー路線 第3弾: notes.md の調査結果を routes_new.json に変換する。
# 使い方: cd /workspace/myanmar-route-research3 && python3 build_round3.py
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
CHECKED = "2026-12-29"
OLD = "古い情報です（出典は数年前のもの）。今の料金・時刻とは違う可能性があります。"

S = {
 "mt": {"name": "Myanmar Travels「Yangon Circular Train: Complete 2026 Guide」（2026-08-12 更新）", "url": "https://myanmar-travels.com/yangon-circular-train/"},
 "eleven_bel": {"name": "Eleven Media「Battery-Electric Trains Launched on Yangon Circular Railway」（2026-03-25）", "url": "https://elevenmyanmar.com/news/battery-electric-trains-launched-on-yangon-circular-railway"},
 "myanmore": {"name": "MYANMORE「Nyaungdone & Danubyu: Life in the Delta」（2017-10-02）", "url": "https://www.myanmore.com/2017/10/nyaungdone-danubyu-life-delta/"},
 "wt_bilin": {"name": "Wikitravel「Bilin township」（日付なし）", "url": "https://wikitravel.org/en/Bilin_township"},
 "tf_taungoo": {"name": "Travelfish「How to get to Taungoo」（日付なし・古い情報）", "url": "https://www.travelfish.org/transport/burma_myanmar/yangon_and_surrounds/bago_region/taungoo/all"},
 "tf_mandalay": {"name": "Travelfish「How to get to Mandalay」（日付なし・古い情報）", "url": "https://www.travelfish.org/transport/burma_myanmar/central_burma_myanmar/mandalay_region/mandalay/all"},
 "tf_bagan": {"name": "Travelfish「How to get to Bagan」（2016年ごろの料金）", "url": "https://www.travelfish.org/transport/burma_myanmar/central_burma_myanmar/mandalay_region/bagan/all"},
 "tf_mlm": {"name": "Travelfish「How to get to Mawlamyine」（2016年ごろ）", "url": "https://www.travelfish.org/transport/burma_myanmar/southern_burma_myanmar/mon_state/mawlamyine/all"},
 "tf_dawei": {"name": "Travelfish「How to get to Dawei」（2016年初め時点の状況と記載）", "url": "https://www.travelfish.org/transport/burma_myanmar/southern_burma_myanmar/tanintharyi_region/dawei/all"},
 "wv_bagan": {"name": "Wikivoyage「Bagan」", "url": "https://en.wikivoyage.org/wiki/Bagan"},
 "wv_mlm": {"name": "Wikivoyage「Mawlamyine」", "url": "https://en.wikivoyage.org/wiki/Mawlamyine"},
 "wiki_bridge": {"name": "Wikipedia「Bogyoke Aung San bridge」（2017-05-09 開通）", "url": "https://en.wikipedia.org/wiki/Bogyoke_Aung_San_Bridge"},
 "wiki_bilu": {"name": "Wikipedia「Bilu Island」", "url": "https://en.wikipedia.org/wiki/Bilu_Island"},
 "wiki_chaungzon": {"name": "Wikipedia「Chaungzon」（座標 16.383N 97.533E）", "url": "https://en.wikipedia.org/wiki/Chaungzon"},
 "imna": {"name": "IMNA「Bus Companies Refuse Tickets Without Recommendation Letters from Conflict Areas」（2026-02-11）", "url": "https://monnews.org/2026/02/11/bus-companies-refuse-tickets-without-recommendation-letters-from-conflict-areas/"},
 "seat61": {"name": "The Man in Seat 61「Train travel in Myanmar」（2024年1月8日以降更新なし。2026年の注意書きあり）", "url": "https://www.seat61.com/Burma.htm"},
}

def ticket(where=None, how=None, adv=None, notes=None, source=None):
    return {"where_to_buy": where, "how": how, "advance_needed": adv, "notes": notes, "source": source or []}

def opt(title, steps, sources, vstatus, tk, boarding=None, fare=None, time=None, departure=None, notes=None, caution=None, evidence=None):
    return {"title": title, "steps": steps, "fare": fare, "time": time, "departure": departure,
            "notes": notes or [], "caution": caution, "sources": sources, "status": "目安", "checked": CHECKED,
            "verification_status": vstatus, "ticket": tk, "boarding_stops": boarding or [],
            "verification_evidence": evidence or sources}

def step(a, b, mode, fare=None, time=None, **kw):
    d = {"from": a, "to": b, "mode": mode, "fare": fare, "time": time}
    d.update(kw)
    return d

places = [
 {"id": "yangon_circular", "ja": "ヤンゴン環状線（一周）", "my": "ရန်ကုန် မြို့ပတ်ရထား", "en": "Yangon Circular Railway", "lat": 16.78155, "lng": 96.16114, "kind": "sight", "region": "ヤンゴン地域", "aliases": ["ヤンゴン環状鉄道", "Circular Train", "ヤンゴン市内一周列車"], "coord_source": "始発のヤンゴン中央駅の座標（既存データ stop_yangon_central と同じ）", "flag": "new"},
 {"id": "nyaungdon", "ja": "ニャウンドン", "my": "ညောင်တုန်း", "en": "Nyaungdon", "lat": 17.0417987, "lng": 95.64196, "kind": "town", "region": "エーヤワディ地域", "aliases": ["ニャウンドーネ", "Nyaungdone"], "coord_source": "OpenStreetMap Nominatim: place=town 'Nyaungdon'（way 1333328985、マウビン郡）", "flag": "new"},
 {"id": "bilin", "ja": "ビリン", "my": "ဘီးလင်း", "en": "Bilin", "lat": 17.2142678, "lng": 97.2318618, "kind": "town", "region": "モン州", "aliases": ["ビーリン", "Belin"], "coord_source": "OpenStreetMap Nominatim: place=town 'Bilin'（node 3845867853）", "flag": "new"},
 {"id": "pakokku", "ja": "パコック", "my": "ပခုက္ကူ", "en": "Pakokku", "lat": 21.3343349, "lng": 95.0944271, "kind": "town", "region": "マグウェ地域", "aliases": ["パコク"], "coord_source": "OpenStreetMap Nominatim: place=city 'Pakokku'（relation 14663704）", "flag": "new"},
 {"id": "shwebo", "ja": "シュエボ", "my": "ရွှေဘို", "en": "Shwebo", "lat": 22.5666618, "lng": 95.6999989, "kind": "town", "region": "ザガイン地域", "aliases": ["シュエボー"], "coord_source": "OpenStreetMap Nominatim: place=city 'Shwebo'（node 26576193）", "flag": "new"},
 {"id": "bilu_island", "ja": "ビルー島（チャウンゾン）", "my": "ဘီလူးကျွန်း", "en": "Bilu Island / Chaungzon", "lat": 16.3824604, "lng": 97.5255968, "kind": "sight", "region": "モン州", "aliases": ["ビールー島", "チャウンゾン", "Chaungzon", "Bilu Kyun", "Ogre Island"], "coord_source": "OpenStreetMap Nominatim: place=island 'Bilu Island'（node 4616456307）。町チャウンゾンは node 3911019881（16.3536096, 97.5517764）", "flag": "new"},
 {"id": "meiktila", "ja": "メイクテーラ", "my": "မိတ္ထီလာ", "en": "Meiktila", "lat": 20.8814233, "lng": 95.8619463, "kind": "town", "region": "マンダレー地域", "aliases": ["メイッティーラ"], "coord_source": "OpenStreetMap Nominatim: place=city 'Meiktila'（node 26576223）", "flag": "new"},
]

stops = [
 {"id": "stop_mandalay_thiri_mandala", "name": "ティリマンダラ・バスステーション（マンダレー 23rd Street）", "name_my": "သီရိမန္တလာ", "lat": 21.9875131, "lng": 96.0708569, "city": "mandalay", "kind": "stop", "type": "stop", "serves": "モンユワ、シュエボ、パコック方面", "source": S["tf_mandalay"], "coord_source": "OpenStreetMap Nominatim: amenity=bus_station 'Thiri Mandalar Bus Terminal'（way 264270359、23x24 St）"},
 {"id": "stop_taungoo_station", "name": "タウンングー駅", "name_my": None, "lat": 18.9353523, "lng": 96.4373016, "city": "taungoo", "kind": "stop", "type": "stop", "serves": "ヤンゴン〜マンダレー線", "source": S["tf_taungoo"], "coord_source": "OpenStreetMap Nominatim: railway=station 'Taungoo Station'（node 1454681924）"},
 {"id": "stop_mawlamyine_station", "name": "モーラミャイン駅", "name_my": None, "lat": 16.47143, "lng": 97.6355997, "city": "mawlamyine", "kind": "stop", "type": "stop", "serves": "ヤンゴン方面（北）、イェー・ダウェイ方面（南）", "source": S["tf_mlm"], "coord_source": "OpenStreetMap Nominatim: railway=station 'Mawlamyine Station'（node 1953834095）"},
 {"id": "stop_nyaung_u_local_bus", "name": "ニャウンウー ローカルバス乗り場（メインロード沿い）", "name_my": None, "lat": None, "lng": None, "city": "bagan", "kind": "stop", "type": "stop", "serves": "マグウェ、パコック、モンユワ方面", "source": S["tf_bagan"], "coord_source": "地図上の位置は未確認（Nominatim では見つからず）。出典は「Nyaung U の Main Road にある小さいローカルバス乗り場」とだけ記載"},
 {"id": "stop_taungoo_bus_kiosks", "name": "タウンングー バス会社の切符売り場（町の東側に点在）", "name_my": None, "lat": None, "lng": None, "city": "taungoo", "kind": "stop", "type": "stop", "serves": "マンダレー、メイクテーラ、カロー方面", "source": S["tf_taungoo"], "coord_source": "地図上の位置は未確認（出典は「町の東側に点在」とだけ記載）"},
]

routes = []

# 1 ヤンゴン環状線
routes.append({"from": "yangon", "to": "yangon_circular", "both": False, "flag": "new", "region": "ヤンゴン地域", "options": [
 opt("環状線の列車（市内を一周）",
     [step("ヤンゴン中央駅", "ヤンゴン中央駅（一周して戻る）", "列車（環状線）", "800チャット", "1周およそ2.5時間", depart="ヤンゴン中央駅")],
     [S["mt"], S["eleven_bel"]], "運行確認",
     ticket("どの駅でも買える。ヤンゴン中央駅ではホーム上の小さい切符売り場（改札を入り、歩道橋を渡った先）", "駅の切符売り場で買う", False, "詳しい時刻は YRS Move アプリで確認できると出典に記載。", [S["mt"]]),
     ["stop_yangon_central"], fare="800チャット", time="1周およそ2.5時間", departure="ヤンゴン中央駅",
     notes=["始発 07:05、最終 16:45（ヤンゴン中央駅発）。中央駅発の時刻例：07:05、08:40、08:55、09:30、11:10、14:00、14:40、16:05、16:45。",
            "全長およそ46km。",
            "2026年3月25日から電池式の電気機関車（BEL）が環状線で走り始めた（Eleven Media）。",
            "駅には兵士が多いので写真・動画は撮らないように、と出典に注意書きあり。"],
     evidence=[S["eleven_bel"], S["mt"]])
]})

# 2 ニャウンドン
routes.append({"from": "yangon", "to": "nyaungdon", "both": True, "flag": "new", "region": "エーヤワディ地域", "options": [
 opt("バス",
     [step("ヤンゴン（ダゴン・エーヤー・バスターミナル）", "ニャウンドン", "バス", "1,000〜2,000チャット", "1時間以内", depart="ダゴン・エーヤー・バスターミナル")],
     [S["myanmore"]], "古い情報",
     ticket("ダゴン・エーヤー・バスターミナル（ラインタヤー）", None, None, "買い方の詳しい記載は出典になし。", [S["myanmore"]]),
     ["stop_dagon_ayar"], fare="1,000〜2,000チャット", time="1時間以内", departure="ダゴン・エーヤー・バスターミナル",
     notes=["ヤンゴンから北西に約50km。", "観光客が少ないため、着いたあとパスポートとビザの確認に時間がかかることがある、と出典に記載。", OLD])
]})

# 3 ビリン
routes.append({"from": "yangon", "to": "bilin", "both": True, "flag": "new", "region": "モン州", "options": [
 opt("バス",
     [step("ヤンゴン（アウンミンガラー）", "ビリン", "バス", None, "約4時間", depart="アウンミンガラー・ハイウェイ・バスステーション")],
     [S["wt_bilin"]], "古い情報",
     ticket("アウンミンガラー・ハイウェイ・バスステーション、または宿の受付", "宿の受付で手配できることが多い、と出典に記載", None, None, [S["wt_bilin"]]),
     ["stop_aung_mingalar"], time="約4時間", departure="アウンミンガラー・ハイウェイ・バスステーション",
     notes=["最初のバスは 06:30、そのあと 14:30 まで1時間おき。", "ヤンゴンから約203km（126マイル）。", "料金は出典に記載なし。", OLD]),
 opt("列車",
     [step("ヤンゴン中央駅", "ビリン", "列車", None, "約4時間", depart="ヤンゴン中央駅")],
     [S["wt_bilin"], S["seat61"]], "古い情報",
     ticket("駅の窓口、またはヤンゴン中心部のサクラビル向かいの事務所（事前予約窓口）", "窓口で買う。外国人はパスポート（またはパスポート番号）が必要と出典に記載", None, "外国人には安全上の理由で列車の切符を売っていないとの報告があります（Seat61、2026年）。買う前に確認してください。", [S["wt_bilin"], S["seat61"]]),
     ["stop_yangon_central"], time="約4時間", departure="ヤンゴン中央駅",
     notes=["一番早い列車は 7:15 ごろ。遅れることもある。", "等級はスーパークラスとオーディナリークラス。", "料金は出典に記載なし。ビリン駅の地図上の位置は未確認。", OLD])
]})

# 4 タウンウー（バス）— 既存は列車のみ
routes.append({"from": "yangon", "to": "taungoo", "both": True, "flag": "correction", "region": "バゴー地域", "options": [
 opt("バス（追加情報）",
     [step("ヤンゴン（アウンミンガラー）", "タウンングー", "バス", "4,000チャット", "6〜7時間", depart="アウンミンガラー・ハイウェイ・バスステーション")],
     [S["tf_taungoo"]], "古い情報",
     ticket("アウンミンガラー・ハイウェイ・バスステーション", None, None, "タウンングー側では、バス会社の切符売り場が町の東側に点在。宿に聞くか、宿に代わりに買ってもらえる（少し手数料がかかる）。", [S["tf_taungoo"]]),
     ["stop_aung_mingalar"], fare="4,000チャット", time="6〜7時間", departure="アウンミンガラー・ハイウェイ・バスステーション",
     notes=["既存データには列車のみ。バスの行き方を追加。", "Wikivoyage では新しい道で3〜4時間（既存データの注記）。", OLD])
]})
routes.append({"from": "taungoo", "to": "mandalay", "both": True, "flag": "new", "region": "バゴー地域", "options": [
 opt("バス", [step("タウンングー", "マンダレー", "バス", "8,000チャット", None)], [S["tf_taungoo"]], "古い情報",
     ticket("タウンングーのバス会社の切符売り場（町の東側に点在）", "宿に聞くか、宿に代わりに買ってもらう", None, None, [S["tf_taungoo"]]),
     ["stop_taungoo_bus_kiosks"], fare="8,000チャット", notes=[OLD]),
 opt("列車", [step("タウンングー駅", "マンダレー", "列車", None, "タジーまで約6時間、そのあとマンダレーまで約3時間", depart="タウンングー駅")], [S["tf_taungoo"], S["seat61"]], "古い情報",
     ticket("タウンングー駅の窓口", None, None, "外国人には安全上の理由で列車の切符を売っていないとの報告があります（Seat61、2026年）。買う前に確認してください。", [S["seat61"]]),
     ["stop_taungoo_station"], departure="タウンングー駅",
     notes=["タウンングー発 13:04、21:35、00:04 の3本がタジー・マンダレー方面へ。", "出典の料金はドル表示（タジーまで $11）なのでチャットには直していない。", OLD])
]})
routes.append({"from": "taungoo", "to": "meiktila", "both": True, "flag": "new", "region": "バゴー地域", "options": [
 opt("バス", [step("タウンングー", "メイクテーラ", "バス", "5,000チャット", "8〜9時間")], [S["tf_taungoo"]], "古い情報",
     ticket("タウンングーのバス会社の切符売り場（町の東側に点在）", None, None, None, [S["tf_taungoo"]]),
     ["stop_taungoo_bus_kiosks"], fare="5,000チャット", time="8〜9時間", notes=[OLD])
]})
routes.append({"from": "taungoo", "to": "kalaw", "both": True, "flag": "new", "region": "バゴー地域", "options": [
 opt("夜行バス（直通）", [step("タウンングー", "カロー", "夜行バス", "17,000チャット", None)], [S["tf_taungoo"]], "古い情報",
     ticket("タウンングーのバス会社の切符売り場（町の東側に点在）", "満席ならヤンゴン発の通過バスに乗れることもある。宿からバス会社に電話して席を取ってもらうのがおすすめ（しないと通路に座ることになりやすい）", None, None, [S["tf_taungoo"]]),
     ["stop_taungoo_bus_kiosks"], fare="17,000チャット", notes=["夕方〜夜に何本か出る。", OLD])
]})

# 5 マンダレー ティリマンダラ発
thiri_ticket = ticket("ティリマンダラ・バスステーションの窓口、または宿・旅行代理店", "宿の受付で買うのが簡単（少し手数料がかかる）", None, None, [S["tf_mandalay"]])
routes.append({"from": "mandalay", "to": "monywa", "both": True, "flag": "correction", "region": "マンダレー地域", "options": [
 opt("乗り場の補足（ティリマンダラ発）", [step("マンダレー（ティリマンダラ・バスステーション）", "モンユワ", "バス・乗り合いタクシー", None, None, depart="ティリマンダラ・バスステーション（23rd Street）")],
     [S["tf_mandalay"]], "古い情報", thiri_ticket, ["stop_mandalay_thiri_mandala"],
     notes=["マンダレーからモンユワ・シュエボ・パコック方面は、小さめのティリマンダラ・バスステーション（23rd Street）から出る。", "乗り合いタクシーの例：モンユワ 7,000チャット（前の席は 8,000チャット）。乗り合いタクシーは宿まで迎え・送りがある。", OLD])
]})
for dest, ja in [("shwebo", "シュエボ"), ("pakokku", "パコック")]:
    routes.append({"from": "mandalay", "to": dest, "both": True, "flag": "new", "region": "マンダレー地域", "options": [
     opt("バス・乗り合いタクシー", [step("マンダレー（ティリマンダラ・バスステーション）", ja, "バス・乗り合いタクシー", None, None, depart="ティリマンダラ・バスステーション（23rd Street）")],
         [S["tf_mandalay"]], "古い情報", thiri_ticket, ["stop_mandalay_thiri_mandala"],
         departure="ティリマンダラ・バスステーション（23rd Street）",
         notes=["出典は「ティリマンダラ・バスステーションがモンユワ・シュエボ・パコック方面」とだけ記載。料金・時間・本数は記載なし。", OLD])
    ]})

# 6 ニャウンウーのローカルバス
local_ticket = ticket("ニャウンウーのローカルバス乗り場（メインロード沿い）、または宿の受付", None, None, "買い方の詳しい記載は出典になし。", [S["tf_bagan"]])
routes.append({"from": "bagan", "to": "pakokku", "both": True, "flag": "new", "region": "マンダレー地域", "options": [
 opt("ローカルバス", [step("ニャウンウー（ローカルバス乗り場）", "パコック", "ローカルバス", None, None, depart="ニャウンウー ローカルバス乗り場（メインロード沿い）")],
     [S["tf_bagan"]], "古い情報", local_ticket, ["stop_nyaung_u_local_bus"],
     departure="ニャウンウー ローカルバス乗り場（メインロード沿い）",
     notes=["出典は「ニャウンウーのメインロードにある小さいローカルバス乗り場からマグウェ・パコック・モンユワ方面」とだけ記載。料金・時間は記載なし。", OLD])
]})
routes.append({"from": "bagan", "to": "magway", "both": True, "flag": "correction", "region": "マンダレー地域", "options": [
 opt("乗り場の補足（ニャウンウーのローカルバス乗り場）", [step("ニャウンウー（ローカルバス乗り場）", "マグウェ", "ローカルバス", None, None, depart="ニャウンウー ローカルバス乗り場（メインロード沿い）")],
     [S["tf_bagan"]], "古い情報", local_ticket, ["stop_nyaung_u_local_bus"],
     notes=["Travelfish：ニャウンウーのメインロードにある小さいローカルバス乗り場からマグウェ・パコック・モンユワ方面のローカルバスが出る。", "一方 Wikivoyage では、バガン→マグウェのバスは空港近くのバスステーションから 10:00、12:30、23:30 発、6時間、4,000チャット。乗り場が2つあるので、どちらから出るか現地で確認。", OLD])
]})

# 7 バガン→モンユワ 乗り合いタクシー（パコック経由）
routes.append({"from": "bagan", "to": "monywa", "both": True, "flag": "correction", "region": "マンダレー地域", "options": [
 opt("乗り合いタクシー（パコック経由・追加情報）", [step("バガン（ニャウンウー）", "モンユワ（パコック経由）", "乗り合いタクシー", "4,000チャット", "約3.5時間")],
     [S["tf_bagan"]], "古い情報",
     ticket("宿の受付", "宿やホテルの受付で予約できる。ピィ行きバス以外は宿まで迎えに来ると出典に記載", None, None, [S["tf_bagan"]]),
     [], fare="4,000チャット", time="約3.5時間",
     notes=["パコックを通ってモンユワへ行く。", OLD])
]})

# 8 モーラミャイン発ヤンゴン行きバスの途中下車
for dest, ja in [("thaton", "タトン"), ("kyaikto", "チャイトー"), ("bago", "バゴー")]:
    routes.append({"from": "mawlamyine", "to": dest, "both": False, "flag": "correction" if dest == "bago" else "new", "region": "モン州", "options": [
     opt("ヤンゴン行きバスの途中下車", [step("モーラミャイン（メインのバスステーション）", ja, "バス（ヤンゴン行き）", None, None, depart="モーラミャイン メインのバスステーション")],
         [S["tf_mlm"]], "古い情報",
         ticket("モーラミャイン メインのバスステーション（幹線道路沿い、ウーカンティ・パゴダの東）", None, None, "途中で降りる場合の料金は出典に記載なし。", [S["tf_mlm"]]),
         ["stop_mawlamyine_bus"], departure="モーラミャイン メインのバスステーション",
         notes=["モーラミャイン発のヤンゴン行きバスは1時間おき。途中の" + ja + "で降ろしてもらえる。", "ヤンゴンまでの料金は 6,000チャット（途中下車の料金は記載なし）。", "逆向き（" + ja + "からモーラミャイン）については出典に記載なし。", OLD])
    ]})
routes.append({"from": "mawlamyine", "to": "yangon", "both": True, "flag": "correction", "region": "モン州", "options": [
 opt("列車（北行きの途中駅・補足）", [step("モーラミャイン駅", "ヤンゴン", "列車", None, None, depart="モーラミャイン駅")],
     [S["tf_mlm"]], "古い情報",
     ticket("モーラミャイン駅の窓口", None, None, "外国人には安全上の理由で列車の切符を売っていないとの報告があります（Seat61、2026年）。買う前に確認してください。", [S["seat61"]]),
     ["stop_mawlamyine_station"],
     notes=["北行きの列車はタトン、チャイトー（ゴールデンロック）、バゴーを通ってヤンゴンへ。北行きは1日3本（8:00、19:30、20:55）。", "2026年からは新しいエアコン列車 DEMU が走っている（既存データ参照）。", OLD])
]})

# 9 ビルー島
routes.append({"from": "mawlamyine", "to": "bilu_island", "both": True, "flag": "new", "region": "モン州", "options": [
 opt("橋（ボージョーアウンサン橋）を渡る", [step("モーラミャイン（ムポン側）", "ビルー島（カニョー村側）", "橋を渡る（車・バイクなど）", None, None)],
     [S["wiki_bridge"], S["wiki_bilu"]], "不明",
     ticket(None, None, None, "橋を渡る料金の記載は出典になし。", []),
     [], notes=["ボージョーアウンサン橋（ビルー島橋）は 2017年5月9日に開通。長さ1,586m。", "橋を渡る乗り物（バス・乗り合いなど）の種類・料金は今回の出典では確認できず。"],
     caution="橋の開通後の乗り物の情報は未確認。"),
 opt("渡し船（橋ができる前の情報）", [step("モーラミャイン（船着き場）", "ビルー島", "渡し船", "600チャット", None)],
     [S["wv_mlm"]], "古い情報",
     ticket("船着き場", None, None, None, [S["wv_mlm"]]),
     [], fare="600チャット",
     notes=["Wikivoyage：Help Grandmother レストランの隣の船着き場から小さい渡し船が10分おき、600チャット。", "この情報は 2017年の橋の開通より前のもの。今も船が走っているかは不明。", OLD],
     caution="橋の開通前の情報です。")
]})

corrections = [
 {"route": "mawlamyine -> dawei / ye -> dawei / dawei -> myeik（バス）", "flag": "correction",
  "issue": "Travelfish（2016年初め時点）：ヤンゴンから南へ向かう通過バスは、途中の町では降ろすだけで乗せないことがある。モーラミャインでは、ヤンゴン〜ダウェイ／ミェイクのバスは乗客を乗せないため、ダウェイ方面へは町の南の「ダウェイ・バスステーション」から出る便を使う。ダウェイからミェイクだけ、などの区間だけのバスは少ない。北から南へ行くときは、その町から出る便を探す必要がある。今も同じかは不明。",
  "sources": [S["tf_dawei"], S["tf_mlm"]], "verification_status": "古い情報"},
 {"route": "mawlamyine -> bilu_island（渡し船）", "flag": "correction",
  "issue": "2017年5月9日にボージョーアウンサン橋が開通し、モーラミャインとチャウンゾン（ビルー島）がつながった。橋の前の渡し船の時刻・料金は古い情報として扱う。",
  "sources": [S["wiki_bridge"]], "verification_status": "不明"},
]

verification_log = [
 {"route": "yangon -> yangon_circular（環状線）", "before": "不明", "after": "運行確認",
  "evidence": [S["eleven_bel"], S["mt"]], "checked": CHECKED},
]

data = {
 "meta": {
  "title": "ミャンマー路線 追加調査データ 第3弾（途中版）",
  "checked": CHECKED,
  "note": "routes.json と同じ形に、flag（new/correction）、verification_status（運行確認/古い情報/運休/危険/不明）、ticket、boarding_stops を追加。料金・時間はすべて目安。",
  "disclaimer": "出典の多くは数年前の情報。出発前に現地で確認してください。",
  "round3_note": "2026-12-29 第3弾。notes.md の調査結果（環状線、ニャウンドン、ビリン、タウンウー、マンダレー ティリマンダラ、ニャウンウーのローカルバス、ビルー島など）を変換。"
 },
 "places": places,
 "stops": stops,
 "routes": routes,
 "corrections_to_existing": corrections,
 "verification_log": verification_log,
 "common_problems": [],
}

# tips（Phase B の結果があれば合流）
tips_path = os.path.join(HERE, "tips_round3.json")
if os.path.exists(tips_path):
    t = json.load(open(tips_path))
    data["common_problems"] = t.get("common_problems", [])
    for rt in data["routes"]:
        key = rt["from"] + "->" + rt["to"]
        if key in t.get("route_tips", {}):
            rt["tips"] = t["route_tips"][key]
    if t.get("extra_corrections"):
        data["corrections_to_existing"].extend(t["extra_corrections"])
    if t.get("extra_verification_log"):
        data["verification_log"].extend(t["extra_verification_log"])

# Phase C（SME）の結果があれば合流
sme_path = os.path.join(HERE, "sme_round3.json")
if os.path.exists(sme_path):
    s = json.load(open(sme_path))
    data["places"].extend(s.get("places", []))
    data["stops"].extend(s.get("stops", []))
    data["routes"].extend(s.get("routes", []))

# 重複チェック（既存 routes.json との突き合わせ）
ex = json.load(open("/workspace/myanmar-route/data/routes.json"))
ex_places = set(p["id"] for p in ex["places"])
ex_pairs = set((r["from"], r["to"]) for r in ex["routes"])
for r in ex["routes"]:
    ex_pairs.add((r["to"], r["from"]))  # 逆向きも同じ路線として扱う
for p in data["places"]:
    if p["id"] in ex_places:
        print("WARN place already exists:", p["id"])
for r in data["routes"]:
    exists = (r["from"], r["to"]) in ex_pairs
    if exists and r["flag"] != "correction":
        print("WARN route exists but flag=new:", r["from"], r["to"])
    if not exists and r["flag"] == "correction":
        print("WARN route not existing but flag=correction:", r["from"], r["to"])
stop_ids = set(s["id"] for s in ex["stops"]) | set(s["id"] for s in data["stops"])
place_ids = ex_places | set(p["id"] for p in data["places"])
for r in data["routes"]:
    for e in (r["from"], r["to"]):
        if e not in place_ids: print("WARN unknown place", e)
    for o in r["options"]:
        for b in o["boarding_stops"]:
            if b not in stop_ids: print("WARN unknown stop", b)

json.dump(data, open(os.path.join(HERE, "routes_new.json"), "w"), ensure_ascii=False, indent=1)
print("places", len(data["places"]), "stops", len(data["stops"]), "routes", len(data["routes"]),
      "options", sum(len(r["options"]) for r in data["routes"]), "corrections", len(data["corrections_to_existing"]),
      "common_problems", len(data["common_problems"]))
