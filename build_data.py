# -*- coding: utf-8 -*-
import json

CHECKED = "2026-12-29"

SRC = {
 "wv_ngwe": ("Wikivoyage「Ngwe Saung」", "https://en.wikivoyage.org/wiki/Ngwe_Saung"),
 "guchi_ngwe": ("ぐちをぐろーぶ「ヤンゴンからグエサウン・ビーチへの行き方」（2019年、2022年更新）", "https://guchiwo-globe.com/myanmar/myanmar-yangon-ngwesaung-access/"),
 "12go_ngwe": ("12Go「Yangon to Ngwe Saung」", "https://12go.asia/en/travel/yangon/ngwe-saung"),
 "mt_ngwe": ("Myanmar Travels「Ngwe Saung Travel Guide」", "https://myanmar-travels.com/ngwesaung/"),
 "wv_chaung": ("Wikivoyage「Chaung Tha」", "https://en.wikivoyage.org/wiki/Chaung_Tha"),
 "wv_pathein": ("Wikivoyage「Pathein」", "https://en.wikivoyage.org/wiki/Pathein"),
 "guchi_pathein": ("ぐちをぐろーぶ「ヤンゴンからパテインまでの行き方」", "https://guchiwo-globe.com/myanmar/yangon-pathein-access/"),
 "wv_ngapali": ("Wikivoyage「Ngapali」", "https://en.wikivoyage.org/wiki/Ngapali"),
 "wv_thandwe": ("Wikivoyage「Thandwe」", "https://en.wikivoyage.org/wiki/Thandwe"),
 "wv_kalaw": ("Wikivoyage「Kalaw」", "https://en.wikivoyage.org/wiki/Kalaw"),
 "wv_inle": ("Wikivoyage「Inle Lake」", "https://en.wikivoyage.org/wiki/Inle_Lake"),
 "guchi_inle": ("ぐちをぐろーぶ「ヤンゴンからインレー湖までの行き方」", "https://guchiwo-globe.com/myanmar/myanmar-yangon-inle-access/"),
 "wv_hpaan": ("Wikivoyage「Hpa-an」", "https://en.wikivoyage.org/wiki/Hpa-an"),
 "guchi_hpaan": ("ぐちをぐろーぶ「ヤンゴンからパアンへの行き方」", "https://guchiwo-globe.com/myanmar/yangon-hpaan-access/"),
 "wv_mawlamyine": ("Wikivoyage「Mawlamyine」", "https://en.wikivoyage.org/wiki/Mawlamyine"),
 "guchi_mawlamyine": ("ぐちをぐろーぶ「ヤンゴンからモーラミャインへの行き方」", "https://guchiwo-globe.com/myanmar/yangon-mawlamyine-access/"),
 "wv_kyaiktiyo": ("Wikivoyage「Kyaiktiyo」", "https://en.wikivoyage.org/wiki/Kyaiktiyo"),
 "guchi_kyaiktiyo": ("ぐちをぐろーぶ「ヤンゴンからチャイティーヨーへの行き方」", "https://guchiwo-globe.com/myanmar/yangon-kyaiktiyo-access/"),
 "wv_pyay": ("Wikivoyage「Pyay」", "https://en.wikivoyage.org/wiki/Pyay"),
 "wv_bago": ("Wikivoyage「Bago (Myanmar)」", "https://en.wikivoyage.org/wiki/Bago_(Myanmar)"),
 "wv_hsipaw": ("Wikivoyage「Hsipaw」", "https://en.wikivoyage.org/wiki/Hsipaw"),
 "wv_pul": ("Wikivoyage「Pyin U Lwin」", "https://en.wikivoyage.org/wiki/Pyin_U_Lwin"),
 "wv_mrauku": ("Wikivoyage「Mrauk U」", "https://en.wikivoyage.org/wiki/Mrauk_U"),
 "wv_mandalay": ("Wikivoyage「Mandalay」", "https://en.wikivoyage.org/wiki/Mandalay"),
 "guchi_mandalay": ("ぐちをぐろーぶ「ヤンゴンからマンダレーへの行き方」", "https://guchiwo-globe.com/myanmar/yangon-mandalay-access/"),
 "wv_npt": ("Wikivoyage「Naypyidaw」", "https://en.wikivoyage.org/wiki/Naypyidaw"),
 "wv_bagan": ("Wikivoyage「Bagan」", "https://en.wikivoyage.org/wiki/Bagan"),
 "guchi_bagan": ("ぐちをぐろーぶ「ヤンゴンからバガンへの行き方」", "https://guchiwo-globe.com/myanmar/yangon-bagan-access/"),
 "guchi_mdy_bagan": ("ぐちをぐろーぶ「マンダレーからバガンへの行き方」", "https://guchiwo-globe.com/myanmar/mandalay-bagan-access/"),
 "lt_bagan": ("ライトラ「ヤンゴンからバガンへの行き方」", "https://life-traveller.com/going-to-bagan-from-yangon"),
 "wv_taunggyi": ("Wikivoyage「Taunggyi」", "https://en.wikivoyage.org/wiki/Taunggyi"),
 "wv_monywa": ("Wikivoyage「Monywa」", "https://en.wikivoyage.org/wiki/Monywa"),
 "wv_loikaw": ("Wikivoyage「Loikaw」", "https://en.wikivoyage.org/wiki/Loikaw"),
 "wv_dawei": ("Wikivoyage「Dawei」", "https://en.wikivoyage.org/wiki/Dawei"),
 "wv_myeik": ("Wikivoyage「Myeik」", "https://en.wikivoyage.org/wiki/Myeik"),
 "wv_kawthaung": ("Wikivoyage「Kawthaung」", "https://en.wikivoyage.org/wiki/Kawthaung"),
 "wv_sittwe": ("Wikivoyage「Sittwe」", "https://en.wikivoyage.org/wiki/Sittwe"),
 "wv_twante": ("Wikivoyage「Twante」", "https://en.wikivoyage.org/wiki/Twante"),
 "wv_thanlyin": ("Wikivoyage「Thanlyin」", "https://en.wikivoyage.org/wiki/Thanlyin"),
 "wv_kyaukme": ("Wikivoyage「Kyaukme」", "https://en.wikivoyage.org/wiki/Kyaukme"),
 "wv_kyaikkami": ("Wikivoyage「Kyaikkami」", "https://en.wikivoyage.org/wiki/Kyaikkami"),
 "wv_myawaddy": ("Wikivoyage「Myawaddy」", "https://en.wikivoyage.org/wiki/Myawaddy"),
 "wv_ye": ("Wikivoyage「Ye」", "https://en.wikivoyage.org/wiki/Ye"),
 "wv_taungoo": ("Wikivoyage「Taungoo」", "https://en.wikivoyage.org/wiki/Taungoo"),
 "wv_lashio": ("Wikivoyage「Lashio」", "https://en.wikivoyage.org/wiki/Lashio"),
 "wv_bhamo": ("Wikivoyage「Bhamo」", "https://en.wikivoyage.org/wiki/Bhamo"),
 "wv_popa": ("Wikivoyage「Mount Popa」", "https://en.wikivoyage.org/wiki/Mount_Popa"),
 "wv_taungup": ("Wikivoyage「Taungup」", "https://en.wikivoyage.org/wiki/Taungup"),
 "wv_tbz": ("Wikivoyage「Thanbyuzayat」", "https://en.wikivoyage.org/wiki/Thanbyuzayat"),
 "seat61": ("The Man in Seat 61「Train travel in Myanmar」（2024年1月更新、コロナ前の情報と明記）", "https://www.seat61.com/Burma.htm"),
 "mofa": ("外務省 海外安全情報「ミャンマーの危険情報」（2026年12月24日）", "https://www.anzen.mofa.go.jp/m/mbhazardinfo1_018.html"),
}

def S(*keys):
    return [{"name": SRC[k][0], "url": SRC[k][1]} for k in keys]

# ---------- places ----------
# kind: city / town / village / beach / sight
P = []
def place(id, ja, my, en, lat, lng, kind, region, aliases=None, caution=None, note=None):
    d = {"id": id, "ja": ja, "my": my, "en": en, "lat": lat, "lng": lng, "kind": kind, "region": region,
         "aliases": aliases or []}
    if caution: d["caution"] = caution
    if note: d["note"] = note
    P.append(d)

RAKHINE_L3 = "外務省の危険情報（2026年12月24日）で、ラカイン州のこの地域はレベル3「渡航は止めてください（渡航中止勧告）」です。"
place("yangon", "ヤンゴン", "ရန်ကုန်", "Yangon", 16.7967, 96.1610, "city", "ヤンゴン地域", ["Yangon","Rangoon","らんごん"])
place("mandalay", "マンダレー", "မန္တလေး", "Mandalay", 21.9747, 96.0836, "city", "マンダレー地域")
place("naypyidaw", "ネピドー", "နေပြည်တော်", "Naypyidaw", 19.7633, 96.0785, "city", "ネピドー連邦領", ["ネピドー","ネーピードー","Nay Pyi Taw"])
place("bagan", "バガン（ニャウンウー）", "ပုဂံ", "Bagan / Nyaung U", 21.1700, 94.8600, "sight", "マンダレー地域", ["ニャウンウー","Nyaung U","Bagan"])
place("ngwe_saung", "グエサウンビーチ", "ငွေဆောင်", "Ngwe Saung", 16.8563, 94.3981, "beach", "エーヤワディ地域", ["グエサン","グエサウン","Ngwesaung","Ngwe Saung Beach"])
place("chaung_tha", "チャウタービーチ", "ချောင်းသာ", "Chaung Tha", 16.9644, 94.4473, "beach", "エーヤワディ地域", ["チャウター","チャウンター","Chaungtha","Chaung Thar"])
place("pathein", "パテイン", "ပုသိမ်", "Pathein", 16.7833, 94.7333, "city", "エーヤワディ地域", ["バセイン","Bassein"])
place("ngapali", "ンガパリビーチ", "ငပလီ", "Ngapali", 18.4300, 94.3200, "beach", "ラカイン州", ["ンガパリ","Ngapali Beach"], caution=RAKHINE_L3 + " Wikivoyageは、2024年半ばにアラカン軍がこの地域を制圧し、内戦の間は立ち入るべきでないとしています。")
place("thandwe", "タンドウェ", "သံတွဲ", "Thandwe", 18.4664, 94.3669, "town", "ラカイン州", ["サンドウェー","Sandoway"], caution=RAKHINE_L3 + " Wikivoyageは、2024年半ばにアラカン軍がこの町を制圧したとしています。")
place("kalaw", "カロー", "ကလော", "Kalaw", 20.6357, 96.5669, "town", "シャン州")
place("nyaung_shwe", "ニャウンシュエ（インレー湖）", "ညောင်ရွှေ", "Nyaung Shwe / Inle Lake", 20.6600, 96.9340, "town", "シャン州", ["インレー","インレー湖","Inle","Nyaungshwe"])
place("hpa_an", "パアン", "ဘားအံ", "Hpa-An", 16.8903, 97.6363, "city", "カイン（カレン）州", ["パアン","Hpa An","Pa-an"])
place("mawlamyine", "モーラミャイン", "မော်လမြိုင်", "Mawlamyine", 16.4908, 97.6285, "city", "モン州", ["モールメイン","Moulmein"])
place("kyaiktiyo", "チャイティーヨー（ゴールデンロック）", "ကျိုက်ထီးရိုး", "Kyaiktiyo / Golden Rock", 17.4836, 97.0980, "sight", "モン州", ["ゴールデンロック","Golden Rock","チャイティーヨー"])
place("kinpun", "キンプン（ゴールデンロックのふもと）", "ကင်ပွန်းစခန်း", "Kinpun", 17.3997, 97.0791, "village", "モン州", ["キンポン"])
place("kyaikto", "チャイトー", "ကျိုက်ထို", "Kyaikto", 17.3092, 97.0097, "town", "モン州")
place("pyay", "ピィ", "ပြည်", "Pyay", 18.8167, 95.2167, "city", "バゴー地域", ["プローム","Prome","ピー"])
place("bago", "バゴー", "ပဲခူး", "Bago", 17.3350, 96.4810, "city", "バゴー地域", ["ペグー","Pegu"])
place("hsipaw", "シーポー", "သီပေါ", "Hsipaw", 22.6197, 97.2993, "town", "シャン州", ["ティーボー","Hsipaw"], caution="Wikivoyageによると、2025年8月の戦闘でゴテック鉄橋が壊れ、ピンウールィンより北への列車は止まっています。")
place("pyin_oo_lwin", "ピンウールィン", "ပြင်ဦးလွင်", "Pyin Oo Lwin", 22.0331, 96.4667, "town", "マンダレー地域", ["メイミョー","Maymyo","ピンウーリン"])
place("mrauk_u", "ミャウー", "မြောက်ဦး", "Mrauk U", 20.5901, 93.1916, "sight", "ラカイン州", ["ミャウーウー","Mrauk-U"], caution=RAKHINE_L3)
place("taunggyi", "タウンジー", "တောင်ကြီး", "Taunggyi", 20.7870, 97.0387, "city", "シャン州")
place("monywa", "モンユワ", "မုံရွာ", "Monywa", 22.1182, 95.1325, "city", "ザガイン地域")
place("loikaw", "ロイコー", "လွိုင်ကော်", "Loikaw", 19.6742, 97.2094, "town", "カヤー州")
place("dawei", "ダウェイ", "ထားဝယ်", "Dawei", 14.0797, 98.1990, "city", "タニンダーリ地域", ["タボイ","Tavoy"])
place("myeik", "ミェイク", "မြိတ်", "Myeik", 12.4320, 98.5956, "city", "タニンダーリ地域", ["メルギー","Mergui"])
place("kawthaung", "コータウン", "ကော့သောင်း", "Kawthaung", 9.9833, 98.5512, "town", "タニンダーリ地域", ["ビクトリアポイント"], caution="Wikivoyageによると、内戦のため陸路の移動手段の多くが使えなくなっています。")
place("sittwe", "シットウェ", "စစ်တွေ", "Sittwe", 20.1392, 92.8971, "city", "ラカイン州", caution="Wikivoyageは「内戦のため立ち入り禁止」としています。外務省（2026年12月24日）では、シットウェ地区は市街地を除きレベル3です。")
place("myitkyina", "ミッチーナー", "မြစ်ကြီးနား", "Myitkyina", 25.3833, 97.4000, "city", "カチン州")
place("twante", "トゥワンテ", "တွံတေး", "Twante", 16.7167, 95.9333, "town", "ヤンゴン地域")
place("dalah", "ダラ", "ဒလ", "Dalah / Dala", 16.7575, 96.1525, "town", "ヤンゴン地域", ["ダラ","Dala"])
place("thanlyin", "タンリン", "သန်လျင်", "Thanlyin", 16.7648, 96.2509, "town", "ヤンゴン地域", ["シリアム","Syriam"])
place("kyaukme", "チャウメ", "ကျောက်မဲ", "Kyaukme", 22.5400, 97.0300, "town", "シャン州")
place("kyaikkami", "チャイカミ", "ကျိုက္ခမီ", "Kyaikkami", 16.0793, 97.5705, "village", "モン州", ["アムハースト","Amherst"])
place("thanbyuzayat", "タンビューザヤ", "သံဖြူဇရပ်", "Thanbyuzayat", 15.9691, 97.7278, "town", "モン州")
place("myawaddy", "ミヤワディ", "မြဝတီ", "Myawaddy", 16.6872, 98.5071, "town", "カイン（カレン）州", caution="外務省の危険情報（2026年12月24日）で、カレン州ミヤワディ地区はレベル3「渡航は止めてください（渡航中止勧告）」です。")
place("ye", "イェー", "ရေး", "Ye", 15.2470, 97.8550, "town", "モン州")
place("taungoo", "タウンングー", "တောင်ငူ", "Taungoo", 18.9402, 96.4333, "town", "バゴー地域", ["タウングー"])
place("lashio", "ラシオ", "လားရှိုး", "Lashio", 22.9419, 97.7452, "city", "シャン州")
place("bhamo", "バモー", "ဗန်းမော်", "Bhamo", 24.2586, 97.2284, "town", "カチン州")
place("mount_popa", "ポッパ山", "ပုပ္ပါးတောင်", "Mount Popa", 20.9200, 95.2533, "sight", "マンダレー地域", ["ポッパ","Popa"])
place("kyaukpadaung", "チャウパダウン", "ကျောက်ပန်းတောင်း", "Kyaukpadaung", 20.8295, 95.2805, "town", "マンダレー地域")
place("taungup", "タングー", "တောင်ကုတ်", "Taungup", 18.8548, 94.2388, "town", "ラカイン州", ["タウンゴック","Taunggok"], caution=RAKHINE_L3)
place("ngathaingchaung", "ガティンジャン", "ငသိုင်းချောင်း", "Ngathaingchaung", 17.3937, 95.0691, "town", "エーヤワディ地域")
place("magway", "マグウェ", "မကွေး", "Magway", 20.1500, 94.9300, "city", "マグウェ地域")
place("heho", "ヘーホー", "ဟဲဟိုး", "Heho", 20.7215, 96.8270, "town", "シャン州")
place("hinthada", "ヒンタダ", "ဟင်္သာတ", "Hinthada", 17.6457, 95.4610, "town", "エーヤワディ地域", ["ヘンザダ"])
place("thaton", "タトン", "သထုံ", "Thaton", 16.9137, 97.3690, "town", "モン州")
place("mingun", "ミングォン", "မင်းကွန်း", "Mingun", 22.0418, 96.0188, "village", "ザガイン地域", ["ミングン"])
place("amarapura", "アマラプラ", "အမရပူရ", "Amarapura", 21.9031, 96.0495, "town", "マンダレー地域")
place("sagaing", "ザガイン", "စစ်ကိုင်း", "Sagaing", 21.8800, 95.9800, "town", "ザガイン地域", ["サガイン"])
place("maubin", "マウビン", "မအူပင်", "Maubin", 16.7300, 95.6500, "town", "エーヤワディ地域")
place("bogale", "ボガレ", "ဘိုကလေး", "Bogale", 16.2906, 95.3969, "town", "エーヤワディ地域")
place("labutta", "ラプッタ", "လပွတ္တာ", "Labutta", 16.1448, 94.7586, "town", "エーヤワディ地域")
place("pyapon", "ピャポン", "ဖျာပုံ", "Pyapon", 16.2891, 95.6801, "town", "エーヤワディ地域")
place("setse", "セッセービーチ", "ဆိပ်သာ", "Setse", 15.9505, 97.6180, "beach", "モン州")
place("kyaikhtiyo_placeholder", "", "", "", 0, 0, "town", "")
P[:] = [p for p in P if p["id"] != "kyaikhtiyo_placeholder"]

# ---------- routes ----------
R = []
def step(frm, to, mode, fare=None, time=None, note=None, depart=None):
    d = {"from": frm, "to": to, "mode": mode}
    if fare: d["fare"] = fare
    if time: d["time"] = time
    if depart: d["depart"] = depart
    if note: d["note"] = note
    return d

def route(frm, to, options, both=False):
    R.append({"from": frm, "to": to, "both": both, "options": options})

def opt(title, steps, fare=None, time=None, departure=None, notes=None, caution=None, sources=(), status="目安"):
    return {"title": title, "steps": steps, "fare": fare, "time": time, "departure": departure,
            "notes": notes or [], "caution": caution, "sources": S(*sources), "status": status, "checked": CHECKED}

TRAIN_CAUTION = "Seat61（2024年更新）によると、治安上の理由で外国人には列車の切符が売られていないとの報告があります。運行状況は現地で確認してください。"
OLD = "古い情報です（出典の記事は数年前のもの）。今の料金・時刻とは違う可能性があります。"

# ===== グエサウン =====
route("yangon", "ngwe_saung", [
  opt("直通バス（乗り換えなし）",
      [step("ヤンゴン", "グエサウンビーチ", "バス（直通）", "10,000〜12,000チャット", "6〜7時間",
            "朝8:30発・10:00発などの便。途中30分ほどの休憩が1回。", "ヤンゴン中央駅前（アウンサン・スタジアム前）")],
      fare="10,000〜12,000チャット", time="6〜7時間", departure="ヤンゴン中央駅前（アウンサン・スタジアム前）。バス会社 Shwe Pyin Lwin、Shwe Chaung Thar など",
      notes=["直通バスは1日数本と少なめです。",
             "Wikivoyageでは、ダゴン・エーヤー・ハイウェイ・バスステーション発のバスで7,000〜12,000チャット、5〜6時間（昼休み・故障を含む）とされています。ハイシーズンには夜行バス（21:00発、夜中3時ごろ着）もあります。",
             "Myanmar Travels では、ホテルで手配するバスが片道50,000チャットと紹介されています（ホテル送迎つきの可能性あり）。",
             "12Go では、JJ Express のバスが約7時間、約22,201チャット（10.57米ドル）と表示されています。",
             "グエサウンには大きなバスターミナルがなく、町の中心あたりで降ります。ホテルまでは徒歩かバイクタクシー。",
             OLD],
      sources=["guchi_ngwe","wv_ngwe","mt_ngwe","12go_ngwe"]),
  opt("パテインで乗り換える（本数が多め）",
      [step("ヤンゴン", "パテイン", "バス", "約6,000チャット", "約5時間",
            "6:30〜14:00ごろまで毎時1本ほど。ヤンゴンの長距離バス乗り場は方面で違い、パテイン行きはダゴン・エーヤー発です。", "ダゴン・エーヤー・ハイウェイ・バスステーション"),
       step("パテイン", "グエサウンビーチ", "ミニバス・乗り合いピックアップ", "約4,000チャット", "約1時間30分",
            "ヤンゴンからの長距離バスは町の中心から離れたハイウェイ・バスターミナルに着きます。グエサウン行きはパテイン川沿いのミニバス乗り場から出るので、タクシー・バイクタクシーなどで移動が必要です。")],
      fare="合計 約10,000チャット（6,000＋4,000）", time="乗り換え時間を除いて約6時間30分", departure="ダゴン・エーヤー・ハイウェイ・バスステーション（ヤンゴン北西部）",
      notes=["Wikivoyageでは、ヤンゴン→パテインのバスは約5時間・約3,700チャット、パテイン→グエサウンはバスや小型ピックアップで1.5時間・約4,000チャットとされています。",
             "パテインからは、シュエモードー・パゴダ近くの市内バス乗り場から「Beach Express」と書かれた緑のトヨタが9:00と13:00ごろ出る、という情報もあります（Wikivoyage）。",
             "パテインからグエサウンへの自家用タクシーは約30,000チャット（Wikivoyage）。",
             OLD],
      sources=["guchi_ngwe","wv_pathein","wv_ngwe"]),
], both=False)

route("pathein", "ngwe_saung", [
  opt("ミニバス・乗り合いピックアップ",
      [step("パテイン", "グエサウンビーチ", "ミニバス・乗り合いピックアップ", "約3,500〜4,000チャット", "約1時間30分")],
      fare="約3,500〜4,000チャット", time="約1時間30分", departure="パテイン川沿いのミニバス乗り場（シュエモードー・パゴダ近くの市内バス乗り場）",
      notes=["自家用タクシーは約30,000チャット（Wikivoyage）。", OLD],
      sources=["wv_pathein","wv_ngwe","guchi_ngwe"])
], both=True)

# ===== チャウター =====
route("yangon", "chaung_tha", [
  opt("直通バス",
      [step("ヤンゴン", "チャウタービーチ", "バス（直通）", "約8,000チャット", "5〜6時間",
            "夜明けごろ出発。最後の2時間ほどは道がとても悪いです。", "ダゴン・エーヤー・ハイウェイ・バスステーション")],
      fare="約8,000チャット", time="5〜6時間", departure="ダゴン・エーヤー・ハイウェイ・バスステーション",
      notes=["市内中心部からバス乗り場まで1時間ほど余分に見ておくと安心です。", OLD],
      sources=["wv_chaung"]),
  opt("パテインで乗り換える",
      [step("ヤンゴン", "パテイン", "バス", "3,700〜8,000チャット", "3〜4時間", None, "ダゴン・エーヤー・ハイウェイ・バスステーション"),
       step("パテイン", "チャウタービーチ", "ローカルバス・乗り合いピックアップ", None, "約2時間",
            "シュエモードー・パゴダ近くの市内バス乗り場から。定期便の最終は16:00。それ以降はタクシーで約30,000〜50,000チャット。")],
      fare="ヤンゴン→パテイン 3,700〜8,000チャット ＋ パテイン→チャウター（料金は情報未確認）", time="乗り換え時間を除いて約5〜6時間",
      departure="ダゴン・エーヤー・ハイウェイ・バスステーション",
      notes=["パテイン→チャウターの料金は出典に書かれていないため「情報未確認」です。", OLD],
      sources=["wv_chaung"]),
], both=False)

route("pathein", "chaung_tha", [
  opt("ローカルバス・乗り合いピックアップ",
      [step("パテイン", "チャウタービーチ", "ローカルバス・乗り合いピックアップ", None, "約2時間", "定期便の最終は16:00。")],
      fare=None, time="約2時間", departure="シュエモードー・パゴダ近くの市内バス乗り場",
      notes=["料金は出典に書かれていないため情報未確認です。"], sources=["wv_chaung"])
], both=False)

route("ngwe_saung", "chaung_tha", [
  opt("海岸沿いのバイクタクシー",
      [step("グエサウンビーチ", "チャウタービーチ", "バイクタクシー", "片道 約8,000〜13,000チャット", "45分〜4時間（情報により差が大きい）", "川を2回以上渡ります。")],
      fare="片道 約8,000〜13,000チャット", time="45分〜4時間（情報により差が大きい）",
      notes=["所要時間は情報によって大きく違うので、乗る前に確認してください。"], sources=["wv_ngwe","wv_chaung"])
], both=True)

# ===== パテイン =====
route("yangon", "pathein", [
  opt("バス",
      [step("ヤンゴン", "パテイン", "バス", "約6,000チャット", "約5時間", "6:30〜14:00ごろまで毎時1本ほど。", "ダゴン・エーヤー・ハイウェイ・バスステーション")],
      fare="約6,000チャット", time="約5時間", departure="ダゴン・エーヤー・ハイウェイ・バスステーション（ヤンゴン北西部）",
      notes=["Wikivoyageでは約5時間・約3,700チャット（お茶休憩30分を含む）。",
             "ヤンゴン中心部からバス乗り場まではタクシーか路線バスで40〜60分ほど。",
             "ヤンゴンからのフェリーは、道路が良くなったため今は運航していないそうです（Wikivoyage）。", OLD],
      sources=["guchi_pathein","wv_pathein"])
], both=False)

route("pyay", "pathein", [
  opt("バス", [step("ピィ", "パテイン", "バス", "6,000〜10,000チャット", "約10時間", "朝6:30発")],
      fare="6,000〜10,000チャット", time="約10時間", notes=[OLD], sources=["wv_pathein","wv_pyay"])
], both=True)

# ===== バゴー =====
route("yangon", "bago", [
  opt("バス", [step("ヤンゴン", "バゴー", "バス", "約3,000チャット", "約2時間", "7:00から毎時1本ほど。", "アウンミンガラー・バスステーション、またはスーレーパゴダ通りとストランド通りの角")],
      fare="約3,000チャット", time="約2時間", departure="アウンミンガラー・バスステーション ほか",
      notes=["安い方法：市内バス51番で空港近くのソーボーヂーゴン・バス乗り場へ行き、そこからバゴー行きのバス（1〜2時間、1,000チャット）。", OLD],
      sources=["wv_bago"]),
  opt("列車", [step("ヤンゴン", "バゴー", "列車", "アッパー 1,150チャット／オーディナリー 600チャット", "約2時間", "ヤンゴン中央駅発 6:00、8:00、11:00、15:00、17:00、20:30", "ヤンゴン中央駅")],
      fare="アッパー 1,150チャット／オーディナリー 600チャット", time="約2時間", departure="ヤンゴン中央駅（市内中心部）",
      notes=["列車は市内中心部の駅から乗れるので、郊外のバス乗り場まで行かなくて済みます。", OLD],
      caution=TRAIN_CAUTION, sources=["wv_bago","seat61"]),
], both=False)

# ===== チャイティーヨー =====
route("yangon", "kyaiktiyo", [
  opt("バス（キンプンまで）＋トラック",
      [step("ヤンゴン", "キンプン", "バス", "片道 8,000チャット", "4時間〜4時間30分", "日帰りなら朝7時ごろまでの便に乗らないと帰りが大変です。", "アウンミンガラー・ハイウェイ・バスステーション"),
       step("キンプン", "チャイティーヨー（山頂）", "トラック（荷台に相乗り）", "荷台 片道2,500チャット／前の席 3,000チャット", "40〜50分")],
      fare="バス 8,000チャット ＋ トラック 2,500〜3,000チャット", time="約5時間", departure="アウンミンガラー・ハイウェイ・バスステーション",
      notes=["Wikivoyageでは、ヤンゴン→キンプンのバスは約4.5時間・7,000チャット（早朝から14:30ごろまで）。",
             "チャイトーで降ろされた場合、キンプンまでは乗り合いピックアップ（500チャット）があります。", OLD],
      sources=["guchi_kyaiktiyo","wv_kyaiktiyo"]),
  opt("列車（チャイトー駅まで）＋ピックアップ＋トラック",
      [step("ヤンゴン", "チャイトー駅", "列車", "アッパー 2,400チャット／オーディナリー 1,200チャット", "約4〜5時間", "ヤンゴン発 7:15、18:25、20:00", "ヤンゴン中央駅"),
       step("チャイトー駅", "キンプン", "乗り合いピックアップ", "500チャット", None, "約20分おき。駅からキンプンまで約10km。"),
       step("キンプン", "チャイティーヨー（山頂）", "トラック（荷台に相乗り）", "荷台 片道2,500チャット／前の席 3,000チャット", "40〜50分")],
      fare="列車 1,200〜2,400チャット ＋ ピックアップ 500チャット ＋ トラック 2,500〜3,000チャット", time="約5〜6時間", departure="ヤンゴン中央駅",
      notes=["日帰りには向かず、現地に泊まる人向けです（ぐちをぐろーぶ）。", OLD],
      caution=TRAIN_CAUTION, sources=["guchi_kyaiktiyo","wv_kyaiktiyo"]),
], both=False)

route("yangon", "kinpun", [
  opt("バス", [step("ヤンゴン", "キンプン", "バス", "片道 8,000チャット", "4時間〜4時間30分", None, "アウンミンガラー・ハイウェイ・バスステーション")],
      fare="片道 8,000チャット", time="4時間〜4時間30分", departure="アウンミンガラー・ハイウェイ・バスステーション", notes=[OLD], sources=["guchi_kyaiktiyo"])
], both=False)

route("bago", "kyaiktiyo", [
  opt("バス", [step("バゴー", "キンプン", "バス", "4,000〜5,000チャット", "約2〜3時間")],
      fare="4,000〜5,000チャット", time="約2〜3時間", notes=[OLD], sources=["wv_kyaiktiyo","wv_bago"])
], both=True)

# ===== パアン =====
route("yangon", "hpa_an", [
  opt("バス", [step("ヤンゴン", "パアン", "バス", "最安 5,000チャットから（VIPは12,000〜15,000チャット）", "7〜8時間", None, "アウンミンガラー・ハイウェイ・バスステーション")],
      fare="最安 5,000チャットから（VIPは12,000〜15,000チャット）", time="7〜8時間", departure="アウンミンガラー・ハイウェイ・バスステーション",
      notes=["Wikivoyageでは約6時間・約5,000チャット、30〜60分おき。出典によって所要時間が違います。",
             "市内中心部からバス乗り場までは約45分（夕方の渋滞時は1時間30分ほど）。", OLD],
      sources=["guchi_hpaan","wv_hpaan"])
], both=False)

route("mawlamyine", "hpa_an", [
  opt("バス", [step("モーラミャイン", "パアン", "バス（エアコンなし）", "約1,000〜1,200チャット", "約2時間")],
      fare="約1,000〜1,200チャット", time="約2時間", notes=[OLD], sources=["wv_hpaan","wv_mawlamyine"]),
  opt("船（川を上る景色がきれい）", [step("モーラミャイン", "パアン", "船", "相乗り 1人10,000チャット／貸し切り 70,000チャット", "約3〜4時間", "8:00〜8:30ごろ出航")],
      fare="相乗り 1人10,000チャット／貸し切り 70,000チャット", time="約3〜4時間",
      notes=["乾季は2時間ほど、途中で村に寄ると5時間ほどかかることもあります（2019年2月時点）。", OLD], sources=["wv_hpaan","wv_mawlamyine"]),
], both=True)

route("hpa_an", "kyaiktiyo", [
  opt("バス", [step("パアン", "チャイトー", "バス（エアコンあり）", "5,000〜7,000チャット", "約2時間30分〜3時間", "6:00〜10:00は約30分おき")],
      fare="5,000〜7,000チャット", time="約2時間30分〜3時間", notes=[OLD], sources=["wv_hpaan","wv_kyaiktiyo"])
], both=True)

# ===== モーラミャイン =====
route("yangon", "mawlamyine", [
  opt("バス", [step("ヤンゴン", "モーラミャイン", "バス", "6,000〜12,000チャット", "約6時間", None, "アウンミンガラー・ハイウェイ・バスステーション")],
      fare="6,000〜12,000チャット", time="約6時間", departure="アウンミンガラー・ハイウェイ・バスステーション",
      notes=["Wikivoyageでは7:30〜21:00に1日数本、約5時間30分〜7時間、約6,000〜8,000チャット。",
             "到着はモーラミャイン・ハイウェイ・バスステーション。川沿いの市街地までタクシー約3,000チャット、バイクタクシー約1,000チャット。", OLD],
      sources=["guchi_mawlamyine","wv_mawlamyine"]),
  opt("列車", [step("ヤンゴン", "モーラミャイン", "列車", "オーディナリー 2,150チャット／アッパー 4,250〜5,500チャット", "約9時間", "ヤンゴン発 7:15、18:25、20:00。昼に着くのは7:15発だけ。", "ヤンゴン中央駅")],
      fare="オーディナリー 2,150チャット／アッパー 4,250〜5,500チャット", time="約9時間", departure="ヤンゴン中央駅",
      notes=[OLD], caution=TRAIN_CAUTION, sources=["guchi_mawlamyine","wv_mawlamyine","seat61"]),
], both=False)

route("mawlamyine", "dawei", [
  opt("バス", [step("モーラミャイン", "ダウェイ", "バス", "12,000チャット", None, "ダウェイ発 10:00、17:00")],
      fare="12,000チャット", time=None, notes=[OLD], sources=["wv_mawlamyine","wv_dawei"])
], both=True)

route("ye", "mawlamyine", [
  opt("列車", [step("イェー", "モーラミャイン", "列車", "アッパー 2,200チャット", "約7時間", "イェー発16:00の列車はモーラミャインまで")],
      fare="アッパー 2,200チャット", time="約7時間", notes=[OLD], caution=TRAIN_CAUTION, sources=["wv_ye"])
], both=False)

route("yangon", "kyaikkami", [
  opt("バス", [step("ヤンゴン", "チャイカミ", "バス", "6,500チャット", None)],
      fare="6,500チャット", time=None, notes=["バス会社は3社あるそうです。船でも行けると書かれていますが、料金・時間は情報未確認。", OLD], sources=["wv_kyaikkami"])
], both=False)

route("yangon", "thanbyuzayat", [
  opt("バス", [step("ヤンゴン", "タンビューザヤ", "バス", "約8米ドル（2020年8月時点）", "9時間（夜行）")],
      fare="約8米ドル（2020年8月時点）", time="9時間（夜行）", notes=["Mandalar Minn Express が1日1本と夜行1本。", OLD], sources=["wv_tbz"]),
  opt("列車", [step("ヤンゴン", "タンビューザヤ", "列車", None, "12時間", "1日1本")],
      fare=None, time="12時間", caution=TRAIN_CAUTION, sources=["wv_tbz"]),
], both=False)

route("hpa_an", "myawaddy", [
  opt("バス・乗り合いタクシー", [step("パアン", "ミヤワディ", "バス／乗り合いタクシー", "バス 約5,000チャット／乗り合いタクシー 8,000〜10,000チャット", "約2時間30分〜5時間")],
      fare="バス 約5,000チャット／乗り合いタクシー 8,000〜10,000チャット", time="約2時間30分〜5時間",
      caution="外務省の危険情報（2026年12月24日）で、ミヤワディ地区はレベル3「渡航は止めてください」です。", sources=["wv_myawaddy","wv_hpaan","mofa"])
], both=True)

# ===== ピィ =====
route("yangon", "pyay", [
  opt("バス", [step("ヤンゴン", "ピィ", "バス", "10,000チャットから", "約8時間")],
      fare="10,000チャットから", time="約8時間", notes=["ピィはヤンゴンからシットウェ・ミャウー方面へ行くバスの途中の町です。", OLD], sources=["wv_pyay"]),
  opt("列車", [step("ヤンゴン", "ピィ", "列車", "アッパー 3,900チャット／オーディナリー 1,950チャット", "約8時間30分〜11時間", "ヤンゴン中央駅 13:00発（21:30着）。チェミンダイン駅 7:00・11:00発。", "ヤンゴン中央駅 または チェミンダイン駅")],
      fare="アッパー 3,900チャット／オーディナリー 1,950チャット", time="約8時間30分〜11時間", departure="ヤンゴン中央駅 または チェミンダイン駅",
      notes=[OLD], caution=TRAIN_CAUTION, sources=["wv_pyay","seat61"]),
], both=False)

# ===== マンダレー =====
route("yangon", "mandalay", [
  opt("夜行バス", [step("ヤンゴン", "マンダレー", "バス（夜行）", "15,000〜20,000チャット前後", "およそ10時間", None, "アウンミンガラー・ハイウェイ・バスステーション")],
      fare="15,000〜20,000チャット前後", time="およそ10時間", departure="アウンミンガラー・ハイウェイ・バスステーション",
      notes=["Wikivoyageでは、17:00、18:00、19:00、21:00、21:30発の夜行バス、普通 10,500チャット・VIP 15,000チャット、8時間30分〜9時間。",
             "チケットはヤンゴン中央駅前のバスチケット売り場でも買えます。", OLD], sources=["guchi_mandalay","wv_mandalay"]),
  opt("列車", [step("ヤンゴン", "マンダレー", "列車", "アッパー寝台 12,750／アッパー座席 9,300／オーディナリー 4,600チャット（Seat61）", "約15時間（遅れることも多い）", "ヤンゴン発 6:00、15:00、17:00", "ヤンゴン中央駅")],
      fare="アッパー寝台 12,750／アッパー座席 9,300／オーディナリー 4,600チャット", time="約15時間", departure="ヤンゴン中央駅",
      notes=[OLD], caution=TRAIN_CAUTION, sources=["guchi_mandalay","seat61","wv_mandalay"]),
  opt("飛行機", [step("ヤンゴン", "マンダレー", "飛行機", None, "約1時間")],
      fare=None, time="約1時間", departure="ヤンゴン国際空港",
      notes=["料金は出典に書かれていないため情報未確認です。", "マンダレー空港は市内から約30km、タクシーで約1時間。"], sources=["guchi_mandalay"]),
], both=False)

# ===== ネピドー =====
route("yangon", "naypyidaw", [
  opt("バス", [step("ヤンゴン", "ネピドー", "バス", "6,300チャット（2017年2月時点）", "約5時間", "高速道路を使います。")],
      fare="6,300チャット（2017年2月時点）", time="約5時間", notes=["到着は市の北にあるミョーマ・バスステーション。", OLD], sources=["wv_npt"]),
  opt("列車", [step("ヤンゴン", "ネピドー", "列車", None, "約9時間")],
      fare=None, time="約9時間", notes=["駅はバス乗り場より中心部から遠いです。"], caution=TRAIN_CAUTION, sources=["wv_npt"]),
], both=False)

# ===== バガン =====
route("yangon", "bagan", [
  opt("夜行バス", [step("ヤンゴン", "バガン（ニャウンウー）", "バス（夜行）", "15,000〜25,000チャット前後", "およそ10時間", None, "アウンミンガラー・ハイウェイ・バスステーション")],
      fare="15,000〜25,000チャット前後", time="およそ10時間", departure="アウンミンガラー・ハイウェイ・バスステーション",
      notes=["Wikivoyageでは9〜11時間、13,000〜18,000チャット（VIP 2+1バスは約20,000〜33,000チャット）。",
             "ライトラでは、21:30発の普通バス14,200チャット、同じ会社のVIP 18,500チャットだったそうです。",
             "バス乗り場から町まではタクシーなど。外国人には高い料金を言うことがあるので注意（Wikivoyage）。", OLD],
      sources=["guchi_bagan","wv_bagan","lt_bagan"]),
  opt("飛行機", [step("ヤンゴン", "バガン（ニャウンウー空港）", "飛行機", None, "約1時間20分")],
      fare=None, time="約1時間20分", departure="ヤンゴン国際空港",
      notes=["料金は出典で確かめられなかったため情報未確認です。"], sources=["guchi_bagan"]),
  opt("列車", [step("ヤンゴン", "バガン", "列車", "アッパー寝台 16,500／アッパー座席 12,000／オーディナリー 4,500チャット", "約17時間", "ヤンゴン16:00発、翌朝9:00ごろ着", "ヤンゴン中央駅")],
      fare="アッパー寝台 16,500／アッパー座席 12,000／オーディナリー 4,500チャット", time="約17時間", departure="ヤンゴン中央駅",
      caution="Seat61（2024年更新）によると、ヤンゴン〜バガンの直通列車は運行していません。" + TRAIN_CAUTION,
      sources=["guchi_bagan","seat61","wv_popa"]),
], both=False)

route("mandalay", "bagan", [
  opt("バス・ミニバス", [step("マンダレー", "バガン（ニャウンウー）", "バス・ミニバス", "9,000〜11,000チャット", "5〜6時間", "朝7:00〜8:00発が中心。21:00発の夜行もあり。")],
      fare="9,000〜11,000チャット", time="5〜6時間",
      notes=["Wikivoyageでは5〜8時間、7,000〜8,000チャット。", OLD], sources=["guchi_mdy_bagan","wv_bagan"]),
  opt("列車", [step("マンダレー", "バガン", "列車", "寝台 4,000／アッパー 2,900／オーディナリー 1,450チャット", None)],
      fare="寝台 4,000／アッパー 2,900／オーディナリー 1,450チャット", caution=TRAIN_CAUTION, sources=["seat61"]),
], both=True)

route("bagan", "mount_popa", [
  opt("乗り合いピックアップ", [step("バガン（ニャウンウー）", "ポッパ山", "乗り合いピックアップ", "片道 1,000〜1,500チャット", "1時間30分以上")],
      fare="片道 1,000〜1,500チャット", time="1時間30分以上", departure="ニャウンウーのハイウェイ・バス乗り場近くの大通り沿い",
      notes=["ホテルのツアーは往復1人4,000〜6,000チャット、タクシーは30,000チャット（Wikivoyage）。", OLD], sources=["wv_popa","wv_bagan"])
], both=True)

route("yangon", "kyaukpadaung", [
  opt("バス", [step("ヤンゴン", "チャウパダウン", "バス", "10,000チャット", "10時間30分", "18:00発の便あり")],
      fare="10,000チャット", time="10時間30分", notes=["チャウパダウンはポッパ山への玄関口です。", OLD], sources=["wv_popa"])
], both=False)

# ===== カロー・インレー =====
route("yangon", "nyaung_shwe", [
  opt("夜行バス", [step("ヤンゴン", "ニャウンシュエ（インレー湖）", "バス（夜行）", "15,000〜20,000チャット", "10時間くらい", None, "アウンミンガラー・ハイウェイ・バスステーション")],
      fare="15,000〜20,000チャット", time="10時間くらい", departure="アウンミンガラー・ハイウェイ・バスステーション",
      notes=["ニャウンシュエ直行便は少なめ。なければタウンジー行きに乗り、手前のシュエニャウンで降りてニャウンシュエへ（ぐちをぐろーぶ）。",
             "Wikivoyageでは約13時間。",
             "ニャウンシュエの手前のチェックポイントで、外国人はインレー湖の入場料（10米ドルまたは13,500チャット）を払う必要があるそうです。", OLD],
      sources=["guchi_inle","wv_inle"]),
  opt("飛行機（ヘーホーまで）＋車", [step("ヤンゴン", "ヘーホー空港", "飛行機", None, "約1時間"),
      step("ヘーホー空港", "ニャウンシュエ", "タクシー", "事前予約で約15,000チャット（予約なしだと約25,000チャット）", "約45分")],
      fare="飛行機代（情報未確認）＋ タクシー 約15,000〜25,000チャット", time="飛行機 約1時間 ＋ 車 約45分", departure="ヤンゴン国際空港",
      notes=["飛行機の料金は出典で確かめられなかったため情報未確認です。"], sources=["guchi_inle","wv_inle"]),
], both=False)

route("bagan", "kalaw", [
  opt("ミニバス", [step("バガン", "カロー", "ミニバス", "15,000チャット", "約7時間", "8:00発、15:00ごろ着。同じバスがインレー湖（ニャウンシュエ）まで行く。")],
      fare="15,000チャット", time="約7時間", notes=[OLD], sources=["wv_kalaw"])
], both=False)

route("mandalay", "kalaw", [
  opt("夜行バス", [step("マンダレー", "カロー", "バス（夜行）", "13,000チャット", None, "夕方出発、2:00〜3:00ごろ着")],
      fare="13,000チャット", time=None, notes=[OLD], sources=["wv_kalaw"]),
  opt("乗り合いタクシー（昼の便）", [step("マンダレー", "カロー", "乗り合いタクシー", "前の席 30,000チャット／後ろの席 25,000チャット", "約8時間", "8:00発、16:00ごろ着")],
      fare="前の席 30,000チャット／後ろの席 25,000チャット", time="約8時間", notes=[OLD], sources=["wv_kalaw"]),
], both=False)

route("taunggyi", "nyaung_shwe", [
  opt("乗り合いピックアップ", [step("タウンジー", "ニャウンシュエ（インレー湖）", "乗り合いピックアップ", "約600チャット", "約1時間", "中央市場から出る")],
      fare="約600チャット", time="約1時間", departure="タウンジーの中央市場", sources=["wv_inle"])
], both=True)

route("yangon", "loikaw", [
  opt("バス（カロー経由）", [step("ヤンゴン", "ロイコー", "バス", "12,800チャット（2015年10月時点）", None, "ロイコー発 12:00、15:00")],
      fare="12,800チャット（2015年10月時点）", time=None, departure="アウンミンガラー・バスステーション", notes=[OLD], sources=["wv_loikaw"])
], both=True)

# ===== ピンウールィン・シーポー =====
route("mandalay", "pyin_oo_lwin", [
  opt("乗り合いピックアップ", [step("マンダレー", "ピンウールィン", "乗り合いピックアップ", "後ろの席 1,500チャット／前の席 2,500チャット", None)],
      fare="後ろの席 1,500チャット／前の席 2,500チャット", notes=["ピンウールィンへの決まった路線バスはないそうです（Wikivoyage）。", OLD], sources=["wv_pul"]),
  opt("乗り合いタクシー", [step("マンダレー", "ピンウールィン", "乗り合いタクシー", "8,000チャット", None, "ホテルまで送迎")],
      fare="8,000チャット", notes=["自家用タクシーは約30,000チャット。", OLD], sources=["wv_pul"]),
  opt("列車", [step("マンダレー", "ピンウールィン", "列車", "アッパー 1,200チャット／オーディナリー 550チャット", "約4時間", "マンダレー4:00発（遅れが多い）")],
      fare="アッパー 1,200チャット／オーディナリー 550チャット", time="約4時間", caution=TRAIN_CAUTION, sources=["wv_pul","seat61"]),
], both=True)

route("mandalay", "hsipaw", [
  opt("バス", [step("マンダレー", "シーポー", "バス", "エアコンなし 5,000チャット", "約5〜6時間", "5:00、14:00発など", "ピージーミャッシン・バスステーション")],
      fare="エアコンなし 5,000チャット", time="約5〜6時間", departure="ピージーミャッシン・バスステーション（マンダレー）",
      notes=["シーポー→マンダレーは5:30発、エアコンあり6,500チャット・なし4,000チャット。", OLD], sources=["wv_hsipaw"]),
  opt("乗り合いタクシー", [step("マンダレー", "シーポー", "乗り合いタクシー", "13,000チャット", "約4時間")],
      fare="13,000チャット", time="約4時間", sources=["wv_hsipaw"]),
  opt("列車（ゴテック鉄橋を渡る）", [step("マンダレー", "シーポー", "列車", "アッパー 約4,000チャット（2019年6月時点）", "約11時間30分", "マンダレー4:00発、14:40着予定")],
      fare="アッパー 約4,000チャット（2019年6月時点）", time="約11時間30分",
      caution="Wikivoyageによると、2025年8月の戦闘でゴテック鉄橋が壊れ、ピンウールィンより北への列車は止まっています。" + TRAIN_CAUTION, sources=["wv_hsipaw","wv_pul"]),
], both=False)

route("pyin_oo_lwin", "hsipaw", [
  opt("バス・乗り合いタクシー", [step("ピンウールィン", "シーポー", "バス／乗り合いタクシー", "バス 4,500チャット／乗り合いタクシー 約9,000チャット", None)],
      fare="バス 4,500チャット／乗り合いタクシー 約9,000チャット",
      caution="列車はゴテック鉄橋の損傷（2025年8月）で止まっています。", sources=["wv_hsipaw","wv_pul"])
], both=True)

route("kyaukme", "hsipaw", [
  opt("バス", [step("チャウメ", "シーポー", "バス", "1,000チャット", None, "7:00〜14:00に3本")],
      fare="1,000チャット", sources=["wv_kyaukme"])
], both=False)

route("mandalay", "kyaukme", [
  opt("バス", [step("マンダレー", "チャウメ", "バス", "3,500〜4,000チャット", None, "チャウメ発 5:30")],
      fare="3,500〜4,000チャット", sources=["wv_kyaukme"])
], both=False)

route("mandalay", "monywa", [
  opt("バス", [step("マンダレー", "モンユワ", "バス（エアコンなし）", "2,000チャット", "約3時間〜3時間30分", "1時間おきくらい")],
      fare="2,000チャット", time="約3時間〜3時間30分", notes=[OLD], sources=["wv_monywa","wv_mandalay"])
], both=True)

route("bagan", "monywa", [
  opt("バス", [step("バガン", "モンユワ", "バス（エアコンなし）", "地元価格 3,000チャット（ホテル経由だと5,000チャット）", "約3〜4時間", "7:30発")],
      fare="3,000〜5,000チャット", time="約3〜4時間", sources=["wv_monywa"])
], both=True)

# ===== ンガパリ・ラカイン =====
NGA_C = "外務省の危険情報（2026年12月24日）で、ラカイン州タンドウェ地区などはレベル3「渡航は止めてください」です。Wikivoyageは、ンガパリ・タンドウェは2024年半ばにアラカン軍が制圧し、内戦の間は立ち入るべきでないとしています。"
route("yangon", "ngapali", [
  opt("夜行バス", [step("ヤンゴン", "ンガパリビーチ", "バス（夜行）", "VIP 21,000チャット／普通 19,000チャット", "約11時間", None, "アウトサン・ハイウェイ・バスステーション")],
      fare="VIP 21,000チャット／普通 19,000チャット", time="約11時間", departure="アウトサン・ハイウェイ・バスステーション（ヤンゴン）",
      notes=["本当にンガパリまで行くか、予約のときに確かめてください。", OLD], caution=NGA_C, sources=["wv_ngapali","mofa"]),
  opt("タクシー", [step("ヤンゴン", "ンガパリビーチ", "タクシー", "60〜80米ドル", "約12時間")],
      fare="60〜80米ドル", time="約12時間", caution=NGA_C, sources=["wv_ngapali"]),
], both=False)

route("yangon", "thandwe", [
  opt("バス", [step("ヤンゴン", "タンドウェ", "バス", "12,000〜16,000チャット", "18〜20時間", "3:00発")],
      fare="12,000〜16,000チャット", time="18〜20時間", departure="ダゴン・エーヤー・ハイウェイ・バスステーション",
      notes=["最後の6〜8時間は山道のカーブが続き、とても疲れます。", OLD], caution=NGA_C, sources=["wv_thandwe"])
], both=False)

route("pyay", "thandwe", [
  opt("バス", [step("ピィ", "タンドウェ", "バス", "8,000〜10,000チャット", "8〜12時間")],
      fare="8,000〜10,000チャット", time="8〜12時間", caution=NGA_C, sources=["wv_thandwe","wv_pyay"])
], both=True)

route("thandwe", "taungup", [
  opt("バス・乗り合いピックアップ", [step("タンドウェ", "タングー", "バス・乗り合いピックアップ", "3,000チャット", "2〜3時間")],
      fare="3,000チャット", time="2〜3時間", caution=RAKHINE_L3, sources=["wv_thandwe","wv_taungup"])
], both=True)

route("pyay", "taungup", [
  opt("バス", [step("ピィ", "タングー", "バス", "4,000〜10,000チャット", "4〜7時間")],
      fare="4,000〜10,000チャット", time="4〜7時間", notes=["山越えの道はとても揺れます。"], caution=RAKHINE_L3, sources=["wv_taungup","wv_pyay"])
], both=True)

route("yangon", "mrauk_u", [
  opt("バス（ピィなどを通る）", [step("ヤンゴン", "ミャウー", "バス", "25,000〜30,000チャット", "約24時間")],
      fare="25,000〜30,000チャット", time="約24時間", caution=RAKHINE_L3, sources=["wv_mrauku","mofa"])
], both=False)

route("pyay", "mrauk_u", [
  opt("バス", [step("ピィ", "ミャウー", "バス", "20,000チャット", "約16時間")],
      fare="20,000チャット", time="約16時間", caution=RAKHINE_L3, sources=["wv_mrauku","wv_pyay"])
], both=True)

route("thandwe", "mrauk_u", [
  opt("ミニバス", [step("タンドウェ", "ミャウー", "ミニバス", "約18,000チャット", "約15時間")],
      fare="約18,000チャット", time="約15時間", notes=["タングーから先は道がとても悪いです。"], caution=RAKHINE_L3, sources=["wv_mrauku","wv_thandwe"])
], both=True)

# ===== ヤンゴン近郊 =====
route("yangon", "twante", [
  opt("フェリー（ダラへ）＋乗り合いピックアップ",
      [step("ヤンゴン（パンソーダン船着き場）", "ダラ", "フェリー", "往復 4,000チャット", "約10分", None, "ストランド通りのパンソーダン船着き場"),
       step("ダラ", "トゥワンテ", "乗り合いピックアップ", "300チャット", "約40分")],
      fare="フェリー往復 4,000チャット ＋ ピックアップ 300チャット", time="約1時間", departure="パンソーダン船着き場（ストランド通り）",
      notes=["タクシーなら往復40,000チャットまで、が目安（Wikivoyage）。", "ダラ〜トゥワンテのフェリーは2016年2月時点で運航していないそうです。", OLD],
      sources=["wv_twante"])
], both=False)

route("yangon", "dalah", [
  opt("フェリー", [step("ヤンゴン（パンソーダン船着き場）", "ダラ", "フェリー", "往復 4,000チャット", "約10分", None, "ストランド通りのパンソーダン船着き場")],
      fare="往復 4,000チャット", time="約10分", departure="パンソーダン船着き場（ストランド通り）", notes=[OLD], sources=["wv_twante"])
], both=True)

route("yangon", "thanlyin", [
  opt("市内バス", [step("ヤンゴン", "タンリン", "市内バス", "約350チャット", None, None, "パズンダウン地区のボージョーアウンサン通り")],
      fare="約350チャット", time=None, notes=["タクシーは往復30米ドル。", OLD], sources=["wv_thanlyin"])
], both=False)

# ===== 情報未確認の場所（地図には出す） =====
UNKNOWN_NOTE = "この場所への行き方・料金・時間は、まだ信頼できる出典で確かめられていません。"

data = {
  "meta": {
    "title": "ミャンマー路線",
    "version": "1.0",
    "checked": CHECKED,
    "disclaimer": "料金・所要時間はすべて「目安」です。出典の多くは数年前の情報で、今は変わっている可能性があります。出発前に現地のバス会社・駅・ホテルで必ず確認してください。",
    "safety": "外務省の危険情報（2026年12月24日）：ヤンゴン地域とネピドー首都特別区はレベル1「十分注意してください」。それ以外の多くの地域はレベル2「不要不急の渡航は止めてください」。ラカイン州の一部、ミヤワディ地区、戒厳令が出ている55地区などはレベル3「渡航は止めてください（渡航中止勧告）」です。出かける前に最新の情報を確認してください。",
    "safetySource": {"name": SRC["mofa"][0], "url": SRC["mofa"][1]},
    "feedbackUrl": "https://github.com/tmmygu40-dot/myanmar-route/issues/new",
    "unknownNote": UNKNOWN_NOTE
  },
  "origins": ["yangon", "mandalay", "naypyidaw", "bagan", "pathein", "mawlamyine", "hpa_an", "bago", "nyaung_shwe", "pyin_oo_lwin"],
  "places": P,
  "routes": R
}
json.dump(data, open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "data", "routes.json"), "w"), ensure_ascii=False, indent=1)
ids = {p["id"] for p in P}
bad = [(r["from"], r["to"]) for r in R if r["from"] not in ids or r["to"] not in ids]
print("places", len(P), "routes", len(R), "bad", bad)
dests = set()
for r in R:
    if r["from"] == "yangon": dests.add(r["to"])
    if r["both"] and r["to"] == "yangon": dests.add(r["from"])
print("from yangon direct:", len(dests))
print("reachable places:", len({x for r in R for x in (r["from"], r["to"])}))
