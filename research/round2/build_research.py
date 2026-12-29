# -*- coding: utf-8 -*-
import json
C="2026-12-29"
WV=lambda t: {"name":f"Wikivoyage「{t}」","url":"https://en.wikivoyage.org/wiki/"+t.replace(' ','_')}
S61={"name":"The Man in Seat 61「Train travel in Myanmar」（2024年1月8日以降更新なし。2026年の注意書きあり）","url":"https://www.seat61.com/Burma.htm"}
def iwt(p,n): return {"name":f"ミャンマー内陸水運公社（IWT）公式「{n}」","url":"https://www.iwt.gov.mm/en/"+p}
EL=lambda slug,t: {"name":f"Eleven Media「{t}」","url":"https://elevenmyanmar.com/news/"+slug}
OLD="古い情報です（出典は数年前のもの）。今の料金・時刻とは違う可能性があります。"

places=[
 # new places
 dict(id="katha",ja="カタ",my="ကသာ",en="Katha",lat=24.1822,lng=96.3306,kind="town",region="ザガイン地域",aliases=["カター"],coord_source="Wikivoyage Katha"),
 dict(id="kengtung",ja="ケンタン",my="ကျိုင်းတုံ",en="Kengtung",lat=21.2833,lng=99.6,kind="town",region="シャン州",aliases=["チャイントン","Kyaingtong"],coord_source="Wikivoyage Kengtung"),
 dict(id="tachileik",ja="タチレク",my="တာချီလိတ်",en="Tachileik",lat=20.45,lng=99.8833,kind="town",region="シャン州",aliases=["タチレック"],coord_source="Wikivoyage Tachileik"),
 dict(id="tamu",ja="タム",my="တမူး",en="Tamu",lat=24.219472,lng=94.308694,kind="town",region="ザガイン地域",aliases=[],coord_source="Wikivoyage Tamu"),
 dict(id="kalay",ja="カレー",my="ကလေး",en="Kalay",lat=None,lng=None,kind="town",region="ザガイン地域",aliases=["Kalaymyo","カレーミョー"],coord_source="未取得（Wikipedia/OSMで要補完）"),
 dict(id="putao",ja="プータオ",my="ပူတာအို",en="Putao",lat=27.333056,lng=97.4275,kind="town",region="カチン州",aliases=[],coord_source="Wikivoyage Putao"),
 dict(id="shwenyaung",ja="シュエニャウン",my="ရွှေညောင်",en="Shwenyaung",lat=None,lng=None,kind="town",region="シャン州",aliases=[],coord_source="未取得（Wikipedia/OSMで要補完）"),
 dict(id="thazi",ja="タジー",my="သာစည်",en="Thazi",lat=None,lng=None,kind="town",region="マンダレー地域",aliases=[],coord_source="未取得（Wikipedia/OSMで要補完）"),
 dict(id="aungban",ja="アウンバン",my="အောင်ပန်း",en="Aungban",lat=None,lng=None,kind="town",region="シャン州",aliases=[],coord_source="未取得（Wikipedia/OSMで要補完）"),
 dict(id="bokpyin",ja="ボピィン",my="ဘုတ်ပြင်း",en="Bokpyin / Bokepyin",lat=None,lng=None,kind="town",region="タニンダーリ地域",aliases=["ボケピン"],coord_source="未取得（Wikipedia/OSMで要補完）"),
 dict(id="kyauktan",ja="チャウタン",my="ကျောက်တန်း",en="Kyauktan",lat=None,lng=None,kind="town",region="ヤンゴン地域",aliases=[],coord_source="未取得（Wikipedia/OSMで要補完）"),
 dict(id="khanaungto",ja="カナウントー",my="ခနောင်တို",en="Khanaungto",lat=None,lng=None,kind="town",region="ヤンゴン地域",aliases=[],coord_source="未取得（Wikipedia/OSMで要補完）"),
 dict(id="hopin",ja="ホーピン",my="ဟိုပင်",en="Hopin",lat=None,lng=None,kind="town",region="カチン州",aliases=[],coord_source="未取得（Wikipedia/OSMで要補完）"),
 dict(id="indawgyi",ja="インドーチー湖（ロントン）",my="အင်းတော်ကြီး",en="Indawgyi Lake / Lonton",lat=None,lng=None,kind="sight",region="カチン州",aliases=["ロントン","Longton"],coord_source="未取得（Wikipedia/OSMで要補完）"),
 dict(id="naba",ja="ナバ",my="နဘား",en="Naba",lat=None,lng=None,kind="town",region="ザガイン地域",aliases=[],coord_source="未取得（Wikipedia/OSMで要補完）"),
 dict(id="kyaukpyu",ja="チャウピュー",my="ကျောက်ဖြူ",en="Kyaukpyu",lat=None,lng=None,kind="town",region="ラカイン州",aliases=[],coord_source="未取得（Wikipedia/OSMで要補完）"),
 dict(id="butbidaung",ja="ブーディータウン",my="ဘူးသီးတောင်",en="Buthidaung",lat=None,lng=None,kind="town",region="ラカイン州",aliases=[],coord_source="未取得（Wikipedia/OSMで要補完）"),
 dict(id="homalin",ja="ホマリン",my="ဟုမ္မလင်း",en="Homalin",lat=None,lng=None,kind="town",region="ザガイン地域",aliases=[],coord_source="未取得（Wikipedia/OSMで要補完）"),
 dict(id="kalewa",ja="カレーワ",my="ကလေးဝ",en="Kalewa",lat=None,lng=None,kind="town",region="ザガイン地域",aliases=[],coord_source="未取得（Wikipedia/OSMで要補完）"),
 dict(id="hkamti",ja="カンティ",my="ခန္တီး",en="Hkamti",lat=None,lng=None,kind="town",region="ザガイン地域",aliases=[],coord_source="未取得（Wikipedia/OSMで要補完）"),
 dict(id="gokteik",ja="ゴテック（鉄橋）",my="ဂုတ်ထိပ်",en="Gokteik",lat=None,lng=None,kind="sight",region="シャン州",aliases=["ゴテイク"],coord_source="未取得（Wikipedia/OSMで要補完）"),
 dict(id="pindaya",ja="ピンダヤ",my="ပင်းတယ",en="Pindaya",lat=None,lng=None,kind="town",region="シャン州",aliases=[],coord_source="未取得（Wikipedia/OSMで要補完）"),
 dict(id="inwa",ja="インワ",my="အင်းဝ",en="Inwa",lat=None,lng=None,kind="sight",region="マンダレー地域",aliases=["アワ"],coord_source="未取得（Wikipedia/OSMで要補完）"),
 dict(id="mudon",ja="ムドン",my="မုဒုံ",en="Mudon",lat=None,lng=None,kind="town",region="モン州",aliases=[],coord_source="未取得（Wikipedia/OSMで要補完）"),
]
for p in places: p["flag"]="new"

def tk(where=None,how=None,adv=None,notes=None,src=()):
    return {"where_to_buy":where,"how":how,"advance_needed":adv,"notes":notes,"source":list(src)}

def step(f,t,mode,fare=None,time=None,depart=None,note=None):
    d={"from":f,"to":t,"mode":mode,"fare":fare,"time":time}
    if depart: d["depart"]=depart
    if note: d["note"]=note
    return d

def opt(title,steps,fare=None,time=None,departure=None,notes=None,caution=None,sources=(),vstatus="古い情報",ticket=None,stops=None):
    return {"title":title,"steps":steps,"fare":fare,"time":time,"departure":departure,"notes":(notes or [])+[OLD] if vstatus=="古い情報" else (notes or []),
            "caution":caution,"sources":list(sources),"status":"目安","checked":C,
            "verification_status":vstatus,"ticket":ticket or tk(),"boarding_stops":stops or []}

def route(f,t,opts,both=True,flag="new",region=None):
    return {"from":f,"to":t,"both":both,"options":opts,"flag":flag,"region":region}

routes=[]
A=routes.append
# ---------- Yangon region / ferries ----------
A(route("yangon","dalah",[opt("フェリー（IWT公式時刻表）",[step("ヤンゴン（パンソーダン船着き場）","ダラ","フェリー",None,"約10分","パンソーダン船着き場")],
  departure="パンソーダン船着き場",notes=["IWT公式：毎日41便。パンソーダン発 6:00〜19:00は20分おき、最終19:45。ダラ発は5:30〜19:00。","料金は公式ページに記載なし（既存データの往復4,000チャットは別出典）。"],
  sources=[iwt("delta_division","Myitwa (Delta) Division 時刻表（ページ日付 2026-12-28）")],vstatus="運行確認",
  ticket=tk("船着き場の窓口、または乗船時","窓口で切符を買うか乗船時に払う（詳細は出典に記載なし）",False,None,[iwt("delta_division","Delta Division")]),
  stops=["stop_yangon_pansodan_jetty","stop_dala_jetty"])],both=True,flag="correction",region="ヤンゴン地域"))
A(route("yangon","khanaungto",[opt("フェリー（現在運休）",[step("ヤンゴン（ランティット船着き場）","カナウントー","フェリー")],
  departure="ランティット（モータン）船着き場",notes=["IWT公式：Yangon-Khanaungto は毎日1便（週末除く）だったが、「Services routes are temporarily closed.」（一時運休）と表示（ページ日付 2026-12-28）。"],
  sources=[iwt("delta_division","Myitwa (Delta) Division（2026-12-28）")],vstatus="運休/危険")],region="ヤンゴン地域"))
A(route("thanlyin","kyauktan",[opt("渡し船",[step("タンリン","チャウタン","船", "1,500チャット","数分")],sources=[WV("Thanlyin")])],region="ヤンゴン地域"))

# ---------- Ayeyarwady ----------
A(route("pathein","ngathaingchaung",[opt("バス（エアコンなし）",[step("パテイン（ハイウェイ・バスステーション）","ガティンジャン","バス","1,500チャット","約3時間","パテイン ハイウェイ・バスステーション","9:30発")],
  departure="パテイン ハイウェイ・バスステーション",notes=["ンガパリ方面へ行く途中の乗り換え地点。ガティンジャンでは大きな橋を渡って西へ約300m、町の端からンガパリ行きのエアコンバスを拾える。"],
  sources=[WV("Thandwe"),WV("Pathein")],stops=["stop_pathein_highway_bus"])],region="エーヤワディ地域"))
A(route("ngathaingchaung","thandwe",[opt("エアコンバス（ヤンゴン発の通過便）",[step("ガティンジャン","タンドウェ","バス")],notes=["ヤンゴンから来る便が通るので、手を挙げて止める。パテイン→タンドウェ全体で12〜21時間、8,500〜12,000チャット（Thandwe）。"],sources=[WV("Thandwe")])],region="エーヤワディ地域"))
A(route("pathein","thandwe",[opt("ガティンジャンで乗り換え",[step("パテイン","ガティンジャン","バス","1,500チャット","約3時間"),step("ガティンジャン","タンドウェ","バス（通過便）")],
  fare="全体 8,500〜12,000チャット",time="全体 12〜21時間",sources=[WV("Thandwe")],
  caution="タンドウェ地区は外務省レベル3（戒厳令地区）。ラカイン方面は危険。")],region="エーヤワディ地域"))
A(route("hinthada","pathein",[opt("列車（ヒンタダ〜パテイン）",[step("ヒンタダ","パテイン","列車")],notes=["Wikivoyage Pathein：パテイン行きの列車はチャンキン（Kyankin）またはヒンタダから出る。ピィからは列車がエーヤワディ川を渡らないため、チャンキンかヒンタダまで別の移動が必要。料金・時刻は記載なし。"],sources=[WV("Pathein")])],region="エーヤワディ地域"))
A(route("pyay","pathein",[opt("列車＋現地の移動（既存ルートの補足）",[step("ピィ","ヒンタダまたはチャンキン","列車","2,000チャット（ピィ発5:30）"),step("ヒンタダまたはチャンキン","パテイン","列車")],
  notes=["既存の pyay→pathein はバスのみ。列車はピィ発5:30、2,000チャットでヒンタダ・チャンキンに止まるが、ピィ〜チャンキン間は川を渡れないので現地の移動か船が必要。"],sources=[WV("Pyay")])],flag="correction",region="エーヤワディ地域"))
A(route("yangon","pyay",[opt("新しいエアコン列車 DEMU（73列車）",[step("ヤンゴン中央駅","ピィ","列車（DEMU）","アッパー 20,000チャット／ファースト 15,000チャット","約6時間","ヤンゴン中央駅 5:30発")],
  departure="ヤンゴン中央駅",notes=["2026年7月31日運行開始。毎日1往復。帰りはピィ13:00発、ヤンゴン19:00着（74列車）。途中停車：タニンゴン、タヤワディ、レパダン、ミンフラ、チャウピンガウ、ナタリン、パウンデー。","既存データの列車（アッパー3,900／オーディナリー1,950チャット）は古い普通列車の料金。DEMUは別料金。"],
  sources=[EL("modern-air-conditioned-demu-train-begins-service-on-yangon-pyay-railway-line","Modern air-conditioned DEMU train begins service on Yangon–Pyay railway line（2026年8月1日）")],vstatus="運行確認",
  ticket=tk("駅の窓口、またはオンライン乗車券システム ORTP","記事によると既存の急行71/72列車はORTPで、全区間は7日前から、途中駅間は5日前から買える。DEMUの買い方は記事に記載なし。",None,"外国人への販売制限の報告あり（Seat61）。要確認。",[EL("modern-air-conditioned-demu-train-begins-service-on-yangon-pyay-railway-line","Eleven 2026-08-01"),S61]),
  stops=["stop_yangon_central_station","stop_pyay_station"])],both=True,flag="correction",region="バゴー地域"))

# ---------- Bago ----------
A(route("yangon","bago",[opt("安い市内バス経由（51番→ソーボーヂーゴン）",[step("ヤンゴン（ピィ通り）","ソーボーヂーゴン・バスステーション（空港近く）","市内バス51番"),step("ソーボーヂーゴン","バゴー","バス","1,000チャット","1〜2時間")],
  fare="約1,000チャット",time="1〜2時間",notes=["アウンミンガラー発のバス（3,000チャット）より安い。ストランド通りとスーレーパゴダ通りの角からもバゴー行きが出る。"],sources=[WV("Bago (Myanmar)")])],flag="correction",region="バゴー地域"))
A(route("bago","mawlamyine",[opt("エアコンバス",[step("バゴー","モーラミャイン","バス","5,000〜10,000チャット",None,"バゴー ハイウェイ・バスステーション","7:00、8:00、9:00、12:30")],sources=[WV("Bago (Myanmar)")]),
  opt("列車",[step("バゴー","モーラミャイン","列車","アッパー 3,150チャット","約7時間15分")],notes=["モーラミャイン発 8:00、19:30、20:55 の列車がチャイトーを通る。"],sources=[WV("Bago (Myanmar)"),S61])],region="バゴー地域"))
A(route("bago","hpa_an",[opt("バス",[step("バゴー","パアン","バス","5,000〜7,000チャット","4〜5時間","パアンの時計塔（帰り）")],sources=[WV("Bago (Myanmar)")])],region="バゴー地域"))
A(route("bago","nyaung_shwe",[opt("夜行バス",[step("バゴー","ニャウンシュエ（インレー湖）","バス","10,000〜20,000チャット","朝到着","","15:30、17:30、18:30発")],sources=[WV("Bago (Myanmar)")])],region="バゴー地域"))
A(route("bago","naypyidaw",[opt("バス",[step("バゴー","ネピドー","バス","8,000チャット","8時間")],sources=[WV("Naypyidaw")]),
  opt("列車",[step("バゴー","ネピドー","列車","約5,000チャット（バゴーからのアッパー）")],sources=[WV("Bago (Myanmar)")])],region="バゴー地域"))
A(route("yangon","taungoo",[opt("列車（ヤンゴン〜マンダレー線の途中駅）",[step("ヤンゴン","タウンングー","列車")],notes=["Seat61の時刻表（線路工事中の特別ダイヤ）ではヤンゴン5:00発の11列車がタウンングー13:31着。料金はSeat61の表にタウンングー単独の記載なし。道路なら新しい道で3〜4時間（Wikivoyage Taungoo）。"],sources=[S61,WV("Taungoo")],stops=["stop_yangon_central_station"])],region="バゴー地域"))

# ---------- Mon / Tanintharyi ----------
A(route("ye","mawlamyine",[opt("バス",[step("イェー","モーラミャイン","バス",None,None,"イェー・バスステーション","6:00、6:45、7:00、8:30、9:45、11:45、13:00、14:15")],sources=[WV("Ye")],stops=["stop_ye_bus"])],flag="correction",region="モン州"))
A(route("ye","dawei",[opt("バス",[step("ダウェイ","イェー","バス","9,000チャット",None,"","ダウェイ発 10:00、17:00")],sources=[WV("Ye")]),
  opt("列車",[step("ダウェイ","イェー","列車","オーディナリー 1,300チャット／アッパー 3,750チャット","約12時間","","ダウェイ発 10:30（Dawei）／イェー発 5:30（Ye）")],notes=["出発時刻が Wikivoyage の Dawei ページ（ダウェイ発10:30）と Ye ページ（イェー発5:30）で別方向。"],sources=[WV("Dawei"),WV("Ye")])],region="モン州"))
A(route("mawlamyine","dawei",[opt("バス（補足）",[step("ダウェイ","モーラミャイン","バス","12,000チャット",None,"","ダウェイ発 10:00、17:00")],sources=[WV("Mawlamyine")])],flag="correction",region="タニンダーリ地域"))
A(route("dawei","myeik",[opt("バス・ミニバン",[step("ダウェイ","ミェイク","バス・ミニバン","12,000チャット","8〜10時間（Daweiでは6〜8時間）","","ダウェイ発 10:00、17:00")],sources=[WV("Myeik"),WV("Dawei")]),
  opt("高速船",[step("ダウェイ","ミェイク","高速船（フェリー）","外国人 20米ドル","約4時間")],sources=[WV("Myeik")])],region="タニンダーリ地域"))
A(route("myeik","kawthaung",[opt("ミニバン・バス（ボピィン経由）",[step("ミェイク","コータウン","ミニバン・バス","25,000チャット","10〜12時間",None,"12:00、15:00、17:00、たぶん朝も")],
  notes=["Wikivoyage：この区間は外国人も乗れるようになった。"],sources=[WV("Myeik"),WV("Kawthaung")]),
  opt("飛行機",[step("ミェイク","コータウン","飛行機","約55米ドル／95,000チャット（2022年4月）","約50分")],notes=["週6便（Wikivoyage Myeik）。2026年3月、燃料不足で国内線を止めた航空会社がある（Eleven 2026-03-21）。今の運航は未確認。"],sources=[WV("Myeik"),WV("Kawthaung"),EL("some-airlines-suspend-domestic-flights-due-to-jet-fuel-shortage","Some airlines suspend domestic flights due to jet fuel shortage（2026-03-21）")])],region="タニンダーリ地域"))
A(route("dawei","kawthaung",[opt("バス（ミェイク経由）",[step("ダウェイ","コータウン","バス","30,000チャット","約20時間",None,"ダウェイ発 10:00、17:00")],sources=[WV("Kawthaung"),WV("Dawei")])],region="タニンダーリ地域"))
A(route("myeik","bokpyin",[opt("バス・ミニバン",[step("ミェイク","ボピィン","バス・ミニバン")],notes=["ミェイク〜コータウンの便がボピィンを通る。料金・時間の記載なし。"],sources=[WV("Myeik"),WV("Kawthaung")])],region="タニンダーリ地域"))
A(route("yangon","myeik",[opt("飛行機",[step("ヤンゴン","ミェイク","飛行機")],notes=["ミャンマー・ナショナル航空が金・土・日に運航（Wikivoyage Myeik、時期不明）。2026年3月、Air Thanlwin がヤンゴン〜ミェイク便の切符を売れない状態だった（Eleven）。"],sources=[WV("Myeik"),EL("some-airlines-suspend-domestic-flights-due-to-jet-fuel-shortage","Eleven 2026-03-21")],vstatus="不明")],region="タニンダーリ地域"))
A(route("yangon","dawei",[opt("飛行機",[step("ヤンゴン","ダウェイ","飛行機")],notes=["ミャンマー・ナショナル航空が毎日運航（Wikivoyage Dawei、時期不明）。予約なしで欠航することがある。"],sources=[WV("Dawei")],vstatus="不明")],region="タニンダーリ地域"))
A(route("yangon","kawthaung",[opt("飛行機",[step("ヤンゴン","コータウン","飛行機")],notes=["ミャンマー・ナショナル航空が毎日運航（Wikivoyage Kawthaung、時期不明）。"],sources=[WV("Kawthaung")],vstatus="不明")],region="タニンダーリ地域"))

# ---------- Kayin / Mon ----------
A(route("thaton","hpa_an",[opt("ピックアップ・バス",[step("タトン（ゴールデン・パゴダ）","パアン","ピックアップ／バス","ピックアップ 1,500チャット／バス 2,000チャット")],
  notes=["バガン・ネピドー・マンダレーからのバスはタトンを通ってモーラミャインへ行くことが多い。列車はタトンに止まるがパアンには行かない。"],sources=[WV("Hpa-an")])],region="カイン（カレン）州"))
A(route("mawlamyine","myawaddy",[opt("バス",[step("モーラミャイン","ミヤワディ","バス","約5,000チャット","3〜5時間")],sources=[WV("Mawlamyine")],caution="ミヤワディ地区は外務省レベル3（渡航中止勧告）。"),
  opt("乗り合いタクシー",[step("モーラミャイン","ミヤワディ","乗り合いタクシー","約12,000チャット","3〜5時間")],sources=[WV("Mawlamyine")],caution="ミヤワディ地区は外務省レベル3（渡航中止勧告）。")],region="カイン（カレン）州"))
A(route("yangon","myawaddy",[opt("バス",[step("ヤンゴン","ミヤワディ","バス",None,"12時間")],notes=["1日数便。"],sources=[WV("Myawaddy")],caution="ミヤワディ地区は外務省レベル3（渡航中止勧告）。日本人の特殊詐欺関与や行方不明の事案あり。")],region="カイン（カレン）州"))
A(route("hpa_an","dawei",[opt("バス",[step("パアン","ダウェイ","バス","14,000チャット",None,None,"5:00発")],sources=[WV("Hpa-an")])],region="カイン（カレン）州"))
A(route("kyaiktiyo","mawlamyine",[opt("バス",[step("モーラミャイン","キンプン","バス","7,000チャット","4〜5時間",None,"モーラミャイン発 7:30、9:30")],sources=[WV("Kyaiktiyo")])],region="モン州"))

# ---------- Magway / Bagan ----------
A(route("magway","bagan",[opt("バス",[step("マグウェ","バガン","バス","4,000チャット","6時間")],sources=[WV("Bagan")]),
  opt("バス（バガン→マグウェ、ミャウー方面への乗り換え用）",[step("バガン（ニャウンウー南、空港近くのバスステーション）","マグウェ","バス","4,000チャット",None,"","10:00、12:30、23:30発")],sources=[WV("Mrauk U")])],region="マグウェ地域"))
A(route("pyay","bagan",[opt("バス",[step("ピィ","バガン","バス","11,000チャットから","約10時間",None,"ピィ発？バガン発13:30（Pyay）／ピィ行き17:00（Bagan）")],
  notes=["ヤンゴン〜マンダレー高速道路ができたため、ピィからバガンへのバスは減った。マグウェ行きのバスに乗り、マグウェからバガンへ行く方法もある。"],sources=[WV("Bagan"),WV("Pyay")])],region="マグウェ地域"))
A(route("magway","mount_popa",[opt("チャウパダウン経由",[step("マグウェ","ポッパ山","バス等（チャウパダウン経由）",None,"2〜3時間")],sources=[WV("Mount Popa")])],region="マグウェ地域"))
A(route("mandalay","mount_popa",[opt("メイクテーラ・チャウパダウン経由",[step("マンダレー","ポッパ山","バス（メイクテーラ・チャウパダウン経由）","5,000〜6,000チャット","4〜6時間")],sources=[WV("Mount Popa")])],region="マンダレー地域"))
A(route("kyaukpadaung","mount_popa",[opt("巡礼者のピックアップ",[step("チャウパダウン","ポッパ山","ピックアップ","300〜500チャット")],sources=[WV("Mount Popa")])],region="マンダレー地域"))
A(route("bagan","nyaung_shwe",[opt("エアコンバス",[step("バガン","ニャウンシュエ（インレー湖）","バス","約14,000チャット（Bagan）／11〜20米ドル（Inle Lake、JJ Express）","9時間")],sources=[WV("Bagan"),WV("Inle Lake")])],flag="correction",region="マンダレー地域"))
A(route("taunggyi","bagan",[opt("バス（カロー経由）",[step("タウンジー","バガン","バス",None,"10時間",None,"タウンジー 6:00発")],notes=["インレー湖（ニャウンシュエ）は通らず、北12kmの分岐を通る。カローは通る。"],sources=[WV("Bagan")])],region="シャン州"))
A(route("pyay","bagan",[opt("フェリー（下り）",[step("バガン","ピィ","フェリー（IWT）","20,000チャットから","翌月曜 10:45着",None,"バガン発 日曜 17:30")],sources=[WV("Pyay")],vstatus="不明")],region="マグウェ地域"))

# ---------- Mandalay area / Sagaing ----------
A(route("mandalay","bagan",[opt("高速船（観光客向け）",[step("マンダレー（ゴーウェイン船着き場）","バガン（ニャウンウー船着き場）","高速船","35〜45米ドル","約9〜12時間",None,"7:00発、17:00〜17:30着")],
  notes=["シュエキンナリー、MGRG（45米ドル）など。4〜6月の渇水期は運航できない（Wikivoyage）。雨季（6〜10月）は観光船が運休することがある（Seat61）。"],
  sources=[WV("Bagan"),S61],vstatus="不明",
  ticket=tk("ホテル、旅行会社、マンダレー35丁目のIWT事務所、MTT","前日までに買うのがよい。出発当日の朝、船でも買える（Seat61）",None,None,[S61]),
  stops=["stop_mandalay_gawwein_jetty","stop_nyaung_u_jetty"]),
  opt("普通のフェリー（地元の人向け）",[step("マンダレー","バガン","フェリー（IWT）","18,000チャット","14〜17時間",None,"5:00〜5:30発、日曜・水曜（情報により差あり）")],
  sources=[WV("Bagan"),S61],vstatus="不明",
  ticket=tk("船上、またはIWTの窓口",None,None,None,[WV("Bagan"),S61]))],flag="correction",region="マンダレー地域"))
A(route("mandalay","tamu",[opt("ミニバン・バス",[step("タム","マンダレー","ミニバン・バス","20,300〜30,000チャット（ミニバン）／普通 22,000チャット／VIP 28,000チャット",None,"","タム発ミニバン 14:00、15:00、16:00ごろ、普通 11:00、VIP 12:30")],
  notes=["カレーを経由。2019年5月時点の情報。"],sources=[WV("Mandalay"),WV("Tamu")],caution="ザガイン地域は戦闘が多い。外務省レベル2だが、州内の8地区はレベル3。")],region="ザガイン地域"))
A(route("mandalay","kalay",[opt("バス（タム発の便）",[step("カレー","マンダレー","バス","普通・VIP（金額はタム発の料金のみ記載）",None,"","カレー発 普通 15:00、VIP 16:00")],sources=[WV("Mandalay")],caution="ザガイン地域は戦闘が多い。")],region="ザガイン地域"))
A(route("yangon","tamu",[opt("バス",[step("ヤンゴン","タム","バス",None,None,"アウンミンガラー","普通 7:00、VIP 11:00")],sources=[WV("Yangon")],caution="ザガイン地域は戦闘が多い。")],region="ザガイン地域"))
A(route("monywa","hkamti",[opt("急行船（現在運休）",[step("モンユワ","カンティ","急行船（IWT）")],notes=["IWT公式：Monywa-Khamti (Express) は「Temporarily close」（ページ日付 2026-08-17）。"],sources=[iwt("chindwin_division","Chindwin Division（2026-08-17）")],vstatus="運休/危険")],region="ザガイン地域"))
A(route("monywa","homalin",[opt("急行船（現在運休）",[step("モンユワ","ホマリン","急行船（IWT）")],notes=["IWT公式：Temporarily close（2026-08-17）。"],sources=[iwt("chindwin_division","Chindwin Division（2026-08-17）")],vstatus="運休/危険")],region="ザガイン地域"))
A(route("monywa","kalewa",[opt("急行船（現在運休）",[step("モンユワ","カレーワ","急行船（IWT）")],notes=["IWT公式：Temporarily close（2026-08-17）。"],sources=[iwt("chindwin_division","Chindwin Division（2026-08-17）")],vstatus="運休/危険")],region="ザガイン地域"))

# ---------- Kachin / northern Sagaing ----------
A(route("mandalay","myitkyina",[opt("列車",[step("マンダレー","ミッチーナー","列車","アッパー寝台 22,500／アッパー座席 8,250／オーディナリー 4,150チャット","約24時間（Wikivoyageは24〜30時間）")],
  notes=["2026年5月6日、軍がマンダレー〜ミッチーナーの道路を全線再開したと発表（Eleven、軍側の発表）。列車の運行状況は未確認。"],
  sources=[S61,WV("Northern Myanmar"),EL("military-regains-full-control-of-mandalay-myitkyina-route-reopens-key-transport-corridor","Military Regains Full Control of Mandalay–Myitkyina Route（2026-05-06）")],vstatus="不明",
  caution="カチン州・ザガイン地域北部は戦闘が続いてきた地域。外務省レベル2、一部地区はレベル3。")],region="カチン州"))
A(route("mandalay","bhamo",[opt("船（現在運休）",[step("マンダレー（ゴーウェイン船着き場）","バモー","特別急行船（IWT）")],notes=["IWT公式：Mandalay-Bamaw (Special Express) は「Temporarily close」（ページ日付 2026-08-17）。"],sources=[iwt("ayeyarwady_division","Ayeyarwady Division（2026-08-17）")],vstatus="運休/危険")],region="カチン州"))
A(route("mandalay","katha",[opt("船",[step("マンダレー","カタ","夜行フェリー", "外国人 45米ドル（チャット不可、2018年時点）","36時間")],notes=["マンダレーから12時間の高速船もある（料金不明）。バスも毎日ある（料金不明）。"],sources=[WV("Katha")],vstatus="不明")],region="ザガイン地域"))
A(route("naba","katha",[opt("支線の列車・トゥクトゥク",[step("ナバ駅","カタ","列車（支線）またはトゥクトゥク","トゥクトゥク 1,500チャット（2019年）")],notes=["マンダレー〜ミッチーナー線のナバ駅がカタの最寄り駅。"],sources=[WV("Katha"),S61])],region="ザガイン地域"))
A(route("katha","bhamo",[opt("高速船",[step("カタ","バモー","高速船","地元の人 8,000チャット／外国人 16,000チャット","7〜9時間",None,"9:00発。水位が高い時期はアヨーワディ・ゲストハウス前、低い時期は刑務所近くの船着き場")],sources=[WV("Bhamo"),WV("Katha")],
  caution="バモー周辺は戦闘の影響を受けてきた地域。")],region="カチン州"))
A(route("myitkyina","bhamo",[opt("バス・バン（地元の人向け）",[step("ミッチーナー","バモー","バス・バン","12,000チャット","6〜7時間",None,"バスはミッチーナー 8:00発")],
  notes=["Wikivoyage：2018年時点で外国人はミッチーナーからバモーへ船・バス・車で行けなかった。飛行機は週1便（月曜13:00、2018年86米ドル）。"],sources=[WV("Bhamo"),WV("Myitkyina")],vstatus="不明")],region="カチン州"))
A(route("hopin","indawgyi",[opt("ピックアップ",[step("ホーピン駅","ロントン（インドーチー湖）","ピックアップ","4,000チャット","2〜5時間")],notes=["ホーピンはマンダレー〜ミッチーナー線の駅。外国人はガイド同行が条件（Wikivoyage Myanmar）。"],sources=[S61,WV("Myanmar")])],region="カチン州"))
A(route("myitkyina","putao",[opt("飛行機（許可が必要）",[step("ミッチーナー","プータオ","飛行機")],notes=["プータオは制限区域で、通常は許可を取って飛行機でのみ行ける。2012年11月時点で外国人への許可は出ていなかった。"],sources=[WV("Putao")],vstatus="不明",caution="外国人は許可が必要。")],region="カチン州"))

# ---------- Shan ----------
A(route("hsipaw","lashio",[opt("列車",[step("シーポー","ラシオ","列車",None,"約4時間")],sources=[WV("Hsipaw")],vstatus="不明",caution="ラシオ地区は2025年7月に戒厳令が解除されたが、シャン州北部は情勢が不安定。"),
  opt("バス",[step("シーポー","ラシオ","バス","800チャット","2時間",None,"朝6:00ごろ")],sources=[WV("Hsipaw")],vstatus="不明")],region="シャン州"))
A(route("mandalay","lashio",[opt("列車",[step("マンダレー","ラシオ","列車","アッパー 5,550チャット（Seat61）／12米ドル（Wikivoyage Lashio）","約13時間30分",None,"マンダレー発 4:45（Wikivoyage）")],
  notes=["ゴテック鉄橋は2025年8月の戦闘で壊れ、まだ再開していないとWikivoyage（2026年10月更新）に記載。一方、2026年1月の報道ではピンウールィン〜ゴテックの観光列車が週末に運行。シーポー・ラシオまでの直通が動いているかは不明。"],
  sources=[S61,WV("Lashio"),WV("Mandalay"),EL("high-passenger-demand-for-pyin-oo-lwin-gokteik-scenic-train-service","High passenger demand for Pyin Oo Lwin–Gokteik Scenic Train Service（2026-01-31）")],vstatus="不明")],region="シャン州"))
A(route("pyin_oo_lwin","gokteik",[opt("観光列車（週末）",[step("ピンウールィン駅","ゴテック駅","観光列車（Gokteik 1）",None,"3時間30分",None,"土日・祝日、8:00発、11:30着")],
  notes=["帰りはゴテック12:30発、ピンウールィン16:00着。ゴテック駅から鉄橋の見晴らし地点までは小型列車が1人5,000チャット。2025年12月19日運行開始。"],
  sources=[EL("high-passenger-demand-for-pyin-oo-lwin-gokteik-scenic-train-service","Eleven 2026-01-31")],vstatus="運行確認")],region="シャン州"))
A(route("nyaung_shwe","lashio",[opt("バス",[step("インレー湖","ラシオ","バス","15,000チャット")],sources=[WV("Lashio")],vstatus="不明")],region="シャン州"))
A(route("kalaw","hsipaw",[opt("バス（チャウメ・ピンウールィン経由）",[step("シーポー","カロー","バス","15,500チャット（2015年10月）",None,None,"午後発、カロー着 6:00ごろ")],sources=[WV("Kalaw")])],region="シャン州"))
A(route("thazi","kalaw",[opt("列車",[step("タジー","カロー","列車","オーディナリー 800チャット／アッパー 1,300チャット（2015年10月）／Seat61：アッパー 1,850／オーディナリー 800",None,None,"タジー 7:00発")],sources=[WV("Kalaw"),S61])],region="シャン州"))
A(route("kalaw","shwenyaung",[opt("列車",[step("シュエニャウン","カロー","列車","アッパー 1,200チャット（2017年10月）",None,None,"シュエニャウン 8:00発")],notes=["シュエニャウン駅はニャウンシュエの北11km。"],sources=[WV("Kalaw")])],region="シャン州"))
A(route("thazi","shwenyaung",[opt("列車",[step("タジー","シュエニャウン","列車","アッパー 3,000チャット／オーディナリー 1,300チャット")],sources=[S61])],region="シャン州"))
A(route("kalaw","loikaw",[opt("ミニバン",[step("カロー","ロイコー","ミニバン","約5,000チャット（2015年10月）","約7時間",None,"カロー 4:30発（Morning Star食堂前）")],sources=[WV("Loikaw")],vstatus="不明",caution="カヤー州は戦闘が続いてきた地域。外務省レベル2、3地区はレベル3。")],region="カヤー州"))
A(route("taunggyi","loikaw",[opt("バス",[step("タウンジー","ロイコー","バス","約3,500チャット（2018年11月）","約5時間",None,"タウンジーのバスステーション 7:30発")],sources=[WV("Loikaw")],vstatus="不明",caution="カヤー州は戦闘が続いてきた地域。")],region="カヤー州"))
A(route("yangon","loikaw",[opt("飛行機",[step("ヤンゴン","ロイコー","飛行機")],notes=["ミャンマー・ナショナル航空が毎日、Air KBZが月・水・金（Wikivoyage Loikaw、2020年時点）。"],sources=[WV("Loikaw")],vstatus="不明")],region="カヤー州"))
A(route("tachileik","kengtung",[opt("バス・乗り合いタクシー（許可が必要）",[step("タチレク","ケンタン","バス／乗り合いタクシー","バス 350タイバーツ（Kengtung）／8米ドル（Tachileik）、乗り合いタクシー 450バーツ／12米ドル","4〜5時間")],
  notes=["許可が必要だが、バスやタクシーの運転手が手配してくれる。ケンタンへはヤンゴン・マンダレー・ヘーホーから飛行機もある。"],sources=[WV("Kengtung"),WV("Tachileik")],vstatus="不明")],region="シャン州"))
A(route("heho","nyaung_shwe",[opt("タクシー・ピックアップ",[step("ヘーホー空港","ニャウンシュエ（インレー湖）","タクシー・ピックアップ","タクシー 約25,000チャット（事前予約で約15,000チャット）","約45分")],
  notes=["バスやピックアップに乗るには、空港から幹線道路まで右へ2km歩く。"],sources=[WV("Inle Lake"),WV("Heho")])],flag="correction",region="シャン州"))

# ---------- Rakhine ----------
RK="ラカイン州は戦闘地域。外務省はミャウー・タンドウェ・タングーなどの地区をレベル3（渡航中止勧告）としている。"
A(route("sittwe","mrauk_u",[opt("バス・ピックアップ",[step("シットウェ","ミャウー","バス・ピックアップ・バン","2,000〜3,000チャット","約1時間30分")],sources=[WV("Sittwe")],vstatus="運休/危険",caution=RK+" Wikivoyage Sittwe：2024年初めからアラカン軍に囲まれ、2024年半ば以降は海路・陸路で入れない。"),
  opt("船",[step("ミャウー","シットウェ","船","20,000チャット","約3時間",None,"ミャウー発 14:00、毎日")],sources=[WV("Sittwe")],vstatus="運休/危険",caution=RK)],flag="correction",region="ラカイン州"))
A(route("sittwe","kyaukpyu",[opt("船（現在運休）",[step("シットウェ","チャウピュー","船（IWT）")],notes=["IWT公式：Sittwe-KyaukPhyu、Sittwe-Myaypon-KyaukPhyu ともに「Temporarily closed」（ページ日付 2026-12-04）。"],sources=[iwt("rakhine_division","Rakhine Division（2026-12-04）")],vstatus="運休/危険",caution=RK)],region="ラカイン州"))
A(route("sittwe","butbidaung",[opt("船（現在運休）",[step("シットウェ","ブーディータウン","船（IWT）")],notes=["IWT公式：Temporarily closed（2026-12-04）。"],sources=[iwt("rakhine_division","Rakhine Division（2026-12-04）")],vstatus="運休/危険",caution=RK)],region="ラカイン州"))
A(route("taungup","sittwe",[opt("船",[step("タングー港","シットウェ","船",None,"約9時間",None,"タングー発 水・土曜 6:30、15:30着（Sittwe）／シットウェ発 月・木曜 6:00（Taungup）")],
  notes=["船内での強盗の心配があるとの記載あり。切符はタングーのMalikha Transportation事務所。"],sources=[WV("Sittwe"),WV("Taungup")],vstatus="運休/危険",caution=RK)],region="ラカイン州"))
A(route("yangon","sittwe",[opt("バス",[step("ヤンゴン","シットウェ","バス","25,000〜35,000チャット","約26時間")],sources=[WV("Sittwe")],vstatus="運休/危険",caution=RK),
  opt("飛行機",[step("ヤンゴン","シットウェ","飛行機","70〜140米ドル")],sources=[WV("Sittwe"),WV("Western Myanmar")],vstatus="不明",caution=RK)],region="ラカイン州"))
A(route("pyay","sittwe",[opt("バス",[step("ピィ","シットウェ","バス","22,000チャット","18時間")],sources=[WV("Pyay"),WV("Sittwe")],vstatus="運休/危険",caution=RK)],region="ラカイン州"))
A(route("magway","mrauk_u",[opt("バス（マンダレー発の便）",[step("マグウェ（エーヤワディ川の橋の近く）","ミャウー","バス","約25,000チャット","約16時間")],sources=[WV("Mrauk U")],vstatus="運休/危険",caution=RK)],region="ラカイン州"))
A(route("taungup","mrauk_u",[opt("ミニバス",[step("タングー","ミャウー","ミニバス","約15,000チャット","12時間",None,"タングー 14:30、16:30")],sources=[WV("Mrauk U")],vstatus="運休/危険",caution=RK)],region="ラカイン州"))
A(route("thandwe","mrauk_u",[opt("船",[step("タンドウェ（ンガパリ）","ミャウー","船","80米ドル（食事つき）","7時間",None,"水・土曜")],notes=["切符はBayview Beach Resortで売る。"],sources=[WV("Thandwe")],vstatus="運休/危険",caution=RK)],flag="correction",region="ラカイン州"))

# existing routes flagged
corrections=[
 {"route":"yangon -> bagan（列車）","flag":"correction","issue":"Seat61の2026年の注意書き：ヤンゴン〜バガン直通列車は走っていない。また外国人には安全上の理由で列車の切符を売っていないとの報告がある。","sources":[S61],"verification_status":"運休/危険"},
 {"route":"mandalay -> hsipaw / pyin_oo_lwin -> hsipaw（列車）","flag":"correction","issue":"Wikivoyage Mandalay・Myanmar：ゴテック鉄橋は2025年8月の戦闘で損傷し、まだ再開していない。ただし2026年1月の報道でピンウールィン〜ゴテックの観光列車（週末）が運行。シーポーまでの直通は不明。","sources":[WV("Mandalay"),WV("Myanmar"),EL("high-passenger-demand-for-pyin-oo-lwin-gokteik-scenic-train-service","Eleven 2026-01-31")],"verification_status":"不明"},
 {"route":"yangon -> ngapali / yangon -> thandwe / pyay -> thandwe / thandwe -> taungup / pyay -> taungup / * -> mrauk_u","flag":"correction","issue":"タンドウェ地区・タングー地区・ミャウー地区は外務省レベル3（2026年10月18日発令の戒厳令地区）。タンドウェ空港は2024年半ばにアラカン軍が制圧し閉鎖（Wikivoyage）。","sources":[{"name":"外務省 危険情報（2026年12月24日）","url":"https://www.anzen.mofa.go.jp/info/pcinfectionspothazardinfo_018.html"},WV("Ngapali")],"verification_status":"運休/危険"},
 {"route":"hpa_an -> myawaddy","flag":"correction","issue":"ミヤワディ地区は外務省レベル3。","sources":[{"name":"外務省 危険情報（2026年12月24日）","url":"https://www.anzen.mofa.go.jp/info/pcinfectionspothazardinfo_018.html"}],"verification_status":"運休/危険"},
 {"route":"yangon -> pyay（列車）","flag":"correction","issue":"既存の料金（アッパー3,900／オーディナリー1,950チャット、8時間30分〜11時間）は古い列車のもの。2026年7月31日から新型DEMU（アッパー20,000／ファースト15,000チャット、約6時間）が毎日運行。","sources":[EL("modern-air-conditioned-demu-train-begins-service-on-yangon-pyay-railway-line","Eleven 2026-08-01")],"verification_status":"運行確認"},
 {"route":"yangon -> twante","flag":"correction","issue":"Wikivoyage Twante：2016年2月、IWTがダラ〜トゥワンテのフェリーはもう走っていないと述べた。既存ルートはダラからピックアップなので影響は小さいが、船の選択肢として載せないよう注意。","sources":[WV("Twante")],"verification_status":"古い情報"},
 {"route":"yangon -> chaung_tha（パテイン乗り換え）","flag":"correction","issue":"同じヤンゴン→パテインのバスが、yangon→pathein では約5時間、chaung_tha の乗り換え案では3〜4時間と書かれていて食い違う（出典が違う）。","sources":[WV("Chaung Tha"),WV("Pathein")],"verification_status":"古い情報"},
 {"route":"yangon -> kinpun / yangon -> kyaiktiyo（バス）","flag":"correction","issue":"料金が既存データ 8,000チャット、Wikivoyage Kyaiktiyo 7,000チャット、Wikivoyage Yangon（Hlaing Thar Yar発）6,000チャットと食い違う。","sources":[WV("Kyaiktiyo"),WV("Yangon")],"verification_status":"古い情報"},
]

stops=[
 dict(id="stop_yangon_aung_mingalar",name="アウンミンガラー・ハイウェイ・バスステーション",name_my="အောင်မင်္ဂလာ အဝေးပြေး",lat=None,lng=None,city="yangon",kind="stop",type="stop",serves="バガン、カロー、マンダレー、タウンジー、バゴー、パアン、モーラミャイン、ピィ、ラシオ方面",source=WV("Yangon")),
 dict(id="stop_yangon_hlaing_thar_yar",name="ラインタヤー・バスステーション（ダゴン・エーヤー・ハイウェイ・バスステーション）",name_my="လှိုင်သာယာ အဝေးပြေး",lat=None,lng=None,city="yangon",kind="stop",type="stop",serves="パテイン、チャウター、グエサウン、チャイティーヨー、モーラミャイン、シットウェ、タンドウェ方面",source=WV("Yangon")),
 dict(id="stop_yangon_central_station",name="ヤンゴン中央駅",name_my="ရန်ကုန်ဘူတာကြီး",lat=None,lng=None,city="yangon",kind="stop",type="stop",serves="列車（マンダレー、ピィ、モーラミャイン、バガン方面）",source=WV("Yangon")),
 dict(id="stop_yangon_advance_booking",name="ヤンゴン鉄道 事前予約窓口（ボージョーアウンサン通り、サクラタワー向かい）",name_my=None,lat=None,lng=None,city="yangon",kind="stop",type="stop",serves="列車の切符（1〜3日前、7:00〜15:00）",source=S61),
 dict(id="stop_yangon_pansodan_jetty",name="パンソーダン船着き場",name_my=None,lat=None,lng=None,city="yangon",kind="stop",type="stop",serves="ダラ行きフェリー",source=iwt("delta_division","Delta Division")),
 dict(id="stop_dala_jetty",name="ダラ船着き場",name_my=None,lat=None,lng=None,city="dalah",kind="stop",type="stop",serves="ヤンゴン行きフェリー",source=iwt("delta_division","Delta Division")),
 dict(id="stop_yangon_lanthit_jetty",name="ランティット（モータン）船着き場",name_my=None,lat=None,lng=None,city="yangon",kind="stop",type="stop",serves="カナウントー行きフェリー（運休中）、ピィ・デルタ方面の船",source=iwt("delta_division1","Delta Division")),
 dict(id="stop_yangon_sawbwagyigone",name="ソーボーヂーゴン・バスステーション（空港近く）",name_my=None,lat=None,lng=None,city="yangon",kind="stop",type="stop",serves="バゴー行きの安いバス",source=WV("Bago (Myanmar)")),
 dict(id="stop_mandalay_kywe_se_kan",name="マンダレー ハイウェイ・バスステーション（チャンミャシュエピィ／チュエセカン）",name_my=None,lat=None,lng=None,city="mandalay",kind="stop",type="stop",serves="長距離バス",source=WV("Mandalay")),
 dict(id="stop_mandalay_station",name="マンダレー中央駅",name_my=None,lat=None,lng=None,city="mandalay",kind="stop",type="stop",serves="列車（切符は2階の窓口）",source=S61),
 dict(id="stop_mandalay_gawwein_jetty",name="マンダレー ゴーウェイン船着き場",name_my=None,lat=None,lng=None,city="mandalay",kind="stop",type="stop",serves="バガン・バモー方面の船",source=WV("Bagan")),
 dict(id="stop_mandalay_pyi_gyi_myat_shin",name="ピィヂーミャッシン・バスステーション（マンダレー）",name_my=None,lat=None,lng=None,city="mandalay",kind="stop",type="stop",serves="シーポー方面バス",source=WV("Hsipaw")),
 dict(id="stop_nyaung_u_jetty",name="ニャウンウー船着き場（バガン）",name_my=None,lat=None,lng=None,city="bagan",kind="stop",type="stop",serves="マンダレー方面の船",source=WV("Bagan")),
 dict(id="stop_bagan_shwe_pyi_bus",name="バガン シュエピィ・ハイウェイ・バスステーション",name_my=None,lat=None,lng=None,city="bagan",kind="stop",type="stop",serves="長距離バス",source=WV("Bagan")),
 dict(id="stop_pathein_highway_bus",name="パテイン ハイウェイ・バスステーション",name_my=None,lat=None,lng=None,city="pathein",kind="stop",type="stop",serves="ガティンジャン・ヤンゴン方面",source=WV("Pathein")),
 dict(id="stop_pathein_city_bus",name="パテイン 市内バス乗り場（シュエモードー・パゴダ近く）",name_my=None,lat=None,lng=None,city="pathein",kind="stop",type="stop",serves="グエサウン・チャウター方面",source=WV("Pathein")),
 dict(id="stop_pyay_station",name="ピィ駅",name_my=None,lat=None,lng=None,city="pyay",kind="stop",type="stop",serves="列車",source=WV("Pyay")),
 dict(id="stop_pyay_highway_bus",name="ピィ ハイウェイ・バスステーション（駅の東 約4km）",name_my=None,lat=None,lng=None,city="pyay",kind="stop",type="stop",serves="長距離バス",source=WV("Pyay")),
 dict(id="stop_hpa_an_clock_tower",name="パアン 時計塔（交通の中心）",name_my=None,lat=None,lng=None,city="hpa_an",kind="stop",type="stop",serves="乗り合いタクシー・バス",source=WV("Hpa-an")),
 dict(id="stop_mawlamyine_bus",name="モーラミャイン バスステーション（マウン通り）",name_my=None,lat=None,lng=None,city="mawlamyine",kind="stop",type="stop",serves="長距離バス",source=WV("Mawlamyine")),
 dict(id="stop_ye_bus",name="イェー バスステーション",name_my=None,lat=None,lng=None,city="ye",kind="stop",type="stop",serves="モーラミャイン方面",source=WV("Ye")),
 dict(id="stop_naypyidaw_myoma",name="ネピドー ミョーマ・バスステーション",name_my=None,lat=None,lng=None,city="naypyidaw",kind="stop",type="stop",serves="ヤンゴン方面バス",source=WV("Naypyidaw")),
 dict(id="stop_loikaw_bus",name="ロイコー バスステーション",name_my=None,lat=None,lng=None,city="loikaw",kind="stop",type="stop",serves="カロー・タウンジー方面",source=WV("Loikaw")),
 dict(id="stop_kalaw_bus",name="カロー 中央バス乗り場",name_my=None,lat=None,lng=None,city="kalaw",kind="stop",type="stop",serves="バス",source=WV("Kalaw")),
 dict(id="stop_kinpun_truck",name="キンプン トラック乗り場",name_my=None,lat=None,lng=None,city="kinpun",kind="stop",type="stop",serves="ゴールデンロックへのトラック",source=WV("Kyaiktiyo")),
 dict(id="stop_sittwe_bus",name="シットウェ バスステーション（町から約4km）",name_my=None,lat=None,lng=None,city="sittwe",kind="stop",type="stop",serves="ミャウー方面",source=WV("Sittwe")),
 dict(id="stop_mrauk_u_bus",name="ミャウー ハイウェイ・バスステーション（町の北西2km）",name_my=None,lat=None,lng=None,city="mrauk_u",kind="stop",type="stop",serves="長距離バス",source=WV("Mrauk U")),
 dict(id="stop_thandwe_bus",name="タンドウェ バスステーション",name_my=None,lat=None,lng=None,city="thandwe",kind="stop",type="stop",serves="長距離バス",source=WV("Thandwe")),
]
out={"meta":{"title":"ミャンマー路線 追加調査データ（途中版）","checked":C,"note":"routes.json と同じ形に、flag（new/correction）、verification_status（運行確認/古い情報/運休/危険/不明）、ticket、boarding_stops を追加。料金・時間はすべて目安。","disclaimer":"出典の多くは数年前の情報。出発前に現地で確認してください。"},
 "places":places,"stops":stops,"routes":routes,"corrections_to_existing":corrections}
exec(open("t2_extra.py").read())
# --- T-2: 緯度経度の補完（coords_overrides.json、出典つき）---
import os as _os
if _os.path.exists("coords_overrides.json"):
    _co=json.load(open("coords_overrides.json"))
    for _p in places:
        _c=_co["places"].get(_p["id"])
        if _c and _p.get("lat") is None:
            _p["lat"],_p["lng"],_p["coord_source"]=_c
    for _s in stops:
        _c=_co["stops"].get(_s["id"])
        if _c and _s.get("lat") is None:
            _s["lat"],_s["lng"],_s["coord_source"]=_c
        elif _s.get("lat") is None:
            _s["coord_source"]="未取得："+_co["not_found"].get(_s["id"],"")
json.dump(out,open("routes_new.json","w"),ensure_ascii=False,indent=1)
import collections
print("places",len(places),"stops",len(stops),"routes",len(routes),"corrections",len(corrections))
print(collections.Counter(r["region"] for r in routes))
print(collections.Counter(o["verification_status"] for r in routes for o in r["options"]))
