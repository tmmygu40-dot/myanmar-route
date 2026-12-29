#!/usr/bin/env python3
# ミャンマー路線 第4弾（デルタ・バゴー・ヤンゴン近郊）: 調査結果を routes_new.json に変換
# 使い方: cd /workspace/myanmar-route-research4 && python3 build_round4.py
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
CHECKED = "2026-12-29"
geo = json.load(open(os.path.join(HERE, "sources/geo/nominatim_round4.json")))
MY = json.load(open(os.path.join(HERE, "sources/my_names.json")))
OLD = "古い情報です（出典の日付が古いか不明）。今の運行・料金とは違う可能性があります。"

SRC = {
 "wv_pathein": {"name": "Wikivoyage「Pathein」（日付なし・古い情報）", "url": "https://en.wikivoyage.org/wiki/Pathein"},
 "mywiki_myanaung": {"name": "ミャンマー語版ウィキペディア「မြန်အောင်မြို့」（日付なし）", "url": "https://my.wikipedia.org/wiki/%E1%80%99%E1%80%BC%E1%80%94%E1%80%BA%E1%80%A1%E1%80%B1%E1%80%AC%E1%80%84%E1%80%BA%E1%80%99%E1%80%BC%E1%80%AD%E1%80%AF%E1%80%B7"},
 "mywiki_bogale": {"name": "ミャンマー語版ウィキペディア「ဘိုကလေးမြို့」（日付なし・古い記述）", "url": "https://my.wikipedia.org/wiki/%E1%80%98%E1%80%AD%E1%80%AF%E1%80%80%E1%80%9C%E1%80%B1%E1%80%B8%E1%80%99%E1%80%BC%E1%80%AD%E1%80%AF%E1%80%B7"},
 "mywiki_einme": {"name": "ミャンマー語版ウィキペディア「အိမ်မဲမြို့」（日付なし・古い記述）", "url": "https://my.wikipedia.org/wiki/%E1%80%A1%E1%80%AD%E1%80%99%E1%80%BA%E1%80%99%E1%80%B2%E1%80%99%E1%80%BC%E1%80%AD%E1%80%AF%E1%80%B7"},
 "mywiki_myaungmya": {"name": "ミャンマー語版ウィキペディア「မြောင်းမြမြို့」（日付なし・古い記述）", "url": "https://my.wikipedia.org/wiki/%E1%80%99%E1%80%BC%E1%80%B1%E1%80%AC%E1%80%84%E1%80%BA%E1%80%B8%E1%80%99%E1%80%BC%E1%80%99%E1%80%BC%E1%80%AD%E1%80%AF%E1%80%B7"},
 "iwt_delta_my": {"name": "IWT公式（ミャンマー語）デルタ部門ページ（2026-12-28 更新）", "url": "https://www.iwt.gov.mm/my/delta_division"},
 "iwt_delta_en": {"name": "IWT公式（英語）Myitwa (Delta) Division 時刻表（2026-12-28 更新）", "url": "https://www.iwt.gov.mm/en/delta_division"},
 "sme_mdy_bago": {"name": "Shwe Mandalar Express 予約サイト検索結果 Mandalay→Bago（2026-12-30 発、2026-12-29 確認）", "url": "https://shwemandalarexpress.com.mm/"},
 "sme_bago_mdy": {"name": "Shwe Mandalar Express 予約サイト検索結果 Bago→Mandalay（2026-12-30 発、2026-12-29 確認）", "url": "https://shwemandalarexpress.com.mm/"},
 "tyb_wakema": {"name": "Take Your Backpack「Wakema」（2026-12-14 更新。内容があいまいな旅行サイト）", "url": "https://www.takeyourbackpack.com/backpacking-in-myanmar/visit-wakema/"},
 "tyb_dedaye": {"name": "Take Your Backpack「Dedaye」（内容があいまいな旅行サイト）", "url": "https://www.takeyourbackpack.com/backpacking-in-myanmar/visit-dedaye/"},
 "tyb_letpadan": {"name": "Take Your Backpack「Letpadan」（内容があいまいな旅行サイト）", "url": "https://www.takeyourbackpack.com/backpacking-in-myanmar/visit-letpadan/"},
 "tyb_nyaunglebin": {"name": "Take Your Backpack「Nyaunglebin」（内容があいまいな旅行サイト）", "url": "https://www.takeyourbackpack.com/backpacking-in-myanmar/visit-nyaunglebin/"},
 "tyb_myanaung": {"name": "Take Your Backpack「Myanaung」（内容があいまいな旅行サイト）", "url": "https://www.takeyourbackpack.com/backpacking-in-myanmar/visit-myanaung/"},
 "wiki_taikkyi": {"name": "ミャンマー語版ウィキペディア「တိုက်ကြီးမြို့」（日付なし）", "url": "https://my.wikipedia.org/wiki/"},
}

JA = {
 "wakema":"ワケーマ","myaungmya":"ミャウンミャ","pantanaw":"パンタノー","kyaunggon":"チャウンゴン","einme":"エインメ",
 "myanaung":"ミャナウン","kyangin":"チャンギン","kyaiklat":"チャイクラッ","dedaye":"デーダェ","ngapudaw":"ガプドー",
 "nyaunglebin":"ニャウンレビン","pyu":"ピュー","penwegon":"ペンウェゴン","kyauktaga":"チャウッタガー","daik_u":"ダイクー",
 "letpadan":"レパダン","tharrawaddy":"タヤワディ","paungde":"パウンデー","shwedaung":"シュエダウ","kawhmu":"コーフムー",
 "kungyangon":"クンチャンゴン","thongwa":"トンワ","kayan":"カヤン","hmawbi":"モービー","taikkyi":"タイッヂー",
}
EN = {"wakema":"Wakema","myaungmya":"Myaungmya","pantanaw":"Pantanaw","kyaunggon":"Kyaunggon","einme":"Einme","myanaung":"Myanaung","kyangin":"Kyangin","kyaiklat":"Kyaiklat","dedaye":"Dedaye","ngapudaw":"Ngapudaw","nyaunglebin":"Nyaunglebin","pyu":"Pyu / Phyu","penwegon":"Penwegon","kyauktaga":"Kyauktaga","daik_u":"Daik-U","letpadan":"Letpadan","tharrawaddy":"Tharrawaddy","paungde":"Paungde","shwedaung":"Shwedaung","kawhmu":"Kawhmu","kungyangon":"Kungyangon","thongwa":"Thongwa","kayan":"Kayan","hmawbi":"Hmawbi","taikkyi":"Taikkyi"}
MYKEY = {"pyu":"Pyu"}
DELTA = ["wakema","myaungmya","pantanaw","kyaunggon","einme","myanaung","kyangin","kyaiklat","dedaye","ngapudaw"]
BAGO = ["nyaunglebin","pyu","penwegon","kyauktaga","daik_u","letpadan","tharrawaddy","paungde","shwedaung"]
YGN = ["kawhmu","kungyangon","thongwa","kayan","hmawbi","taikkyi"]

def region(k):
    return "エーヤワディ地域" if k in DELTA else ("バゴー地域" if k in BAGO else "ヤンゴン地域")

places = []
for k in DELTA + BAGO + YGN:
    g = geo.get(k)
    if not g: continue
    district_level = "ခရိုင်" in g["display"].split(",")[0] or "မြို့နယ်" in g["display"].split(",")[0]
    p = {"id": k, "ja": JA[k], "my": MY.get(MYKEY.get(k, k.capitalize()), MY.get(EN[k].split(" /")[0], "")), "en": EN[k],
         "lat": round(g["lat"], 6), "lng": round(g["lng"], 6), "kind": "town", "region": region(k),
         "aliases": [EN[k]], "flag": "new",
         "coord_source": "OpenStreetMap Nominatim: " + g["osm"] + " 「" + g["display"] + "」"}
    if district_level:
        p["coord_note"] = "Nominatimの結果が町そのものではなく郡・郡区の代表点。町の中心とは少しずれる可能性あり。"
    places.append(p)

def ticket(where, src, how=None, adv=None, notes=None):
    return {"where_to_buy": where, "how": how, "advance_needed": adv, "notes": notes, "source": src}

def opt(title, steps, fare, time, departure, notes, sources, vstatus, tk, boarding=None, caution=None):
    return {"title": title, "steps": steps, "fare": fare, "time": time, "departure": departure, "notes": notes,
            "caution": caution, "sources": sources, "status": "目安", "checked": CHECKED,
            "verification_status": vstatus, "ticket": tk, "boarding_stops": boarding or [],
            "verification_evidence": sources}

routes = []
def route(frm, to, options, tips=None, both=True, flag="new"):
    routes.append({"from": frm, "to": to, "both": both, "flag": flag, "options": options, "tips": tips or []})

# パテイン → ミャウンミャ
route("pathein", "myaungmya", [opt("バス",
  [{"from":"パテイン（川から半ブロック、消防署の向かいの乗り場）","to":"ミャウンミャ","mode":"バス","fare":None,"time":"約2時間","depart":"6:30発の予定だが9:30になることもある"}],
  None, "約2時間", "パテインの消防署の向かい（川から半ブロック）",
  ["切符は出発の30分前に買う、と出典に記載。", "帰りのミャウンミャ発は15:00。早めに切符を買わないと、通路の真ん中のプラスチックの椅子になることがある。", "バイクタクシーなら片道およそ7,000チャット。", OLD],
  [SRC["wv_pathein"]], "古い情報",
  ticket("パテインの乗り場（消防署の向かい）", [SRC["wv_pathein"]], how="出発の30分前に買う", notes="料金は出典に書かれていない。"))])

# ミャウンミャ の接続（古い記述）
route("myaungmya", "wakema", [opt("道路または船（詳細不明）",
  [{"from":"ミャウンミャ","to":"ワケーマ","mode":"道路・船","fare":None,"time":None,"depart":None}],
  None, None, None,
  ["ミャンマー語版ウィキペディアは、ミャウンミャがワケーマ・エインメ・パテイン・マウビン・ヤンゴンと水路と道路の両方でつながっている、とだけ書いている。便・料金・時間は書かれていない。", OLD],
  [SRC["mywiki_myaungmya"]], "古い情報",
  ticket(None, [SRC["mywiki_myaungmya"]], notes="切符の買い方は情報未確認。"))])

# ワケーマ（弱い出典のみ）
route("pathein", "wakema", [opt("ミニバス",
  [{"from":"パテイン","to":"ワケーマ","mode":"ミニバス","fare":"およそ3〜6米ドル","time":"3〜4時間","depart":None}],
  "およそ3〜6米ドル", "3〜4時間", None,
  ["Take Your Backpack は内容があいまいな旅行サイト。料金はチャットではなく米ドルで書かれている。目安として扱い、現地で確認してください。", "ワケーマとパテイン・ヤンゴンなどを結ぶミニバス・乗り合いピックアップは、満員になると出発し、ほとんどが朝に出る、とも書かれている。"],
  [SRC["tyb_wakema"]], "不明",
  ticket(None, [SRC["tyb_wakema"]], notes="切符の買い方は情報未確認。"))],
  tips=[{"text_ja":"ワケーマのクリークの船は、満員になると出発する（時刻表どおりではない）と地元の人が話していた、と出典にあります。前の晩に出発を聞いておくとよいそうです。","source":SRC["tyb_wakema"],"date":"2026-12-14","checked":CHECKED}])

# ミャナウン
route("myanaung", "hinthada", [opt("急行バス",
  [{"from":"ミャナウン","to":"ヒンタダ","mode":"急行バス","fare":None,"time":None,"depart":None}],
  None, None, None,
  ["ミャンマー語版ウィキペディア：ミャナウンからヒンタダ・パテイン・ヤンゴン・ピィへ急行バスが走っている。料金・時間は書かれていない。", "ミャナウンはパテイン〜チャンギン鉄道の駅でもある。", OLD],
  [SRC["mywiki_myanaung"]], "古い情報",
  ticket(None, [SRC["mywiki_myanaung"]], notes="切符の買い方は情報未確認。"))])
route("yangon", "myanaung", [opt("急行バス",
  [{"from":"ヤンゴン","to":"ミャナウン","mode":"急行バス","fare":None,"time":None,"depart":None}],
  None, None, None,
  ["ミャンマー語版ウィキペディア：ミャナウンからヤンゴンへ急行バスが走っている。乗り場・料金・時間は書かれていない。", OLD],
  [SRC["mywiki_myanaung"]], "古い情報",
  ticket(None, [SRC["mywiki_myanaung"]], notes="切符の買い方は情報未確認。"))])

# ボガレ・チャイクラッ（古い船の記述）
route("bogale", "kyaiklat", [opt("船（古い記述）",
  [{"from":"ボガレ","to":"チャイクラッ","mode":"船","fare":None,"time":None,"depart":None}],
  None, None, None,
  ["ミャンマー語版ウィキペディア：ヤンゴン〜モーラミャインジュンのIWT（国営）の船がボガレを通り、チャイクラッに寄る。ピャポン・ボガレへは1日おきのIWTの船と民間の船がある。", "ただしIWT公式（2026-12-28更新）のミャンマー語ページは、デルタ部門は今は航路を運航しておらず、フェリー3路線だけを運航していると書いている。国営の船は今は期待できない可能性が高い。民間の船が今も走っているかは未確認。", OLD],
  [SRC["mywiki_bogale"], SRC["iwt_delta_my"]], "古い情報",
  ticket(None, [SRC["mywiki_bogale"]], notes="切符の買い方は情報未確認。"))])

# エインメ（古い船の記述）
route("einme", "pathein", [opt("船（古い記述）",
  [{"from":"エインメ","to":"パテイン","mode":"船","fare":None,"time":None,"depart":None}],
  None, None, None,
  ["ミャンマー語版ウィキペディア：エインメからパテイン・チャウンゴン・チョンピョー・ワケーマ・ミャウンミャ、モーラミャインジュン・ニャウンドン・マウビン・ヤンゴンへ、IWTの船や民間の船で行き来していた。", "IWT公式（2026-12-28更新）はデルタ部門の航路は今は運航していないとしている。民間の船が今も走っているかは未確認。", "道路ではエインメ〜チャウンゴンの道路がある。", OLD],
  [SRC["mywiki_einme"], SRC["iwt_delta_my"]], "古い情報",
  ticket(None, [SRC["mywiki_einme"]], notes="切符の買い方は情報未確認。"))])

# デーダェ（弱い出典）
route("dedaye", "pyapon", [opt("ピックアップ・ミニバス",
  [{"from":"デーダェ","to":"ピャポン","mode":"ピックアップ・ミニバス","fare":None,"time":None,"depart":"満員になると出発、ほとんど朝"}],
  None, None, None,
  ["Take Your Backpack：ピックアップやミニバスがデーダェとピャポン、その先のヤンゴンを結ぶ。ヤンゴンまで3〜5時間、3〜7米ドル（道路とフェリーの状況による）。", "内容があいまいな旅行サイトなので目安として扱う。"],
  [SRC["tyb_dedaye"]], "不明",
  ticket(None, [SRC["tyb_dedaye"]], notes="切符の買い方は情報未確認。"))])

# バゴー：SME の通過便
sme_note_s = "Shwe Mandalar Express のマンダレー→バゴー便（2026-12-30発、16:00発、スタンダード、チャンミャシュエピィ・ハイウェイ・ステーション発）。経路：マンダレー〜メイクテーラ〜（高速道路）〜ピュー〜ペンウェゴン〜チャウッタガー〜ニャウンレビン〜ダイクー〜パヤーヂー〜バゴー〜ヤンゴン。マンダレー〜バゴーの料金は45,000〜50,000チャット。途中の町までの料金は表示されていない。"
sme_note_n = "反対向きのバゴー→マンダレー便（2026-12-30発、16:30発、バゴー・ハイウェイ・バスステーション発）の経路には、ダイクー〜ピュンタザー〜チャウッタガー〜ペンウェゴン〜ピューが含まれる。バゴー〜マンダレーの料金は45,000〜50,000チャット。"
for town, ja in [("pyu","ピュー"),("penwegon","ペンウェゴン"),("kyauktaga","チャウッタガー"),("nyaunglebin","ニャウンレビン"),("daik_u","ダイクー")]:
    route("mandalay", town, [opt("長距離バスの途中下車（マンダレー→バゴー便）",
      [{"from":"マンダレー（チャンミャシュエピィ・ハイウェイ・ステーション）","to":ja,"mode":"長距離バス","fare":None,"time":None,"depart":"16:00"}],
      None, None, "マンダレー チャンミャシュエピィ・ハイウェイ・ステーション",
      [sme_note_s, sme_note_n, "途中の町で乗れるか、途中までの切符を売っているかは表示されていない（ヤンゴン発で途中の町を行き先にした検索では「便なし」と出た）。乗る前にバス会社に確認が必要。"],
      [SRC["sme_mdy_bago"], SRC["sme_bago_mdy"]], "不明",
      ticket("Shwe Mandalar Express の予約サイト、またはバス会社の窓口", [SRC["sme_mdy_bago"]], notes="途中の町までの切符の買い方は情報未確認。"))], both=True)

# レパダン（弱い出典）
route("yangon", "letpadan", [opt("バス",
  [{"from":"ヤンゴン","to":"レパダン","mode":"バス","fare":"およそ3〜6米ドル","time":"3〜4時間","depart":"早朝から"}],
  "およそ3〜6米ドル", "3〜4時間", None,
  ["Take Your Backpack は内容があいまいな旅行サイト。料金は米ドル。", "レパダンはヤンゴン〜ピィ線とピィ〜パテイン方面の鉄道の分岐駅（ミャンマー語版ウィキペディア）。列車の時刻・料金は未確認。"],
  [SRC["tyb_letpadan"]], "不明",
  ticket(None, [SRC["tyb_letpadan"]], notes="切符の買い方は情報未確認。"))])

corrections = [{
  "route": "デルタ方面の船全般（ヤンゴン〜デルタの町）", "flag": "correction",
  "issue": "IWT公式のミャンマー語デルタ部門ページ（2026-12-28更新）：デルタ部門は今は航路（長距離の船）を運航しておらず、フェリー3路線（パンソーダン〜ダラ 400チャット、ワダン〜ダラの車両フェリー 300チャット、ランティッ〜カナウントー 300チャット）だけを運航している。英語ページにはヤンゴン〜チョンマネー（118マイル、2週間に1回土曜）の記載もあるが、ミャンマー語の説明と食い違う。デルタの町への国営の船は期待しないほうがよい。民間の船は別。",
  "sources": [SRC["iwt_delta_my"], SRC["iwt_delta_en"]], "verification_status": "運休"}]

out = {
 "meta": {"title": "ミャンマー路線 追加調査データ 第4弾（途中版）", "checked": CHECKED,
          "note": "routes.json と同じ形に flag、verification_status、ticket、boarding_stops を追加。料金・時間はすべて目安。作業途中で止まったため、町の位置（places）は入れたが、路線は見つかった分だけ。"},
 "places": places, "stops": [], "routes": routes, "corrections_to_existing": corrections,
 "verification_log": [], "common_problems": []
}
json.dump(out, open(os.path.join(HERE, "routes_new.json"), "w"), ensure_ascii=False, indent=1)
print("places", len(places), "routes", len(routes), "corrections", len(corrections))
