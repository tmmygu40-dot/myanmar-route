import json
F=json.load(open('findings.json'))
S=F['sources']
def sme(a,b):
    k=f'sme_{a}_{b}'.lower().replace(' ','_')
    S[k]={"name":f"Shwe Mandalar Express 予約サイト検索結果 {a}→{b}（2026-12-30 発、2026-12-29 確認）","url":f"https://shwemandalarexpress.com.mm/buses/{a}/{b}?departureDate=2026-12-30&passenger=local&seat=1","date":"2026-12-29"}
    return k
def mm(a,b):
    k=f'mm_{a}_{b}'.lower()
    S[k]={"name":f"Mandalar Minn Express 予約サイト検索結果 {a}→{b}（2026-12-30 発、2026-12-29 確認）","url":"https://www.mandalarminn.com.mm/","date":"2026-12-29"}
    return k
S['mm_routes']={"name":"Mandalar Minn Express 公式 Routes ページ（Copyright © 2026）","url":"https://www.mandalarminn.com.mm/page/routes"}
S['wiki_myingyan']={"name":"ミャンマー語版ウィキペディア「မြင်းခြံမြို့」（日付なし）","url":"https://my.wikipedia.org/wiki/မြင်းခြံမြို့"}
S['wiki_kyaukse']={"name":"ミャンマー語版ウィキペディア「ကျောက်ဆည်မြို့」（日付なし）","url":"https://my.wikipedia.org/wiki/ကျောက်ဆည်မြို့"}
S['wiki_mogok']={"name":"ミャンマー語版ウィキペディア「မိုးကုတ်မြို့」（日付なし）","url":"https://my.wikipedia.org/wiki/မိုးကုတ်မြို့"}
S['wiki_madaya']={"name":"ミャンマー語版ウィキペディア「မတ္တရာမြို့」（日付なし）","url":"https://my.wikipedia.org/wiki/မတ္တရာမြို့"}
S['wiki_wundwin']={"name":"ミャンマー語版ウィキペディア「ဝမ်းတွင်းမြို့」（日付なし）","url":"https://my.wikipedia.org/wiki/ဝမ်းတွင်းမြို့"}
S['wiki_yamethin']={"name":"ミャンマー語版ウィキペディア「ရမည်းသင်းမြို့」（日付なし）","url":"https://my.wikipedia.org/wiki/ရမည်းသင်းမြို့"}
S['wiki_pyawbwe']={"name":"ミャンマー語版ウィキペディア「ပျော်ဘွယ်မြို့」（日付なし）","url":"https://my.wikipedia.org/wiki/ပျော်ဘွယ်မြို့"}
S['wiki_tada_u']={"name":"ミャンマー語版ウィキペディア「တံတားဦးမြို့」（日付なし）","url":"https://my.wikipedia.org/wiki/တံတားဦးမြို့"}
S['wiki_chauk']={"name":"ミャンマー語版ウィキペディア「ချောက်မြို့」（日付なし）","url":"https://my.wikipedia.org/wiki/ချောက်မြို့"}
S['wiki_tdg']={"name":"ミャンマー語版ウィキペディア「တောင်တွင်းကြီးမြို့」（日付なし）","url":"https://my.wikipedia.org/wiki/တောင်တွင်းကြီးမြို့"}
S['wiki_yeu']={"name":"ミャンマー語版ウィキペディア「ရေဦးမြို့」（日付なし）","url":"https://my.wikipedia.org/wiki/ရေဦးမြို့"}
S['wiki_kanbalu']={"name":"ミャンマー語版ウィキペディア「ကန့်ဘလူမြို့」（日付なし）","url":"https://my.wikipedia.org/wiki/ကန့်ဘလူမြို့"}
S['wiki_mingin']={"name":"ミャンマー語版ウィキペディア「မင်းကင်းမြို့」（日付なし）","url":"https://my.wikipedia.org/wiki/မင်းကင်းမြို့"}
S['wiki_thayet']={"name":"ミャンマー語版ウィキペディア「သရက်မြို့」（日付なし）","url":"https://my.wikipedia.org/wiki/သရက်မြို့"}
S['wiki_aunglan']={"name":"ミャンマー語版ウィキペディア「အောင်လံမြို့」（日付なし）","url":"https://my.wikipedia.org/wiki/အောင်လံမြို့"}
S['wiki_singu']={"name":"ミャンマー語版ウィキペディア「စဉ့်ကူးမြို့」（日付なし）","url":"https://my.wikipedia.org/wiki/စဉ့်ကူးမြို့"}
S['bni_rail']={"name":"BNI「Modernized Yangon to Mandalay rail service launches」（2026-05-11）","url":"https://www.bnionline.net/en/news/modernized-yangon-mandalay-rail-service-launches-amid-deepening-economic-turmoil","date":"2026-05-11"}
S['bni_mogok']={"name":"BNI「Rising bus fares cause hardships for Mogok residents trying to flee」（2025-11-06）","url":"https://www.bnionline.net/en/news/rising-bus-fares-cause-hardships-mogok-residents-trying-flee","date":"2025-11-06"}
S['eleven_singu']={"name":"Eleven Media「Military reasserts control over Mandalay-Madaya-Singu-Thabeikkyin route」（2026-01-02）","url":"https://elevenmyanmar.com/news/military-reasserts-control-over-mandalay-madaya-singu-thabeikkyin-route","date":"2026-01-02"}
S['gnlm_bridge']={"name":"GNLM「Free river transport offered amid bridge damage in Mandalay and Sagaing」（2025-04-04）","url":"https://www.gnlm.com.mm/free-river-transport-offered-amid-bridge-damage-in-mandalay-and-sagaing/","date":"2025-04-04"}
S['mofa']={"name":"外務省 海外安全ホームページ ミャンマー危険情報（2026-12-24）","url":"https://www.anzen.mofa.go.jp/info/pcinfectionspothazardinfo_018.html","date":"2026-12-24"}
S['wv_mandalay']={"name":"Wikivoyage「Mandalay」（古い情報）","url":"https://en.wikivoyage.org/wiki/Mandalay"}
S['travelfish_mdy']={"name":"Travelfish「How to get to Mandalay」（日付なし・古い情報）","url":"https://www.travelfish.org/transport/burma_myanmar/central_burma_myanmar/mandalay_region/mandalay/all"}
S['bni_kalewa']={"name":"BNI「Junta pushes offensive along Monywa–Kalewa Road」（2026-06-26）","url":"https://www.bnionline.net/en/news/junta-pushes-offensive-along-monywa-kalewa-road","date":"2026-06-26"}

NRC="予約サイトの表示に「Please bring your NRC」（国民登録証を持参）とある。"
DUR="表示の所要時間・到着予定は路線全体（終点まで）の可能性があり、この町で降りる時刻とは限らない。途中の町での乗車時刻も、表示の出発時刻（始発地の時刻）と違う可能性がある。"

def opt(title, fare, time, departure, notes, sources, vs, ticket=None, caution=None):
    o={"title":title,"fare":fare,"time":time,"departure":departure,"notes":notes,"sources":sources,"verification_status":vs}
    if ticket: o['ticket']=ticket
    if caution: o['caution']=caution
    return o

def tk_online(src, where):
    return {"where_to_buy":where,"how":"バス会社の予約サイトで空席を見て選べる（2026-12-29確認）。","advance_needed":None,"notes":"売り切れ表示の便もある。", "source":[src]}

routes=[]
# Kyaukse
routes.append({"from":"yangon","to":"kyaukse","both":True,"options":[
 opt("高速バス（Shwe Mandalar Express）","目安 40,000〜65,000チャット（2026-12-30発の表示）","表示 9時間30分〜16時間（路線全体の可能性）","ヤンゴン アウンミンガラー・ハイウェイ・バスステーション（一部便は表示なし）",
  ["2026-12-30発の検索：08:00 VIP 60,000〜65,000チャット（売り切れ）、13:30 Scania Standard 45,000〜50,000チャット（アウンミンガラー発）、18:30 Scania Standard 40,000〜45,000チャット（アウンミンガラー発）。",
   "経路表示：Yangon-Meiktila-Kyaukse-Mandalay、および各町に停まる便。チャウッセーは途中の町。", NRC, DUR],
  [sme('Yangon','Kyaukse')], "運行確認", tk_online(sme('Yangon','Kyaukse'),"Shwe Mandalar Express の予約サイト、またはバス会社の窓口")),
 opt("高速バス（Mandalar Minn Express）","目安 45,000チャット（2026-12-30発の表示）","表示 9時間30分（路線全体の可能性）",None,
  ["2026-12-30発の検索：08:00 と 19:00、Standard Scania、45,000チャット。経路 Yangon-Meiktila-Wundwin-Kume-Kyaukse-Sintgaing-Myitnge-Mandalay。",
   "帰り（チャウッセー→ヤンゴン）も同じ日に表示あり。表示の出発時刻はマンダレー始発の時刻と同じなので、チャウッセーでの乗車時刻とは限らない。", DUR],
  [mm('Yangon','Kyaukse'), mm('Kyaukse','Yangon')], "運行確認"),
]})
routes.append({"from":"mandalay","to":"kyaukse","both":True,"options":[
 opt("鉄道（ヤンゴン〜マンダレー線）",None,None,None,
  ["チャウッセーはヤンゴン〜マンダレー鉄道の駅で、鉄道距離でマンダレーから27マイル（ミャンマー語版ウィキペディア、日付なし）。",
   "2026年5月の報道：ヤンゴン〜マンダレーの新しい急行（5列車・6列車）の停車駅にチャウッセーが含まれる。1等34,000チャット、アッパー48,000チャットはヤンゴン〜マンダレー全区間の料金で、チャウッセーまでの料金ではない。",
   "マンダレー〜チャウッセーのバスについて、予約サイトでは2026-12-30発の便は表示されなかった（便がないとは限らない）。"],
  ['wiki_kyaukse','bni_rail'], "古い情報")
]})

# Wundwin
routes.append({"from":"yangon","to":"wundwin","both":True,"options":[
 opt("高速バス（途中下車）","目安 45,000〜50,000チャット（2026-12-30発の表示）","表示 16時間（路線全体の可能性）","ヤンゴン アウンミンガラー・ハイウェイ・バスステーション",
  ["Shwe Mandalar：2026-12-30発 13:30 Scania Standard、45,000〜50,000チャット。経路に Meiktila-Wundwin-Kume-Kyaukse が含まれる。",
   "帰り Wundwin→Yangon は 19:00、Wundwin Highway Bus Station 発と表示、45,000〜50,000チャット。", DUR],
  [sme('Yangon','Wundwin')], "運行確認"),
 opt("高速バス（Mandalar Minn Express）","目安 45,000チャット（2026-12-30発の表示）","表示 9時間30分（路線全体の可能性）",None,
  ["2026-12-30発：08:00 と 19:00、45,000チャット。経路に Wundwin が含まれる。帰りも表示あり。", DUR],
  [mm('Yangon','Wundwin'), mm('Wundwin','Yangon')], "運行確認"),
]})

# Pyawbwe
routes.append({"from":"yangon","to":"pyawbwe","both":True,"options":[
 opt("高速バス（Mandalar Minn Express）","目安 40,000チャット（2026-12-30発の表示）","表示 9時間30分〜10時間（路線全体の可能性）",None,
  ["2026-12-30発：09:00 と 19:30、Standard Higer、40,000チャット。経路 Yangon-Yamethin-Pyawbwe-Meiktila。",
   "帰り Pyawbwe→Yangon も表示あり（経路 Meiktila-Pyawbwe-Yamethin-Yangon、40,000チャット）。", DUR],
  [mm('Yangon','Pyawbwe'), mm('Pyawbwe','Yangon')], "運行確認"),
 opt("高速バス（Shwe Mandalar Express、タウンジー方面の便）","目安 67,000〜72,000チャット（2026-12-30発の表示）","表示 9時間（路線全体の可能性）","ヤンゴン アウンミンガラー・ハイウェイ・バスステーション",
  ["2026-12-30発：19:00 VIP、売り切れ。経路 Yangon-Pyawbwe-Kalaw-Aungpan-Heho-Shwe Nyaung-Taunggyi。ピョーベで降りられるかは表示からは確定できない。", DUR],
  [sme('Yangon','Pyawbwe')], "不明"),
]})

# Yamethin
routes.append({"from":"yangon","to":"yamethin","both":True,"options":[
 opt("高速バス（Mandalar Minn Express）","目安 40,000チャット（2026-12-30発の表示）","表示 9時間30分〜10時間（路線全体の可能性）",None,
  ["2026-12-30発：09:00 と 19:30、Standard Higer、40,000チャット。経路 Yangon-Yamethin-Pyawbwe-Meiktila。",
   "帰り Yamethin→Yangon：07:30 と 18:00、40,000チャット。表示時刻は始発（メイクテーラ）の時刻の可能性がある。", DUR,
   "予約サイト1社のみの確認なので「不明」。"],
  [mm('Yangon','Yamethin'), mm('Yamethin','Yangon')], "不明"),
 opt("鉄道（ヤンゴン〜マンダレー線）",None,None,None,
  ["ヤメティンはヤンゴン〜マンダレー鉄道と道路の通る町（ミャンマー語版ウィキペディア、日付なし）。",
   "2026年5月の報道：ヤンゴン〜マンダレーの新しい急行の停車駅にヤメティンが含まれる。料金は全区間のもので、ヤメティンまでの料金ではない。"],
  ['wiki_yamethin','bni_rail'], "古い情報"),
]})

# Meiktila links
routes.append({"from":"yangon","to":"meiktila","both":True,"flag":"correction","options":[
 opt("高速バス（2026-12-30発の予約サイト表示）","目安 40,000〜55,000チャット（2026-12-30発）", "目安 6時間30分〜（便による）","ヤンゴン アウンミンガラー・ハイウェイ・バスステーション",
  ["Shwe Mandalar：08:00 VIP 50,000〜55,000（売り切れ）、13:30 Scania 45,000〜50,000、18:30 Scania 40,000〜45,000、20:00 VIP 50,000〜55,000。表示所要 6時間30分〜9時間。",
   "Mandalar Minn：08:00 Scania 45,000（表示6時間30分）、08:30 VIP 50,000（表示7時間30分）、ほかにヤメティン・ピョーベ経由の便 40,000チャット。",
   "2社の予約サイトで同じ日の便が出ている。"],
  [sme('Yangon','Meiktila'), mm('Yangon','Meiktila'), mm('Meiktila','Yangon')], "運行確認"),
]})

# Pakokku / Monywa links from Yangon
routes.append({"from":"yangon","to":"pakokku","both":True,"options":[
 opt("高速バス（Shwe Mandalar Express）","目安 47,000〜70,000チャット（2026-12-30発の表示）","表示 11時間30分","ヤンゴン発（一部便はアウンミンガラーと表示）",
  ["2026-12-30発：07:00 VIP 65,000〜70,000（残席あり）、18:30 VIP 65,000〜70,000（売り切れ）、19:00 Scania 47,000〜52,000（売り切れ）。経路 Yangon-Kyaukpadaung-Bagan/Nyaung-U-Pakokku。",
   "帰り Pakokku→Yangon も表示あり（Pakokku Highway Bus Station 発）。予約サイト1社のみなので「不明」。",
   "Mandalar Minn の予約サイトでは同じ日のヤンゴン〜パコック便は表示されなかった。"],
  [sme('Yangon','Pakokku'), sme('Pakokku','Yangon')], "不明"),
]})
routes.append({"from":"yangon","to":"monywa","both":True,"options":[
 opt("高速バス（Shwe Mandalar Express）","目安 50,000〜55,000チャット（2026-12-30発の表示）","表示 14時間","ヤンゴン アウンミンガラー・ハイウェイ・バスステーション",
  ["2026-12-30発：17:00 Scania Standard、50,000〜55,000チャット。経路 Yangon-Mandalay-Monywa。",
   "帰り Monywa→Yangon：14:00、Monywa Highway Bus Station 発、50,000〜55,000チャット。予約サイト1社のみなので「不明」。"],
  [sme('Yangon','Monywa'), sme('Monywa','Yangon')], "不明"),
]})

# Myingyan
routes.append({"from":"yangon","to":"myingyan","both":False,"options":[
 opt("高速バス（Mandalar Minn Express の路線一覧）",None,None,None,
  ["Mandalar Minn 公式の路線一覧に「Yangon | Mahlaing | Taungtha | Myingan」がある。ミャインジャン（Myingan）へ向かう路線として載っている。",
   "日付のある時刻・料金は確認できていない。予約サイトの行き先一覧にはミャインジャンが出てこない。"],
  ['mm_routes'], "不明"),
]})
routes.append({"from":"myingyan","to":"thazi","both":True,"options":[
 opt("鉄道（タジー〜ミャインジャン線）",None,None,None,
  ["ミャインジャンは、メイクテーラ地区のタジーから分かれるタジー〜ミャインジャン鉄道の終点（ミャンマー語版ウィキペディア、日付なし）。",
   "ミャインジャンからナトジーを経てパレイッ駅へ行く鉄道の記載もある。今も旅客列車が走っているか、時刻・料金は未確認。"],
  ['wiki_myingyan'], "古い情報"),
]})

# Mogok
routes.append({"from":"mandalay","to":"mogok","both":True,"options":[
 opt("バス", "目安 1人 800,000チャット（2025年11月の報道。非常に高い時期の金額）", None, None,
  ["2025年11月の報道：モゴックからマンダレーまでのバス料金が1人800,000チャットになっていた。それでも1日約20本のバスがモゴックを出ていたという。",
   "当時はモゴック〜モーメイク道路からタカウン、チャニャッ村を通ってマンダレーへ向かっていた。",
   "道路距離はマンダレーまで128マイル（ミャンマー語版ウィキペディア）。鉄道・水路・空港はない。",
   "外務省（2026-12-24）：モーゴック地区は戒厳令が解除された地区として挙げられているが、周辺情勢は変わりやすい。"],
  ['bni_mogok','wiki_mogok','mofa'], "古い情報",
  caution="戦闘や検問の影響で、運行・料金が大きく変わることがある。出発前に現地で確認。"),
]})

# Madaya / Singu
routes.append({"from":"mandalay","to":"madaya","both":True,"options":[
 opt("道路・鉄道",None,None,None,
  ["マダヤからマンダレーへ鉄道が通じ、シュエタウン運河沿いに道路もある（ミャンマー語版ウィキペディア、日付なし）。バスの便・料金は未確認。",
   "2026年1月の報道：マンダレー〜マダヤ〜シングー〜タベイッキンの道は、軍が再び支配して再開したとされている。"],
  ['wiki_madaya','eleven_singu'], "古い情報"),
]})
routes.append({"from":"mandalay","to":"singu","both":True,"options":[
 opt("道路（マダヤ経由）",None,None,None,
  ["シングーはエーヤワディー川東岸で、昔からマンダレー〜バモーの船の小さな寄港地だった（ミャンマー語版ウィキペディア、日付なし）。",
   "2026年1月の報道：マンダレー〜マダヤ〜シングー〜タベイッキンの道が再開したとされている。バスの料金・時刻は未確認。",
   "外務省（2026-12-24）：スィンクー（シングー）地区は戒厳令が解除された地区として挙げられている。"],
  ['wiki_singu','eleven_singu','mofa'], "古い情報"),
]})

# Tada-U
routes.append({"from":"mandalay","to":"tada_u","both":True,"options":[
 opt("マンダレー国際空港への道",None,None,None,
  ["タダウーの町の近くにマンダレー国際空港がある（ミャンマー語版ウィキペディア）。",
   "Wikivoyage：空港はマンダレー中心部から南へ約35km、タダウーにある。空港へのタクシーは約15,000チャット（2017年9月）、乗り合いバスは4,000チャットという古い記載。タダウーの町で降りる便かどうかは書かれていない。"],
  ['wiki_tada_u','wv_mandalay'], "古い情報"),
]})

# Taungdwingyi
routes.append({"from":"magway","to":"taungdwingyi","both":True,"options":[
 opt("道路・鉄道",None,None,None,
  ["タウンドウィンジーから西へマグウェまで82km、南へピィまで162km、東へネピドー・ピンマナまで68kmの道路がある（ミャンマー語版ウィキペディア、日付なし）。",
   "ピンマナ〜チャウパダウンの鉄道が町を通り、マグウェへの鉄道もある、と書かれている。バスの便・料金は未確認。"],
  ['wiki_tdg'], "古い情報"),
]})

# Ye-U
routes.append({"from":"ye_u","to":"monywa","both":True,"options":[
 opt("バス（アウンヤダナ・バス協会）",None,None,None,
  ["イェーウーを拠点とするアウンヤダナ（အောင်ရတနာ）バス協会が、イェーウー〜モンユワ〜マンダレー、イェーウー〜シュエボ〜マンダレー、イェーウー〜ヤンゴンなどを往復している、と書かれている（ミャンマー語版ウィキペディア、日付なし）。",
   "キンウー〜イェーウーの短い列車もある、との記載。時刻・料金は未確認。",
   "外務省（2026-12-24）：イェーウー地区は戒厳令が解除された地区として挙げられている。"],
  ['wiki_yeu','mofa'], "古い情報"),
]})
routes.append({"from":"ye_u","to":"shwebo","both":True,"options":[
 opt("バス（イェーウー〜シュエボ〜マンダレー）",None,None,None,
  ["イェーウーから東へキンウー、シュエボへ道路が通じる。アウンヤダナ・バス協会のイェーウー〜シュエボ〜マンダレー便の記載がある（日付なし）。"],
  ['wiki_yeu'], "古い情報"),
]})

# Kanbalu
routes.append({"from":"shwebo","to":"kanbalu","both":True,"options":[
 opt("鉄道（ザガイン〜ミッチーナー線）",None,None,None,
  ["カンバルはシュエボの北46マイル、ザガイン〜ミッチーナー鉄道の駅がある町（ミャンマー語版ウィキペディア、日付なし）。今の列車の時刻・料金は未確認。"],
  ['wiki_kanbalu'], "古い情報"),
]})

# Mingin
routes.append({"from":"monywa","to":"mingin","both":True,"options":[
 opt("道路",None,None,None,
  ["ミンギンからモンユワ、カレーワへ通じる道路がある（ミャンマー語版ウィキペディア、日付なし）。バスの便は未確認。",
   "2026年6月の報道：モンユワ〜ヤーチー〜カレーワ道路で戦闘があり、ミンギン郡のチャウ村付近まで軍が進んだとされている。"],
  ['wiki_mingin','bni_kalewa'], "古い情報",
  caution="モンユワ〜カレーワ方面の道路は戦闘の影響を受けることがある。"),
]})

# Chauk / Salay
routes.append({"from":"chauk","to":"salay","both":True,"options":[
 opt("道路",None,None,None,
  ["チャウッから南へサレー、イェナンジャウン、マグウェへ道路が通じ、北へバガン（ニャウンウー）、パコック、ミャインジャンへも道路がある（ミャンマー語版ウィキペディア、日付なし）。",
   "チャウッの港からエーヤワディー川の港町へ行ける、との記載。バスの料金は未確認。"],
  ['wiki_chauk'], "古い情報"),
]})

F['routes']=routes

F['common_problems']=[{
 "id":"central_martial_law",
 "title_ja":"ザガイン・マグウェ・マンダレーの一部の地区は危険レベルが高い",
 "text_ja":"外務省の危険情報（2026年12月24日）：戒厳令が出ている55地区はレベル3「渡航は止めてください」。ザガイン地域ではカニー、ディベイン、コーリン、ピンレーブー、キンウー、ウェッレッ、パレー、インドー。マグウェ地域ではイェザジョー、パウッ、ミャイン、ソー、ティーリン。戒厳令が解除された地区として、ザガインのイェーウー・シュエボなど、マグウェのガンゴー、マンダレーのモーゴック・スィンクー（シングー）などが挙げられている。解除後も情勢は変わりやすい。",
 "source":"mofa","date":"2026-12-24"
},{
 "id":"nrc_highway_bus",
 "title_ja":"高速バスでは国民登録証（NRC）の持参を求められる",
 "text_ja":"Shwe Mandalar と Mandalar Minn の予約表示に、国民登録証（NRC）を持参するよう書かれている。外国人は Form C の記載もある。",
 "source":sme('Yangon','Kyaukse'),"date":"2026-12-29"
}]

F['log']=[
 {"town":"kyaukse","result":"ヤンゴン〜チャウッセーは Shwe Mandalar と Mandalar Minn の2026-12-30発の表示が両方あるので運行確認。マンダレーからのバスは予約サイトに表示なし。鉄道は古い情報。"},
 {"town":"wundwin","result":"ヤンゴン〜ウンドウィンは2社の予約サイトで2026-12-30発の表示あり。運行確認。"},
 {"town":"pyawbwe","result":"ヤンゴン〜ピョーベは Mandalar Minn の表示あり。Shwe Mandalar はタウンジー方面の便。Mandalar Minn 1社なので、2社目は途中下車の可否が不明。判定は Mandalar Minn を運行確認としたが、独立2件は Mandalar Minn の往路・復路のみ。"},
 {"town":"yamethin","result":"ヤンゴン〜ヤメティンは Mandalar Minn のみ。不明。鉄道は古い情報。"},
 {"town":"meiktila","result":"ヤンゴン〜メイクテーラは2社の予約サイトで表示あり。既存路線への補足。運行確認。"},
 {"town":"myingyan","result":"Mandalar Minn の路線一覧にヤンゴン〜マライン〜タウンター〜ミャインジャン。日付なし。不明。"},
 {"town":"mogok","result":"2025年11月の料金報道のみ。古い情報。"},
 {"town":"madaya","result":"鉄道・道路の古い記載のみ。"},
 {"town":"singu","result":"道路再開の2026年1月報道と古い記載。"},
 {"town":"tada_u","result":"空港の古い記載のみ。"},
 {"town":"pakokku","result":"ヤンゴン〜パコックは Shwe Mandalar のみ。不明。"},
 {"town":"monywa","result":"ヤンゴン〜モンユワは Shwe Mandalar のみ。不明。"},
 {"town":"taungdwingyi","result":"道路・鉄道の古い記載のみ。"},
 {"town":"ye_u","result":"バス協会の古い記載のみ。"},
 {"town":"kanbalu","result":"鉄道駅の古い記載のみ。"},
 {"town":"mingin","result":"道路の古い記載と2026年6月の戦闘報道。"},
 {"town":"chauk","result":"道路の古い記載のみ。サレーも同じ。"},
 {"town":"minbu","result":"行き方の出典はまだ取れていない。"},
 {"town":"yenangyaung","result":"行き方の出典はまだ取れていない。"},
 {"town":"gangaw","result":"TikTokにパコック〜ガンゴーの毎日便という投稿があるが、中身は未確認。"},
 {"town":"aunglan","result":"鉄道の古い記載のみ。"},
 {"town":"thayet","result":"船の古い記載のみ。"},
 {"town":"x","result":"X検索：ミャンマーの路線情報として使える投稿は見つからなかった。マグウェ発ヤンゴン行きバスに関する逮捕の投稿はあったが、料金・時刻ではない。"},
]

# fix pyawbwe: only one company confirmed boarding. Keep 運行確認 only if two independent. Mandalar Minn outbound and return are same operator. So 不明.
for r in F['routes']:
    if r['to']=='pyawbwe':
        r['options'][0]['verification_status']='不明'
        r['options'][0]['notes'].append('確認できた予約サイトは Mandalar Minn 1社だけなので「不明」。')

towns=[]
def T(region,name,status,note):
    towns.append({"region":region,"name":name,"status":status,"note":note})
T("マンダレー地域","ミャインジャン Myingyan","partial","場所を追加。ヤンゴンからの路線は Mandalar Minn の一覧のみ。タジー方面の鉄道は古い記載。")
T("マンダレー地域","チャウッセー Kyaukse","done","ヤンゴン〜チャウッセーの高速バス（2社、2026-12-30発）。鉄道は古い情報。")
T("マンダレー地域","メイクテーラ Meiktila links","done","ヤンゴン〜メイクテーラを2社の予約サイトで補足。")
T("マンダレー地域","モゴック Mogok","partial","2025年11月のバス料金報道。古い情報。")
T("マンダレー地域","シングー Singu","partial","道路の古い記載と2026年1月の再開報道。")
T("マンダレー地域","マダヤ Madaya","partial","鉄道・道路の古い記載のみ。")
T("マンダレー地域","ウンドウィン Wundwin","done","ヤンゴン〜ウンドウィンの高速バス（2社）。")
T("マンダレー地域","ヤメティン Yamethin","partial","ヤンゴンからのバスは1社のみ。鉄道は古い情報。")
T("マンダレー地域","ピョーベ Pyawbwe","partial","ヤンゴンからのバスは1社のみで不明。")
T("マンダレー地域","タジー Thazi links","none","今回は新しい接続を追加していない。")
T("マンダレー地域","タダウー Tada-U","partial","空港の古い記載のみ。")
T("マグウェ地域","マグウェ Magway","partial","Mandalar Minn の路線一覧にヤンゴン〜マグウェ、マンダレー〜マグウェ。予約サイトでは2026-12-30発の便は表示なし。")
T("マグウェ地域","ミンブ Minbu","none","場所のみ。")
T("マグウェ地域","サレー Salay","partial","チャウッとの道路の古い記載。")
T("マグウェ地域","チャウッ Chauk","partial","道路の古い記載のみ。")
T("マグウェ地域","イェナンジャウン Yenangyaung","none","場所のみ。")
T("マグウェ地域","タウンドウィンジー Taungdwingyi","partial","道路・鉄道の古い記載のみ。")
T("マグウェ地域","ガンゴー Gangaw","none","場所のみ。パコックとの便は未確認。")
T("マグウェ地域","パコック Pakokku links","partial","ヤンゴン〜パコックは Shwe Mandalar 1社。")
T("マグウェ地域","アウンラン Aunglan","partial","鉄道の古い記載のみ。")
T("マグウェ地域","タヤ Thayet","partial","船の古い記載のみ。")
T("ザガイン地域","モンユワ Monywa links","partial","ヤンゴン〜モンユワは Shwe Mandalar 1社。")
T("ザガイン地域","シュエボ Shwebo links","partial","イェーウー〜シュエボの古い記載のみ。")
T("ザガイン地域","カンバル Kanbalu","partial","鉄道駅の古い記載のみ。")
T("ザガイン地域","イェーウー Ye-U","partial","バス協会の古い記載のみ。")
T("ザガイン地域","ザガイン Sagaing","partial","2025年4月、地震でザガイン橋が壊れ、無料の渡し船が出たという報道。今の状況は未確認。")
T("ザガイン地域","カレーワ Kalewa","partial","モンユワ〜カレーワ道路の戦闘報道（2026年6月）。新しい便情報なし。")
T("ザガイン地域","ミンギン Mingin","partial","道路の古い記載と戦闘報道。")
F['towns']=towns
json.dump(F,open('findings.json','w'),ensure_ascii=False,indent=1)
print('routes',len(routes))
