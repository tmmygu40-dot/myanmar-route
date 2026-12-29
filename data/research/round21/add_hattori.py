#!/usr/bin/env python3
import json
from pathlib import Path

CHECKED = "2026-12-29"
p = Path("/workspace/myanmar-route-research21/routes_new.json")
data = json.loads(p.read_text())

def src(name, url, date):
    return {"name": name, "url": url, "checked": CHECKED, "date": date}

FB_HILUX = src("ハットリくん確認：Facebook投稿（2026年11月1日）。モンユワ→タウンドウィンジーのハイラックス、2026年11月4日から運行", "https://www.facebook.com/aye.nyein.163338/posts/pfbid0326DiZ1wYRLLYguqfdwmo4EwCc8wLp4XBHwS2X9Ax5Agxf6fU9EhQtSaF48HUzcvVl", "2026-11-01")
MAUNG = src("ハットリくん確認：Take Your Backpack「Maungmagan Beach」（2026年12月14日更新）", "https://www.takeyourbackpack.com/backpacking-in-myanmar/visit-maungmagan-beach/", "2026-12-14")
DETOUR = src("ハットリくん確認：Facebook投稿（2026年12月3日）。ヤンゴン〜モンユワ〜ガンゴー〜ハカ〜カレーの迂回バス", "https://www.facebook.com/permalink.php?story_fbid=pfbid0cxGQhmJP2hD6CqQtwaS3v9RxgjRq7sa7giV9mwkanzYbJTTSWXDFkXHVJQ4yZJCkl&id=100064792443756", "2026-12-03")

def opt(title, frm, to, mode, fare, time, depart, notes, sources, status, caution=None):
    o = {
        "title": title,
        "steps": [{"from": frm, "to": to, "mode": mode, "fare": fare, "time": time, "depart": depart}],
        "fare": fare, "time": time, "departure": depart,
        "notes": notes, "sources": sources, "status": "目安", "checked": CHECKED,
        "verification_status": status, "flag": "new",
    }
    if caution:
        o["caution"] = caution
    if status == "運休/危険":
        o["warning_reasons"] = [caution or "危険な地域を通るとの情報があります。"]
        o["corrections"] = [{"text": caution or "危険な地域を通るとの情報があります。", "verification_status": "運休/危険", "sources": sources, "checked": CHECKED}]
    return o

extra = [
  {"from": "monywa", "to": "taungdwingyi", "both": False, "flag": "new", "options": [
    opt("ハイラックス（モンユワ→タウンドウィンジー）", "モンユワ", "タウンドウィンジー", "ハイラックス", "料金の記載なし", "時間の記載なし", "モンユワ",
        ["ハットリくん確認。Facebook投稿（2026年11月1日）では、モンユワ→タウンドウィンジーのハイラックスが2026年11月4日から運行する、とあります。",
         "時刻・料金・電話は読み取れませんでした。Facebookの投稿なので、不明のままです。"],
        [FB_HILUX], "不明")
  ]},
  {"from": "dawei", "to": "maungmagan", "both": False, "flag": "new", "options": [
    opt("乗り合いピックアップ・バイクタクシー（ダウェイ→マウンマガン）", "ダウェイ", "マウンマガンビーチ", "乗り合いピックアップ・バイクタクシー", "料金の記載なし", "約30〜40分", "ダウェイ",
        ["ハットリくん確認。Take Your Backpack（2026年12月14日更新）は、ダウェイからマウンマガンへ乗り合いピックアップかバイクタクシーで約30〜40分、と書いています。",
         "出典は1つなので不明です。時間は目安です。"],
        [MAUNG], "不明")
  ]},
  {"from": "yangon", "to": "hakha", "both": False, "flag": "new", "options": [
    opt("迂回バス（ヤンゴン〜モンユワ〜ガンゴー〜ハカ〜カレー）※危険", "ヤンゴン", "ハカ方面（カレーへの迂回）", "バス", "400,000チャット", "3泊4日", "18:00発",
        ["ハットリくん確認。Facebook投稿（2026年12月3日）では、12月6日からヤンゴン〜モンユワ〜ガンゴー〜ハカ〜カレーの迂回バスがあり、料金400,000チャット、3泊4日、18時発、とあります。",
         "チン州を通る道です。安全な行き方としては載せません。危険の表示のままです。",
         "Facebookの投稿なので、内容は不明として扱い、危険の表示は外しません。"],
        [DETOUR], "運休/危険",
        "チン州を通る迂回バスです。危険な地域を通るため、安全な行き方ではありません。")
  ]},
]
existing = {(r["from"], r["to"]) for r in data["routes"]}
for r in extra:
    if (r["from"], r["to"]) not in existing:
        data["routes"].append(r)

AUNG = src("Arrivals Desk「Aung Mingalar Bus Station」（2026年10月30日更新）", "https://arrivalsdesk.com/en/myanmar/bus-stations-ports/aung-mingalar-bus-station/", "2026-10-30")
FAMOUS = src("Famous Traveller公式予約 ヤンゴン→タウンジー（アウンミンガラー発、エーダヤー着）", "https://famoustravellerinternational.com/bus/route-details/615/184383/Yangon/Taunggyi?departureDate=2026-10-23&passenger=local&seat=1&tabKey=sector_68R5Rz3nC0TM", "2026-10-23")
DVB = src("DVB「ရန်ကုန်-ပုသိမ် ယာဉ်စီးခဈေး တက်လာသဖြင့် ခရီးသွားများ အခက်ကြုံ」（2026年4月2日）", "https://burmese.dvb.no/post/968538", "2026-04-02")
SHWE = src("Shwe Mandalar公式予約 マンダレー→ヤンゴン（2026年12月30日発の掲載）", "https://shwemandalarexpress.com.mm/buses/Mandalay/Yangon?departureDate=2026-12-30&passenger=local&seat=1", "2026-12-30")
GNLM_AUNG = src("Global New Light of Myanmar「Aungmingala Terminal handles 7,000 commuters daily」（2025年8月27日）", "https://www.gnlm.com.mm/aungmingala-terminal-handles-7000-commuters-daily/", "2025-08-27")

def cp(id_, title, text, source, date, applies):
    return {"id": id_, "title_ja": title, "text_ja": text, "source": source, "date": date, "checked": CHECKED, "applies_to": applies}

data["common_problems"] = [
  cp("terminal_aung_mingalar", "ターミナル案内：アウンミンガラー（ヤンゴン）",
     "ヤンゴンの長距離バスターミナルです。マンダレー、バガン、ネピドー、タウンジー、インレー方面の夜行バスが多く、モーラミャイン方面は朝の便があります。案内にある会社はJJ Express、Elite、Mandalar Minnなどです。市内中心部（スーレー）からタクシーやGrabで60〜90分、約15,000〜20,000チャット（目安）。Famous Travellerのヤンゴン→タウンジーは、アウンミンガラー発、タウンジーのエーダヤー着です。市内バス36番・200チャットという案内は、このページでは確認できませんでした。215路線・1,566台という2026年3月の数字も、今回は確認できていません。2025年8月27日のGNLMは、約120路線・490台と書いています。",
     AUNG, "2026-10-30", "ヤンゴン発の北・東方面の長距離バス"),
  cp("terminal_dagon_ayeyar", "ターミナル案内：ダゴン・エーヤー（ラインタヤー、ヤンゴン）",
     "デルタ方面・パテイン方面の長距離バスが使うターミナルです。DVB（2026年4月2日）は、ラインタヤーの長距離バスターミナルに触れていて、ヤンゴン〜パテインの運賃は普段12,000チャットから、2026年3月の第2週以降は25,000チャットになった、切符は3〜5日前に買う必要がある、と書いています。103路線・724台という数字は、今回は確認できていません。",
     DVB, "2026-04-02", "ヤンゴン発のパテイン・デルタ方面"),
  cp("terminal_kywe_se_kan", "ターミナル案内：チェーセーカン（チャンミャターズィ、マンダレー）",
     "Shwe Mandalar公式予約の2026年12月30日発の掲載では、マンダレー→ヤンゴンの便が「Chan Mya Shwe Pyi Highway Station」から出ています。16:00発のスタンダードは45,000〜50,000チャットです。ピィヂーマッシンは別のターミナルではなく、チェーセーカンの場所の呼び名、というハットリくんの整理です。ほかの会社が同じターミナルを使うことと、ティーリマンダレーの2026年情報は、今回は確認できていません。",
     SHWE, "2026-12-30", "マンダレー発の長距離バス"),
  cp("terminal_aye_thar_yar", "ターミナル案内：エーダヤー（タウンジー）",
     "Famous Traveller公式の経路詳細（2026年10月23日発のページ）では、ヤンゴンのアウンミンガラーを19:00に出て、タウンジーのエーダヤーに着く便があります。所要13時間、60,000チャット、売り切れ表示でした。2026年12月30日発の一覧では、ヤンゴン→タウンジーの20:00発VIP（ニャウンシュエ）が70,000チャットで、こちらもアウンミンガラー発です。",
     FAMOUS, "2026-10-23", "ヤンゴン〜タウンジーのバス"),
  cp("terminal_unknown", "ターミナル案内：2026年の情報が見つからない所",
     "ティーラワ側の長距離ターミナル、モーラミャイン・パテイン・マグウェの地元ターミナルは、2026年の情報が見つかりませんでした。会社ごとの乗り場番号も、見つかった資料にはありません。分かる範囲は、ターミナル名、方面、主な会社です。ピィの到着は「Pyay Highway Bus Station」という案内がありましたが、ページを開けず確認できませんでした。",
     AUNG, "2026-10-30", "ターミナル全般"),
]

problems = [
  ("scam_ticket", "切符の詐欺に注意", "ネットに出ている番号へ送金するチケット詐欺の投稿があります。公式の窓口か公式アプリで払ってください。知らない番号には送らないでください。ハットリくん確認。Facebookの投稿なので不明です。",
   src("ハットリくん確認：Facebook投稿（2026年10月24日）ヤンゴン〜タウンジーのチケット詐欺", "https://www.facebook.com/tinaungmoe123/posts/pfbid02ssBk7Qrxua9w2QzoVdbsdhZNvU7L7q4MbgkgWdjszqb1UuYWBT9pNJ9tZMdPXjf6l", "2026-10-24"),
   "2026-10-24", "長距離バスの切符"),
  ("scam_mandalar", "会社名を使ったチケット詐欺", "Mandalar Minの名前を使ったチケット詐欺で、105,000チャットを失った、という投稿があります。公式窓口以外では払わないでください。ハットリくん確認。Facebookの投稿なので不明です。",
   src("ハットリくん確認：Facebook投稿（2026年3月3日）Mandalar Min名義のチケット詐欺", "https://www.facebook.com/shwe.yee.101358/posts/pfbid04A11Bpj2ouQaPtmqCzcv1c5dRKz9bsixKfLyzEHStfYMrjrezZwZZFoJJvD116gxl", "2026-03-03"),
   "2026-03-03", "長距離バスの切符"),
  ("pay_before_info", "時刻を聞く前に支払いを求められることがある", "マンダレーのMandalar Minカウンターで、時刻表を見る前にKPayでの支払いを求められた、という投稿があります。ハットリくん確認。Facebookの投稿なので不明です。",
   src("ハットリくん確認：Facebook投稿（2026年10月15日）時刻表の前に支払い要求", "https://www.facebook.com/permalink.php?story_fbid=pfbid02U7VgowCqT6Sp1QU6PNUdzS4LSnWQDNbJdY66bDtnVXEJoyhDLW8394mTXFaxeC4Yl&id=61595043039243", "2026-10-15"),
   "2026-10-15", "マンダレーのバス窓口"),
  ("bago_center", "バゴーではバスが市の中心に入らないことがある", "ヤンゴン〜バゴーのバスは市の中心に入らず、ピックアップや三輪に乗り換える、という投稿があります。ハットリくん確認。Facebookの投稿なので不明です。",
   src("ハットリくん確認：Facebook投稿（2026年7月12日）ヤンゴン〜バゴー", "https://www.facebook.com/groups/396119681225734/permalink/2276862213151462/", "2026-07-12"),
   "2026-07-12", "ヤンゴン〜バゴー"),
  ("foreigner_counter", "電話では大丈夫でも、窓口で外国人を断ることがある", "ヤンゴン〜バゴーで、電話では大丈夫と言われたのに、窓口で外国人を断られた、という投稿があります。ハットリくん確認。Facebookの投稿なので不明です。",
   src("ハットリくん確認：Facebookグループ投稿（2026年1月31日）外国人の窓口拒否", "https://www.facebook.com/groups/753280981443923/permalink/25126091607069521/", "2026-01-31"),
   "2026-01-31", "ヤンゴン〜バゴー"),
  ("cargo_delay", "荷物の積み込みで何時間も遅れることがある", "マンダレー行きのバスが、荷物をたくさん積んだため何時間も遅れた、という投稿があります。ハットリくん確認。Facebookの投稿なので不明です。",
   src("ハットリくん確認：Facebook投稿（2026年11月15日）貨物積載による遅延", "https://www.facebook.com/pyayewa.panwaithi/posts/pfbid02LADCRSzLoCWWnCbhsiwR8LUK76fWzHHfMnrVJBJBySXAJUBP9nxAyJpWRV4WWLmVl", "2026-11-15"),
   "2026-11-15", "マンダレー行きのバス"),
  ("departure_unknown", "出発時刻が分からないことがある", "モーラミャイン〜ヤンゴンで、出発時刻が分からない、という投稿があります。ハットリくん確認。Facebookの投稿なので不明です。",
   src("ハットリくん確認：Facebookグループ投稿（2026年12月12日）出発時刻が分からない", "https://www.facebook.com/groups/692984985234256/permalink/1655286692337409/", "2026-12-12"),
   "2026-12-12", "モーラミャイン〜ヤンゴン"),
]
for item in problems:
    data["common_problems"].append(cp(*item))

p.write_text(json.dumps(data, ensure_ascii=False, indent=1))
print("routes", len(data["routes"]), "common", len(data["common_problems"]))
