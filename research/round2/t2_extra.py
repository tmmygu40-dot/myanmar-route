# -*- coding: utf-8 -*-
# T-2 追加調査（2026-12-29）。build_research.py の最後、json.dump の直前で実行される。
import json as _json

def _src(name, url): return {"name": name, "url": url}

WV_YGN = WV("Yangon")
GUCHI_NS = _src("ぐちをぐろーぶ@ミャンマー「ヤンゴンからグエサウン・ビーチへの行き方」（2019年1月、2022年7月更新）", "https://guchiwo-globe.com/myanmar/myanmar-yangon-ngwesaung-access/")
G12 = lambda a, b: _src(f"12Go「{a} to {b}」（2026年12月29日確認。ページ内の表示に矛盾あり）", f"https://12go.co/en/travel/{a}/{b}")
EL_FLIGHT = EL("domestic-flights-to-myitkyina-and-putao-to-resume-in-early-april", "Domestic flights to Myitkyina and Putao to resume in early April（2026-04-03）")
X_KAWTHAUNG = _src("X の投稿（2026-10-19）：ミャンマー・ナショナル航空 UB345便（ATR 72-600）がコータウンに到着した写真", "https://x.com/LinThuAung772/status/2112152200856400179")
X_DEMU_MLM_1 = _src("X：Myanmar ITV「DEMU Train Service Launched: Yangon–Mawlamyine–Yangon」（2026-07-02）", "https://x.com/myanmaritv/status/2072534261597429770")
X_DEMU_MLM_2 = _src("X：Views of Myanmar「2026年7月1日からヤンゴン〜モーラミャインにDEMU（83Up/84Down）」（2026-06-25）", "https://x.com/ViewsofMM22/status/2070055524150976892")
X_DEMU_MLM_3 = _src("X：The Star「DEMU 83列車 ヤンゴン〜モーラミャインが約40分遅れ」（2026-10-11）", "https://x.com/staronline/status/2109236840918085849")
X_SIGHTSEEING = _src("X：Eleven Media「ピンウールィン〜ゴテック、カロー〜シュエニャウン、タウンジー〜パウムーの観光列車が2月に多くの乗客」（2026-02-19）", "https://x.com/ElevenMyanmar/status/2024409091410731364")
X_HSIPAW_Q = _src("X の返信（2026-11-22）：「マンダレー〜シーポーの定期列車は今走っていないのか？ピンウールィン〜ゴテックの観光列車だけか？」という質問", "https://x.com/AungThuka4/status/2124483387956302048")
X_NS = _src("X：Visit Myanmar「Yangon - Ngwe Saung」観光PR（2026-09-23）", "https://x.com/VisitMyanmar_MM/status/2102563606172741699")
X_NS_ROAD = _src("X：消防局「パテイン〜グエサウン〜チャウター道路に木が倒れた」（2026-09-30）", "https://x.com/fsd_gov_mm/status/2105214143410082266")
TYB = lambda t, slug: _src(f"Take Your Backpack「Backpacking in {t}」（2026年12月14日更新）", f"https://www.takeyourbackpack.com/backpacking-in-myanmar/visit-{slug}/")
CHIN_BUS = _src("ミャンマー政府観光（Travel Chin State）「Buses」（日付なし。2020年ごろの情報と思われる）", "https://chin.tourism.gov.mm/travel-services/buses/")
WV_WEST = WV("Western Myanmar")
EL_CHIN_ROAD = _src("Eleven Media「Kalay-Falam-Hakha Road section repaired after landslide, traffic resumes」（2026-10-02）", "https://elevenmyanmar.com/news/kalay-falam-hakha-road-section-repaired-after-landslide-traffic-resumes")

def _find(f, t, title_part=None):
    for r in routes:
        if r["from"] == f and r["to"] == t:
            for o in r["options"]:
                if title_part is None or title_part in o["title"]:
                    return o
    return None

def _add_note(o, text):
    if o is not None and text not in o["notes"]:
        o["notes"].append(text)

def _add_src(o, s):
    if o is not None and s not in o["sources"]:
        o["sources"].append(s)

# ---------- 2. X・報道による確認（verification） ----------
verification_log = []
def _log(route_name, before, after, evidence):
    verification_log.append({"route": route_name, "before": before, "after": after, "evidence": evidence, "checked": C})

# ヤンゴン〜コータウン 飛行機：2026年4月に国内線再開（運輸通信省、Eleven報道）、2026年10月に到着便の投稿
o = _find("yangon", "kawthaung", "飛行機")
if o:
    b = o["verification_status"]
    o["verification_status"] = "運行確認"
    _add_note(o, "Eleven Media（2026-04-03）：運輸通信省によると、3月25日からコータウンなどへの国内線が再開。X（2026-10-19）：ミャンマー・ナショナル航空の便がコータウンに着いた写真の投稿あり。便数・料金は目安として要確認。")
    _add_src(o, EL_FLIGHT); _add_src(o, X_KAWTHAUNG)
    _log("yangon -> kawthaung（飛行機）", b, "運行確認", [EL_FLIGHT, X_KAWTHAUNG])

# ヤンゴン〜シットウェ 飛行機：飛んでいる情報はあるが、シットウェは危険地域
o = _find("yangon", "sittwe", "飛行機")
if o:
    _add_note(o, "Eleven Media（2026-04-03）：3月25日からシットウェへの国内線が運航。ただしシットウェ周辺は危険地域（外務省・Wikivoyage）なので、状態は「不明」のまま。")
    _add_src(o, EL_FLIGHT)
    _log("yangon -> sittwe（飛行機）", o["verification_status"], o["verification_status"], [EL_FLIGHT])

# ミェイク・ダウェイ行き飛行機：12Go に掲載はあるが、日付のある運行情報は見つからず
o = _find("yangon", "dawei", "飛行機")
if o:
    _add_note(o, "12Go（2026-12-29確認）にヤンゴン〜ダウェイの Myanmar Airways International 便（9:20発、約50分、143.04米ドル）が載っている。ただし12Goのページは表示に矛盾があり、日付のある運行情報ではないので「不明」のまま。")
    _add_src(o, G12("yangon", "dawei"))
    _log("yangon -> dawei（飛行機）", o["verification_status"], o["verification_status"], [G12("yangon", "dawei")])
o = _find("yangon", "myeik", "飛行機")
if o:
    _log("yangon -> myeik（飛行機）", o["verification_status"], o["verification_status"], ["X（2026-04-27）に「ミェイクを拠点とするMNA便の運航」という見出しのみ。路線の中身は確認できず。"])

# プータオ
o = _find("myitkyina", "putao", "飛行機")
if o:
    _add_note(o, "Eleven Media（2026-04-03）：プータオへの定期国内線は2026年4月5日に再開予定と発表。許可が必要な点は変わらず。")
    _add_src(o, EL_FLIGHT)
    _log("myitkyina -> putao（飛行機）", o["verification_status"], o["verification_status"], [EL_FLIGHT])

# カロー〜シュエニャウン 観光列車：2026年2月の報道（X）
o = _find("kalaw", "shwenyaung", "列車")
if o:
    _add_note(o, "X の Eleven Media 投稿（2026-02-19）：カロー〜シュエニャウンの観光列車が2026年2月に多くの乗客を集めた。2026年2月時点の情報で、今も走っているかは未確認のため「古い情報」のまま。")
    _add_src(o, X_SIGHTSEEING)
    _log("kalaw -> shwenyaung（列車）", o["verification_status"], o["verification_status"], [X_SIGHTSEEING])

# ピンウールィン〜ゴテック観光列車
o = _find("pyin_oo_lwin", "gokteik")
if o:
    _add_note(o, "X：Eleven Media（2026-01-15、2026-02-19）が観光列車の運行と人気を報道。2026-09-01 に運輸通信省の副大臣がピンウールィン〜ゴテック区間を視察（Myanmar ITV）。")
    _log("pyin_oo_lwin -> gokteik（観光列車）", o["verification_status"], o["verification_status"], ["https://x.com/ElevenMyanmar/status/2011735837218865634", "https://x.com/ElevenMyanmar/status/2024409091410731364", "https://x.com/myanmaritv/status/2094636120894042477"])

# ---------- 既存ルートへの訂正・補足 ----------
corrections.append({
 "route": "yangon -> mawlamyine（列車）", "flag": "correction",
 "issue": "2026年7月1日から、ヤンゴン〜モーラミャインにエアコン付きDEMU列車（83Up／84Down）が走り始めた（Myanmar ITV 2026-07-02 など）。2026-10-11 には83列車が約40分遅れたという投稿があり、その時点で運行していたとみられる。料金・時刻は今回確認できていない。外国人への切符販売制限の報告（Seat61）があるので要確認。",
 "sources": [X_DEMU_MLM_2, X_DEMU_MLM_1, X_DEMU_MLM_3, S61],
 "verification_status": "運行確認"})
corrections.append({
 "route": "mandalay -> hsipaw（列車）", "flag": "correction",
 "issue": "X の返信（2026-11-22）で「マンダレー〜シーポーの定期列車は今走っていないのか？ピンウールィン〜ゴテックの観光列車だけか？」という質問があった。質問であって確認ではないので「不明」のまま。",
 "sources": [X_HSIPAW_Q], "verification_status": "不明"})
corrections.append({
 "route": "yangon -> ngwe_saung / yangon -> chaung_tha / yangon -> pathein（バス）", "flag": "correction",
 "issue": "12Go（2026-12-29確認）に、JJ Express のヤンゴン→グエサウン（アウンミンガラー 6:00発、約7時間）、ヤンゴン→チャウター（約7時間、1日1便）、ヤンゴン→パテインのバスが載っている。表示価格はどれも「MMK 22,201」「USD 10.57」で同じなので、価格は信用しない。ページ下部には「Buses are not available」とも出ていて矛盾がある。X では、2026-09-23 の観光PRと 2026-09-30 の道路の倒木の投稿はあるが、バスの運行を直接示す投稿は見つからなかった。切符：直通バスはヤンゴン中央駅前のバス会社オフィスかホテルで予約（ぐちをぐろーぶ、2022年更新）。パテイン行きはダゴン・エーヤーのオフィスで買う。帰りはグエサウンのホテルかバス停近くのオフィスで予約。",
 "sources": [G12("yangon", "ngwe-saung"), G12("yangon", "chaung-tha"), G12("yangon", "pathein"), GUCHI_NS, X_NS, X_NS_ROAD],
 "verification_status": "不明"})
corrections.append({
 "route": "yangon -> hpa_an / yangon -> kinpun（バス）", "flag": "correction",
 "issue": "12Go（2026-12-29確認）：ヤンゴン→パアンは Mandalar Minn Express が1日1便、約7時間。ヤンゴン→キンプンは Asia Dragon のバス（22:00発の記載）と列車（ヤンゴン中央 6:30発の記載）が載っている。12Goの表示は矛盾があるので、運行の確認には使わない。",
 "sources": [G12("yangon", "hpa-an"), G12("yangon", "kinpun")],
 "verification_status": "不明"})
corrections.append({
 "route": "列車全般（外国人の切符）", "flag": "correction",
 "issue": "Seat61 の2026年の注意書き「外国人には安全上の理由で列車の切符を売っていないとの報告」。X と Facebook の検索では、これを確かめる日付つきの投稿は見つからなかった。",
 "sources": [S61], "verification_status": "不明"})

# ---------- 3. 切符の買い方（ticket） ----------
BUS_YGN_AM = tk("アウンミンガラー・ハイウェイ・バスステーションの各バス会社の窓口、またはヤンゴン中央駅の向かい（スタジアム前）にある各社の切符売り場",
                "中央駅向かいの売り場で買うと、バスステーションまでの送迎（ピックアップ 約1,000チャット）が付くことがある（Wikivoyage）。ホテルでも手配できることが多い。",
                None, "古い情報です（Wikivoyage、数年前）。売り場の場所は変わっている可能性があります。", [WV_YGN])
BUS_YGN_HTY = tk("ラインタヤー（ダゴン・エーヤー）ハイウェイ・バスステーションの窓口",
                 "ターミナルのオフィスで切符を買う（ぐちをぐろーぶ）。ホテルでも手配できることが多い。",
                 None, "古い情報です（2022年更新）。", [GUCHI_NS, WV_YGN])
TRAIN_ST = tk("出発する駅の窓口（ヤンゴンでは事前予約窓口＝ボージョーアウンサン通り、サクラタワー向かい）",
              "駅の窓口で事前に買う（Wikivoyage）。", None,
              "外国人には安全上の理由で列車の切符を売っていないとの報告あり（Seat61、2026年）。要確認。", [S61])
TRAIN_MLM = tk("駅の窓口、または市内の事前予約窓口",
               "Wikivoyage Mawlamyine：切符は出発の3日前から市内の予約窓口で売り出される。", None,
               "外国人には安全上の理由で列車の切符を売っていないとの報告あり（Seat61、2026年）。要確認。", [WV("Mawlamyine"), S61])

ticket_fills = [
 # (from, to, title_part, ticket, boarding_stops or None)
 ("pathein", "ngathaingchaung", None, tk("パテイン ハイウェイ・バスステーションの窓口", None, None, "買い方の詳しい記載は出典になし。", [WV("Pathein")]), None),
 ("bago", "mawlamyine", "列車", TRAIN_ST, None),
 ("bago", "naypyidaw", "列車", TRAIN_ST, None),
 ("yangon", "taungoo", "列車", TRAIN_ST, None),
 ("ye", "dawei", "列車", TRAIN_ST, None),
 ("hinthada", "pathein", "列車", TRAIN_ST, None),
 ("mandalay", "myitkyina", "列車", tk("マンダレー中央駅の窓口（2階）", None, None, "外国人には安全上の理由で列車の切符を売っていないとの報告あり（Seat61、2026年）。要確認。", [WV("Mandalay"), S61]), None),
 ("thazi", "kalaw", "列車", TRAIN_ST, None),
 ("kalaw", "shwenyaung", "列車", TRAIN_ST, None),
 ("thazi", "shwenyaung", "列車", TRAIN_ST, None),
 ("naba", "katha", "列車", TRAIN_ST, None),
 ("hsipaw", "lashio", "列車", TRAIN_ST, None),
 ("mandalay", "lashio", "列車", TRAIN_ST, None),
 ("bago", "mawlamyine", "バス", tk("バゴー ハイウェイ・バスステーションの窓口", None, None, "買い方の詳しい記載は出典になし。", [WV("Bago (Myanmar)")]), None),
 ("bago", "hpa_an", "バス", tk("バゴー ハイウェイ・バスステーションの窓口", None, None, "買い方の詳しい記載は出典になし。", [WV("Bago (Myanmar)")]), None),
 ("bago", "nyaung_shwe", "バス", tk("バゴー ハイウェイ・バスステーションの窓口", None, None, "買い方の詳しい記載は出典になし。", [WV("Bago (Myanmar)")]), None),
 ("bago", "naypyidaw", "バス", tk("バゴー ハイウェイ・バスステーションの窓口", None, None, "買い方の詳しい記載は出典になし。", [WV("Bago (Myanmar)")]), None),
 ("ye", "mawlamyine", "バス", tk("イェー バスステーションの窓口", None, None, "買い方の詳しい記載は出典になし。", [WV("Ye")]), None),
 ("mawlamyine", "myawaddy", "バス", tk("モーラミャインのバスステーション（マウン通り）、または市内アノックタッミェ通りの切符売り場（古いバスステーション）", "市内の切符売り場で買うと、パアン行きなどはバスステーションまで無料の送迎がある（Wikivoyage Mawlamyine）。", None, "古い情報です。", [WV("Mawlamyine")]), ["stop_mawlamyine_bus"]),
 ("hsipaw", "lashio", "バス", tk("シーポー：ナムトゥ通り（Mr Food の向かい）のバス会社の切符売り場、急行バスはシャン・マーケットの売り場", "前日に買う（ホテルでも無料で手配してくれる）（Wikivoyage Hsipaw）。", True, "古い情報です。", [WV("Hsipaw")]), None),
 ("kalaw", "hsipaw", "バス", tk("カロー中央バス乗り場の近く（シュエナンサン旅行会社など）", "中央バス乗り場の前（または近く）のシュエナンサン旅行会社で切符を聞ける（Wikivoyage Kalaw、2019年）。", None, "古い情報です。", [WV("Kalaw")]), ["stop_kalaw_bus"]),
 ("kalaw", "loikaw", None, tk("カロー中央バス乗り場の近く（シュエナンサン旅行会社など）", None, None, "古い情報です。", [WV("Kalaw")]), ["stop_kalaw_bus"]),
 ("taunggyi", "loikaw", "バス", tk("タウンジーの切符売り場（市場などにあることが多い）", "Wikivoyage Taunggyi：タウンジー行きの急行バスの切符は、市場などにある切符売り場で買える。", None, "古い情報です。", [WV("Taunggyi")]), None),
 ("bagan", "nyaung_shwe", "バス", tk("バガン シュエピィ・ハイウェイ・バスステーションの窓口、またはホテル・旅行会社", None, None, "買い方の詳しい記載は出典になし。", [WV("Bagan")]), ["stop_bagan_shwe_pyi_bus"]),
 ("pyay", "bagan", "バス", tk("ピィ ハイウェイ・バスステーションの窓口", None, None, "買い方の詳しい記載は出典になし。", [WV("Pyay")]), ["stop_pyay_highway_bus"]),
 ("mandalay", "tamu", None, tk("マンダレーのハイウェイ・バスステーション（チャンミャシュエピィ）の窓口", None, None, "買い方の詳しい記載は出典になし。古い情報です。", [WV("Mandalay")]), ["stop_mandalay_kywe_se_kan"]),
 ("yangon", "tamu", None, BUS_YGN_AM, ["stop_yangon_aung_mingalar"]),
 ("yangon", "myawaddy", "バス", BUS_YGN_AM, ["stop_yangon_aung_mingalar"]),
 ("yangon", "loikaw", "飛行機", tk("航空会社、旅行会社、ネット予約", None, None, "買い方の記載は出典になし。", []), None),
 ("yangon", "myeik", "飛行機", tk("航空会社、旅行会社、ネット予約", None, None, "買い方の記載は出典になし。", []), None),
 ("yangon", "dawei", "飛行機", tk("航空会社、旅行会社、ネット予約", None, None, "買い方の記載は出典になし。12Go でも販売あり。", [G12("yangon", "dawei")]), None),
 ("yangon", "kawthaung", "飛行機", tk("航空会社、旅行会社、ネット予約", None, None, "買い方の記載は出典になし。", []), None),
 ("dawei", "myeik", "高速船", tk("船着き場の窓口（詳細は情報未確認）", None, None, "情報未確認。", []), None),
 ("katha", "bhamo", "高速船", tk("船着き場の窓口（詳細は情報未確認）", None, None, "情報未確認。", []), None),
 ("pyay", "bagan", "フェリー", tk("IWTの船着き場の窓口（詳細は情報未確認）", None, None, "情報未確認。", []), None),
 ("mandalay", "katha", "船", tk("マンダレー ゴーウェイン船着き場のIWT窓口（詳細は情報未確認）", None, None, "情報未確認。", []), ["stop_mandalay_gawwein_jetty"]),
]
ticket_filled = []
for f, t, tp, tkv, bs in ticket_fills:
    o = _find(f, t, tp)
    if o is None:
        continue
    cur = o.get("ticket") or {}
    if not cur.get("where_to_buy"):
        o["ticket"] = tkv
        ticket_filled.append(f"{f}->{t}（{o['title']}）")
    if bs:
        for s in bs:
            if s not in o["boarding_stops"]:
                o["boarding_stops"].append(s)

# ---------- 4. デルタの町とチン州 ----------
_geo = _json.load(open("coords_overrides.json"))
new_places = [
 dict(id="bogale", ja="ボガレ", my="ဘိုကလေး", en="Bogale", lat=16.2905973, lng=95.3968502, kind="town", region="エーヤワディ地域", aliases=["ボガレイ"], coord_source="OpenStreetMap Nominatim: place=town 'Bogale'（way 462420052）。Wikipedia 16.2875,95.3978 とほぼ一致", flag="new"),
 dict(id="labutta", ja="ラプッタ", my="လပွတ္တာ", en="Labutta", lat=16.1448288, lng=94.7585970, kind="town", region="エーヤワディ地域", aliases=[], coord_source="OpenStreetMap Nominatim: place=town 'Labutta'（node 263784856）。Wikipedia 16.1467,94.7611 とほぼ一致", flag="new"),
 dict(id="pyapon", ja="ピャポン", my="ဖျာပုံ", en="Pyapon", lat=16.2890879, lng=95.6800743, kind="town", region="エーヤワディ地域", aliases=[], coord_source="OpenStreetMap Nominatim: place=town 'Pyapon'（node 26576231）。Wikipedia 16.2860,95.6658 と近い", flag="new"),
 dict(id="maubin", ja="マウビン", my="မအူပင်", en="Maubin", lat=16.7333330, lng=95.6500000, kind="town", region="エーヤワディ地域", aliases=["マウピン"], coord_source="OpenStreetMap Nominatim: place=town 'Maubin'（node 26576198）。Wikipedia 'Ma-ubin' 16.73,95.65 と一致", flag="new"),
 dict(id="mawlamyinegyun", ja="モーラミャインジュン", my="မော်လမြိုင်ကျွန်း", en="Mawlamyinegyun", lat=16.3833330, lng=95.2666670, kind="town", region="エーヤワディ地域", aliases=[], coord_source="OpenStreetMap Nominatim: place=town 'Mawlamyinegyunn'（ビルマ語で検索、node 26576166）。Wikipedia 16.3833,95.2667 と一致", flag="new"),
 dict(id="hakha", ja="ハッカ", my="ဟားခါး", en="Hakha", lat=22.6427551, lng=93.6096217, kind="town", region="チン州", aliases=["ハカ"], coord_source="OpenStreetMap Nominatim: place=city 'Hakha'（node 3689758728）。Wikipedia 22.6455,93.6050 とほぼ一致", flag="new"),
 dict(id="falam", ja="ファラム", my="ဖလမ်း", en="Falam", lat=22.9139433, lng=93.6790091, kind="town", region="チン州", aliases=[], coord_source="OpenStreetMap Nominatim: place=town 'Falam'（node 26576168）", flag="new"),
 dict(id="mindat", ja="ミンダッ", my="မင်းတပ်", en="Mindat", lat=21.3717570, lng=93.9736540, kind="town", region="チン州", aliases=[], coord_source="OpenStreetMap Nominatim: place=town 'Mindat'（node 4815806920）", flag="new"),
 dict(id="kanpetlet", ja="カンペレッ", my="ကန်ပက်လက်", en="Kanpetlet", lat=21.2, lng=94.01666667, kind="town", region="チン州", aliases=["カンペレット"], coord_source="Wikipedia 'Kanpetlet' の座標", flag="new"),
 dict(id="tedim", ja="ティディム", my="တီးတိန်", en="Tedim", lat=23.3755955, lng=93.6556540, kind="town", region="チン州", aliases=[], coord_source="OpenStreetMap Nominatim: place=town 'Tedim'（node 3690186700）", flag="new"),
]
_ids = {p["id"] for p in places}
for p in new_places:
    if p["id"] not in _ids:
        places.append(p)

TYB_NOTE = "Take Your Backpack は内容があいまいな部分がある旅行サイト。料金はチャットではなく米ドルで書かれている。目安として扱い、現地で確認してください。"
routes.append(route("yangon", "maubin", [
  opt("バス・乗り合いミニバス", [step("ヤンゴン（ラインタヤー・バスステーション周辺）", "マウビン", "バス・乗り合いミニバス", "3〜6米ドル", "3〜4時間", "主に朝と昼過ぎ")],
      fare="3〜6米ドル", time="3〜4時間", departure="ラインタヤー・バスステーション周辺",
      notes=[TYB_NOTE], sources=[TYB("Maubin", "maubin")], vstatus="不明",
      ticket=tk("ラインタヤー・バスステーション周辺の乗り場（詳細は情報未確認）", None, None, None, [TYB("Maubin", "maubin")]),
      stops=["stop_yangon_hlaing_thar_yar"])
], region="エーヤワディ地域"))
routes.append(route("yangon", "pyapon", [
  opt("バス", [step("ヤンゴン", "ピャポン", "バス", None, "4〜6時間")],
      fare=None, time="4〜6時間", notes=["料金・乗り場は出典に書かれていない。", TYB_NOTE], sources=[TYB("Pyapon", "pyapon")], vstatus="不明")
], region="エーヤワディ地域"))
routes.append(route("yangon", "bogale", [
  opt("道路と船（詳細不明）", [step("ヤンゴン", "ボガレ", "道路と船", "片道 およそ10〜20米ドル", "数時間")],
      fare="片道 およそ10〜20米ドル", time="数時間",
      notes=["出典は「道路と船で数時間」とだけ書いていて、乗り換え場所は書かれていない。", "船はヤンゴンやデルタの村と結ぶ主な手段で、およそ3〜8米ドル。多くは早朝に出る。", TYB_NOTE],
      sources=[TYB("Bogale", "bogale")], vstatus="不明",
      ticket=tk("船着き場（ジェッティ）", "船の切符は前日までに船着き場で買う（Take Your Backpack）。", True, None, [TYB("Bogale", "bogale")]))
], region="エーヤワディ地域"))
routes.append(route("yangon", "labutta", [
  opt("長距離バス・ミニバス", [step("ヤンゴン", "ラプッタ", "バス・ミニバス", "およそ8〜15米ドル", "6〜9時間")],
      fare="およそ8〜15米ドル", time="6〜9時間",
      notes=["パテイン経由かどうかは出典に書かれていない。雨季は道や船が遅れることがある。", TYB_NOTE],
      sources=[TYB("Labutta", "labutta")], vstatus="不明",
      ticket=tk("情報未確認", "前日までに切符を買う（Take Your Backpack）。", True, None, [TYB("Labutta", "labutta")]))
], region="エーヤワディ地域"))
routes.append(route("bogale", "mawlamyinegyun", [
  opt("船と道路（詳細不明）", [step("ボガレ", "モーラミャインジュン", "船と道路", None, "日帰りできる程度の長い移動")],
      fare=None, time=None, notes=["出典は「船と道路で行ける長い日帰り」とだけ書いている。料金・時間は不明。", TYB_NOTE],
      sources=[TYB("Bogale", "bogale")], vstatus="不明")
], region="エーヤワディ地域"))

CHIN_NOTE = "Wikivoyage「Western Myanmar」：2024年半ば時点で、チン州とラカイン州の大部分は武装勢力の支配下にあり、観光客は立ち入るべきでないとされている。"
CHIN_BUS_NOTE = "バス会社と時刻は政府観光サイト「Travel Chin State」による。日付がなく古い情報の可能性が高い。料金は載っていない。"
def chin_opt(title, f, t, company, dep=None, arr=None, extra=None):
    tm = None
    notes = [f"バス会社：{company}。", CHIN_BUS_NOTE, CHIN_NOTE]
    if dep: notes.append(f"時刻表の記載：{f} 発 {dep}" + (f"、{t} 着 {arr}" if arr else ""))
    if extra: notes.append(extra)
    return opt(title, [step(f, t, "バス")], fare=None, time=None, notes=notes, sources=[CHIN_BUS, WV_WEST], vstatus="運休/危険",
               caution="チン州は戦闘が続いている地域です。行く前に最新の安全情報を必ず確認してください。",
               ticket=tk("バス会社の窓口（電話番号は Travel Chin State に記載）", None, None, "情報未確認。", [CHIN_BUS]))
routes.append(route("yangon", "hakha", [chin_opt("長距離バス", "ヤンゴン", "ハッカ", "High Class Express、Hakha Mann Express", "ヤンゴン発 10:00（High Class）", "ハッカ着 6:00")], region="チン州"))
routes.append(route("mandalay", "hakha", [chin_opt("長距離バス", "マンダレー", "ハッカ", "Hakha Man Express、Shwe Lwin Pyin Express、Taung Zalat Express、Kyaw Zayya Express、Aye Chian Express")], region="チン州"))
routes.append(route("kalay", "hakha", [chin_opt("バス", "カレー", "ハッカ", "Shwe Lwin Pyin Express、Kyaw Zayya Express、Golden Lion Express、Taung Zalat Express など", extra="Eleven Media（2026-10-02）：カレー〜ファラム〜ハッカ道路は土砂崩れのあと修復され、通行が再開した（道路の情報で、バスの運行確認ではない）。")], region="チン州"))
routes.append(route("kalay", "falam", [chin_opt("バス", "カレー", "ファラム", "Falam Thar Express、Golden Lion Express、Faizong Express")], region="チン州"))
routes.append(route("kalay", "tedim", [chin_opt("バス", "カレー", "ティディム", "Golden Lion Express、Kar Taw Mee Express、Shwe Thazin Express など")], region="チン州"))
routes.append(route("hakha", "mindat", [chin_opt("バス", "ハッカ", "ミンダッ", "Yaw Htate Tan Express、Pyit Taing Taung Express、Yaw Shwe Pyi Express", "ハッカ発 8:00〜8:30", "ミンダッ着 6:00")], region="チン州"))
routes.append(route("mandalay", "mindat", [chin_opt("バス", "マンダレー", "ミンダッ", "Kyar Min Express、Pyit Taing Taung Express、Yaw Shwe Pyi Express")], region="チン州"))
routes.append(route("yangon", "kanpetlet", [chin_opt("長距離バス", "ヤンゴン", "カンペレッ", "Mandalar Min Express")], region="チン州"))
routes.append(route("mandalay", "kanpetlet", [chin_opt("バス", "マンダレー", "カンペレッ", "Taw Win Tha Zin Express、Shwe Yaw Mann Express", "マンダレー発 8:30 PM（Shwe Yaw Man）", "カンペレッ着 5:00 AM")], region="チン州"))
# カレー〜ハッカの道路情報を出典に追加
for r in routes:
    if r["from"] == "kalay" and r["to"] == "hakha":
        r["options"][0]["sources"].append(EL_CHIN_ROAD)

out["verification_log"] = verification_log
out["meta"]["t2_note"] = "2026-12-29 T-2 で、緯度経度、X・報道での確認、切符の買い方、デルタとチン州のルートを追加。"
