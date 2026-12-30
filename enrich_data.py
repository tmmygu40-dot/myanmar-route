# -*- coding: utf-8 -*-
# routes.json に「乗り場（stop）」と「チケットの買い方（ticket）」を足す。build_data.py のあとに実行する。
import json
import os, subprocess, sys
BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, "data", "routes.json")
d = json.load(open(PATH))

OSM = "OpenStreetMap"
stops = [
 {"id": "stop_aung_mingalar", "type": "stop", "kind": "bus", "name": "アウンミンガラー・ハイウェイ・バスステーション",
  "name_en": "Aung Mingalar Highway Bus Station", "city": "yangon", "lat": 16.93052, "lng": 96.15583,
  "source": {"name": "OpenStreetMap（nominatim「Aung Mingalar Highway Bus Station」）", "url": "https://www.openstreetmap.org/search?query=Aung%20Mingalar%20Highway%20Bus%20Station"}},
 {"id": "stop_dagon_ayar", "type": "stop", "kind": "bus", "name": "ダゴン・エーヤー・ハイウェイ・バスステーション",
  "name_en": "Dagon Ayeyar Highway Bus Station", "city": "yangon", "lat": 16.87950, "lng": 96.02483,
  "source": {"name": "OpenStreetMap way 252276601（Dagon Ayeyar bus_station）", "url": "https://www.openstreetmap.org/way/252276601"}},
 {"id": "stop_yangon_central", "type": "stop", "kind": "train", "name": "ヤンゴン中央駅（ヤンゴン・セントラル駅）",
  "name_en": "Yangon Central Railway Station", "city": "yangon", "lat": 16.78155, "lng": 96.16114,
  "source": {"name": "OpenStreetMap node 26674374（Yangon Central Railway）", "url": "https://www.openstreetmap.org/node/26674374"}},
 {"id": "stop_aung_san_stadium", "type": "stop", "kind": "bus", "name": "アウンサン・スタジアム前（ヤンゴン中央駅前）",
  "name_en": "Bogyoke Aung San Stadium", "city": "yangon", "lat": 16.78381, "lng": 96.16063,
  "source": {"name": "OpenStreetMap way 613396987（Bogyoke Aung San Stadium）", "url": "https://www.openstreetmap.org/way/613396987"}},
 {"id": "stop_mandalay_highway_bus", "type": "stop", "kind": "bus", "name": "マンダレー・ハイウェイ・バスステーション（チャンミャシュエピー／チェセカン）",
  "name_en": "Chan Mya Shwe Pyi Bus Station", "city": "mandalay", "lat": 21.92346, "lng": 96.08955,
  "source": {"name": "OpenStreetMap way 264712286（Chan Mya Shwe Pyi Bus Station）", "url": "https://www.openstreetmap.org/way/264712286"}},
 {"id": "stop_mandalay_station", "type": "stop", "kind": "train", "name": "マンダレー中央駅",
  "name_en": "Mandalay Station", "city": "mandalay", "lat": 21.97689, "lng": 96.08623,
  "source": {"name": "OpenStreetMap node 8913406654（Mandalay Station）", "url": "https://www.openstreetmap.org/node/8913406654"}},
]
stop_ids = {s["id"] for s in stops}

SRC = {
 "guchi_ngwe": {"name": "ぐちをぐろーぶ「ヤンゴンからグエサウン・ビーチへの行き方」", "url": "https://guchiwo-globe.com/myanmar/myanmar-yangon-ngwesaung-access/"},
 "guchi_pathein": {"name": "ぐちをぐろーぶ「ヤンゴンからパテインまでの行き方」", "url": "https://guchiwo-globe.com/myanmar/yangon-pathein-access/"},
 "guchi_hpaan": {"name": "ぐちをぐろーぶ「ヤンゴンからパアンへの行き方」", "url": "https://guchiwo-globe.com/myanmar/yangon-hpaan-access/"},
 "guchi_bagan": {"name": "ぐちをぐろーぶ「ヤンゴンからバガンへの行き方」", "url": "https://guchiwo-globe.com/myanmar/yangon-bagan-access/"},
 "guchi_kyaiktiyo": {"name": "ぐちをぐろーぶ「ヤンゴンからチャイティーヨーへの行き方」", "url": "https://guchiwo-globe.com/myanmar/yangon-kyaiktiyo-access/"},
 "wv_bagan": {"name": "Wikivoyage「Bagan」", "url": "https://en.wikivoyage.org/wiki/Bagan"},
 "wv_mawlamyine": {"name": "Wikivoyage「Mawlamyine」", "url": "https://en.wikivoyage.org/wiki/Mawlamyine"},
 "wv_hsipaw": {"name": "Wikivoyage「Hsipaw」", "url": "https://en.wikivoyage.org/wiki/Hsipaw"},
 "wv_kalaw": {"name": "Wikivoyage「Kalaw」", "url": "https://en.wikivoyage.org/wiki/Kalaw"},
 "wv_chaung": {"name": "Wikivoyage「Chaung Tha」", "url": "https://en.wikivoyage.org/wiki/Chaung_Tha"},
 "seat61": {"name": "The Man in Seat 61「Train travel in Myanmar」", "url": "https://www.seat61.com/Burma.htm"},
}

BUS_YGN = {
 "where_to_buy": "ヤンゴン中央駅前のバスチケット売り場、泊まっているホテル・ゲストハウスのフロント、またはバス乗り場（バスターミナル）",
 "how": "ホテルのフロントに頼むと予約を代わりにしてくれることが多いです。ネット予約（英語）もできるバス会社があります。",
 "advance_needed": "事前に買うのがおすすめです（売り切れの心配があるため）。",
 "notes": [],
}
TRAIN = {
 "where_to_buy": "駅の切符売り場",
 "how": "駅の窓口で買います。",
 "advance_needed": None,
 "notes": [],
}

def ticket_for(route, op):
    f, t, title = route["from"], route["to"], op["title"]
    modes = " ".join(s.get("mode", "") for s in op["steps"])
    pair = {f, t}
    if "列車" in modes and "バス" not in modes:
        tk = dict(TRAIN); tk["notes"] = list(TRAIN["notes"]); tk["source"] = [SRC["guchi_kyaiktiyo"]] if "kyaiktiyo" in pair else [SRC["seat61"]]
        if pair == {"yangon", "mawlamyine"}:
            tk["advance_needed"] = "Wikivoyageによると、切符は出発の3日前から売り出されます。"
            tk["where_to_buy"] = "駅の切符売り場、または市内の切符売り場（downtown ticket office）"
            tk["source"] = [SRC["wv_mawlamyine"]]
        return tk
    if pair == {"yangon", "ngwe_saung"} and "直通" in title:
        return {"where_to_buy": "ヤンゴン中央駅前のバス会社オフィス、または泊まっているホテルのフロント",
                "how": "バス会社のオフィスで予約するか、ホテルのフロントに頼んで予約してもらいます。",
                "advance_needed": "直通バスは1日数本と少ないので、早めの予約がおすすめです。",
                "notes": ["帰り（グエサウン→ヤンゴン）は、ホテルのフロントか、バス停近くのバスチケットオフィスで予約できます。"],
                "source": [SRC["guchi_ngwe"]]}
    if (pair == {"yangon", "ngwe_saung"} and "パテイン" in title) or pair == {"yangon", "pathein"}:
        return {"where_to_buy": "ダゴン・エーヤー・ハイウェイ・バスステーションのオフィス",
                "how": "バス乗り場に着いたら、オフィスでチケットを買います。",
                "advance_needed": None,
                "notes": ["パテインからグエサウンへのミニバスの買い方は情報未確認です。"],
                "source": [SRC["guchi_ngwe"], SRC["guchi_pathein"]]}
    if f == "yangon" and ("バス" in modes):
        tk = dict(BUS_YGN); tk["notes"] = list(BUS_YGN["notes"])
        tk["source"] = [SRC["guchi_hpaan"], SRC["guchi_bagan"]]
        if t == "bagan":
            tk["advance_needed"] = "事前に買うのがおすすめです。人気の路線なので、早めに予約してください。"
            tk["source"] = [SRC["guchi_bagan"], SRC["wv_bagan"]]
        if t == "chaung_tha":
            tk["notes"].append("帰りのチケットは、ゲストハウスや村の人に聞いてみてください（Wikivoyage）。")
        return tk
    if pair == {"mandalay", "hsipaw"} and "バス" in title:
        return {"where_to_buy": "シーポー側：ナムトゥ通りのバス会社のチケットオフィス、または急行バスはシャン・マーケットのオフィス",
                "how": "ホテルでも手配してもらえます（追加料金なし）。",
                "advance_needed": "前日までに買うように、と出典に書かれています。",
                "notes": [], "source": [SRC["wv_hsipaw"]]}
    if pair == {"bagan", "kalaw"}:
        return {"where_to_buy": "カロー側：メイン道路沿いの「Shwe Nan San」旅行会社（近くがバス乗り場）",
                "how": "旅行会社でチケットを買えます。",
                "advance_needed": "いつも混んでいるので、できるだけ早く買うように、と出典に書かれています。",
                "notes": [], "source": [SRC["wv_kalaw"]]}
    return None

def stops_for(route, op):
    f, t = route["from"], route["to"]
    ids = []
    first = op["steps"][0] if op["steps"] else {}
    dep = (op.get("departure") or "") + " " + (first.get("depart") or "")
    modes = " ".join(s.get("mode", "") for s in op["steps"])
    if f == "yangon":
        if "アウンミンガラー" in dep: ids.append("stop_aung_mingalar")
        if "ダゴン・エーヤー" in dep: ids.append("stop_dagon_ayar")
        if "中央駅" in dep and "列車" in modes: ids.append("stop_yangon_central")
        if "スタジアム" in dep: ids.append("stop_aung_san_stadium")
        if "中央駅前" in dep and "チケット" in dep: ids.append("stop_yangon_central")
    if f == "mandalay":
        if "列車" in modes and "バス" not in modes: ids.append("stop_mandalay_station")
    # 重複を除く
    out = []
    for i in ids:
        if i in stop_ids and i not in out: out.append(i)
    return out

n_t = 0; n_s = 0
for r in d["routes"]:
    for op in r["options"]:
        tk = ticket_for(r, op)
        op["ticket"] = tk if tk else {"where_to_buy": None, "how": None, "advance_needed": None, "notes": [], "source": []}
        if tk: n_t += 1
        op["stops"] = stops_for(r, op)
        if op["stops"]: n_s += 1

d["stops"] = stops
d["meta"]["version"] = "1.1"
json.dump(d, open(PATH, "w"), ensure_ascii=False, indent=1)
total = sum(len(r["options"]) for r in d["routes"])
print("options", total, "with ticket", n_t, "with stops", n_s)
for r in d["routes"]:
    for op in r["options"]:
        if op["stops"]: print(r["from"], "->", r["to"], "|", op["title"], op["stops"])

# 追加調査データがあれば続けて統合する
if __name__ == "__main__" and os.path.exists(os.path.join(BASE, "data", "research", "routes_new.json")):
    subprocess.run([sys.executable, os.path.join(BASE, "merge_research.py")], check=True)

# 第16弾：ヤンゴン→バガン直通列車の運休解除と、払い戻しの注記。統合のあとに当てる。
_apply16 = os.path.join(BASE, "data", "research", "round16", "apply_round16.py")
if __name__ == "__main__" and os.path.exists(_apply16):
    subprocess.run([sys.executable, _apply16], check=True)

# 第18弾：独立した2つ目の出典が一致した不明を運行確認にする。第16弾のあとに当てる。
_apply18 = os.path.join(BASE, "data", "research", "round18", "apply_round18.py")
if __name__ == "__main__" and os.path.exists(_apply18):
    subprocess.run([sys.executable, _apply18], check=True)

# 第19弾：独立した2つ目の出典が一致した不明を運行確認にする。第18弾のあとに当てる。
_apply19 = os.path.join(BASE, "data", "research", "round19", "apply_round19.py")
if __name__ == "__main__" and os.path.exists(_apply19):
    subprocess.run([sys.executable, _apply19], check=True)

# 第21弾：新しい行き方が付いた路線の「見つからない」注記を外し、道の注意を足す。第19弾のあとに当てる。
_apply21 = os.path.join(BASE, "data", "research", "round21", "apply_round21.py")
if __name__ == "__main__" and os.path.exists(_apply21):
    subprocess.run([sys.executable, _apply21], check=True)

# 第22弾：新しい行き方が付いた路線の「見つからない」注記を外す。第21弾のあとに当てる。
_apply22 = os.path.join(BASE, "data", "research", "round22", "apply_round22.py")
if __name__ == "__main__" and os.path.exists(_apply22):
    subprocess.run([sys.executable, _apply22], check=True)

# 第23弾：2025〜2026年の情報がある路線の「見つからない」注記を外す。第22弾のあとに当てる。
_apply23 = os.path.join(BASE, "data", "research", "round23", "apply_round23.py")
if __name__ == "__main__" and os.path.exists(_apply23):
    subprocess.run([sys.executable, _apply23], check=True)

# 第23弾追記：ハットリくん調査E。第23弾のあとに当てる。
_apply23b = os.path.join(BASE, "data", "research", "round23b", "apply_round23b.py")
if __name__ == "__main__" and os.path.exists(_apply23b):
    subprocess.run([sys.executable, _apply23b], check=True)

# 第23弾追記：Facebookで新しい投稿がなかった22路線への注記。
_apply23c = os.path.join(BASE, "data", "research", "round23c", "apply_round23c.py")
if __name__ == "__main__" and os.path.exists(_apply23c):
    subprocess.run([sys.executable, _apply23c], check=True)

# 第23弾追記：ハットリくん調査Eの出典と残りの路線。
_apply23d = os.path.join(BASE, "data", "research", "round23d", "apply_round23d.py")
if __name__ == "__main__" and os.path.exists(_apply23d):
    subprocess.run([sys.executable, _apply23d], check=True)

# 第23弾追記：ハットリくん調査F。
_apply23e = os.path.join(BASE, "data", "research", "round23e", "apply_round23e.py")
if __name__ == "__main__" and os.path.exists(_apply23e):
    subprocess.run([sys.executable, _apply23e], check=True)

# 第24弾：主な町30とハットリくん調査G。
_apply24g = os.path.join(BASE, "data", "research", "round24g", "apply_round24g.py")
if __name__ == "__main__" and os.path.exists(_apply24g):
    subprocess.run([sys.executable, _apply24g], check=True)

# 第24弾追記：出典の修正と飛行機・会社別の行き方。
_apply24h = os.path.join(BASE, "data", "research", "round24h", "apply_round24h.py")
if __name__ == "__main__" and os.path.exists(_apply24h):
    subprocess.run([sys.executable, _apply24h], check=True)

# 第24弾追記：ハットリくん調査H。
_apply24i = os.path.join(BASE, "data", "research", "round24i", "apply_round24i.py")
if __name__ == "__main__" and os.path.exists(_apply24i):
    subprocess.run([sys.executable, _apply24i], check=True)

# APIボブ磨き：会社別の外国人カードを高速バスカードにまとめる。
_apply25bob = os.path.join(BASE, "data", "research", "round25bob", "apply_round25bob.py")
if __name__ == "__main__" and os.path.exists(_apply25bob):
    subprocess.run([sys.executable, _apply25bob], check=True)
