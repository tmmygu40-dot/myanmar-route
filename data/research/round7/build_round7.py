#!/usr/bin/env python3
# 第7弾：ハットリくんの情報を原典で確認。python3 build_round7.py
import json, os, re
HERE=os.path.dirname(os.path.abspath(__file__))
C="2026-12-29"
def S(name,url,date=None):
 s={"name":name,"url":url,"checked":C}
 if date:s["date"]=date
 return s
def sme(to):
 return S(f"Shwe Mandalar Express 予約サイト Yangon→{to}（2026-12-30発）",f"https://shwemandalarexpress.com.mm/buses/Yangon/{to}?departureDate=2026-12-30&passenger=local&seat=1",C)

OLD_T=S("Shwe Mandalar Express ヤンゴン→タウンジー 路線詳細（URLの日付は2026-04-24）","https://shwemandalarexpress.com.mm/bus/route-details/247/6370/Yangon/Taunggyi?departureDate=2026-04-24&passenger=local&seat=1&tabKey=sector_ypO3OKWn0zrw","2026-04-24")
ELITE=S("Elite Express 公式 Today Trips（2026-12-29確認）","https://www.eliteexpressmyanmar.com/mm/today-trips-mm?start=0",C)
GNLM_P=S("GNLM「Yangon-Pyay DEMU train service to kick off on 31 July」（2026-07-25）","https://www.gnlm.com.mm/yangon-pyay-demu-train-service-to-kick-off-on-31-july/","2026-07-25")
IRR=S("The Irrawaddy「Thousands Flee as Myanmar Regime Burns Villages in Push for Key Sagaing Road」（2026-12-16）","https://www.irrawaddy.com/news/burma/thousands-flee-as-myanmar-regime-burns-villages-in-push-for-key-sagaing-road.html","2026-12-16")
MCDM=S("Moe Maka「December 29, 2026 (m.CDM Domestic News)」","https://moemaka.net/eng/2026/12/december-29-2026-m-cdm-domestic-news/","2026-12-29")
KTR=S("GNLM「MR rolls out battery-powered, air-con service on NPT-MDY line」（2025-11-19）","https://www.gnlm.com.mm/mr-rolls-out-battery-powered-air-con-service-on-npt-mdy-line/","2025-11-19")
MAD=S("GNLM「Thayezay-Madaya train to resume during Taungpyone Festival」（2026-08-13）","https://www.gnlm.com.mm/thayezay-madaya-train-to-resume-during-taungpyone-festival/","2026-08-13")

FB="https://www.facebook.com/groups/"
def fb(path,date=None):
 return S("Facebookグループの投稿"+(f"（{date}）" if date else "")+"（ハットリくん確認）",FB+path,date)

JA={"yangon":"ヤンゴン","taunggyi":"タウンジー","kalaw":"カロー","hpa_an":"パアン","pindaya":"ピンダヤ","mandalay":"マンダレー","kyaukse":"チャウッセー","minbu":"ミンブ","yenangyaung":"イェナンジャウン","gangaw":"ガンゴー","shwebo":"シュエボ"}

def P(operator,numbers,url,name=None):
 out=[]
 for label,num in numbers:
  digits=re.sub(r"\D","",num)
  tel="+95"+digits[1:] if digits.startswith("0") else "+" + digits
  out.append({"operator":operator,"label":label,"phone":num,"tel":tel,"source":S(name or operator+" 公式ページ",url),"checked":C})
 return out

PH={
"sme":P("Shwe Mandalar Express",[("公式サイトの連絡先","09765461126"),("公式サイトの連絡先","09760410430")],"https://shwemandalarexpress.com.mm/","Shwe Mandalar Express 公式サイト（shwemandalarexpress.com.mm）"),
"mm":P("Mandalar Minn Express",[("コールセンター","09 772 889 998")],"https://www.mandalarminn.com.mm/"),
"jj":P("JJ Express",[("ホットライン","+95 9772823000"),("ヤンゴン アウンミンガラー窓口","09-977181230")],"https://www.jjexpress.net/contact_us"),
"famous":P("Famous Traveller Express",[("窓口","09-9788113366")],"https://famoustravellerinternational.com/contact"),
"myat":P("Myat Mandalar Tun Express",[("ヤンゴン窓口","09 2050907"),("ヤンゴン窓口","09 2050919")],"https://www.myatmandalartun.com/form/contact.html"),
"elite":P("Elite Express",[("コールセンター","09 977 838 311")],"https://www.eliteexpressmyanmar.com/"),
}



routes=[]; updates=[]
def add(a,b,title,mode,fare,time,dep,depart,notes,sources,status="不明",caution=None,phones=None,both=False,ticket=None):
 o={"title":title,"steps":[{"from":JA[a],"to":JA[b],"mode":mode,"fare":fare,"time":time,"depart":depart}],
 "fare":fare,"time":time,"departure":dep,"notes":notes,"caution":caution,"sources":sources,"status":"目安",
 "checked":C,"verification_status":status,"ticket":ticket or {"where_to_buy":None,"how":None,"advance_needed":None,"notes":["切符の買い方は未確認です。"],"source":[]},
 "boarding_stops":[],"verification_evidence":sources}
 if phones:o["operator_phones"]=PH[phones]
 routes.append({"from":a,"to":b,"both":both,"flag":"new","options":[o],"tips":[]})

def tip(a,b,text,src):
 t={"text_ja":text,"source":src,"checked":C}
 if src.get("date"):t["date"]=src["date"]
 updates.append({"type":"tip","from":a,"to":b,"tip":t})

NRC="予約サイトに、国民登録証（NRC）を持参するよう表示されています。"
AM="ヤンゴン アウンミンガラー・ハイウェイ・バスステーション"
def online(src):
 return {"where_to_buy":"バス会社の予約サイト","how":"オンラインの予約サイトに便が表示されています。","advance_needed":None,"notes":["出発前に会社へ確認してください。"],"source":[src]}

st=sme("Taunggyi")
add("yangon","taunggyi","高速バス（Shwe Mandalar Express・VIP）","バス","70,000〜75,000チャット","15時間",AM,"19:00",
 ["19:00発のVIP。2026-12-30発の表示は75,000チャット（表示範囲70,000〜75,000チャット）で、確認時は売り切れでした。",
  "2026-04-24の日付の詳細ページも、19:00発・75,000チャット、乗り場はアウンミンガラー、降車地はタウンジー・ハイウェイ・バスステーションです。",
  "ピョーベ、カロー、アウンバン、ヘーホー、シュエニャウンを通ります。",NRC],
 [st,OLD_T],caution=NRC,phones="sme",ticket=online(st))
add("yangon","kalaw","高速バス（Shwe Mandalar Express・タウンジー行き）","バス","70,000〜75,000チャット","15時間（タウンジーまでの表示）",AM,"19:00",
 ["19:00発のVIP。カローも降車地になっていますが、表示の時間は終点タウンジーまでのものと考えられます。2026-12-30発は確認時に売り切れでした。",NRC],
 [sme("Kalaw"),OLD_T],caution=NRC,phones="sme",ticket=online(sme("Kalaw")))
hp=sme("Hpa-An")
add("yangon","hpa_an","朝のバス（Shwe Mandalar Express・外国人不可）","バス","17,000〜20,000チャット","8時間",AM,"09:00",
 ["2026-12-30発の検索で表示されたのは09:00発の1便（20,000チャット、表示範囲17,000〜20,000チャット）。確認時は売り切れでした。チャイトー、タトン経由。",
  "この便には「Foreigner Not Allow（外国人不可）」と、国民登録証（NRC）持参の表示があります。"],
 [hp],caution="外国人不可の表示がある便です（2026-12-29確認）。国民登録証（NRC）も必要です。",phones="sme",ticket=online(hp))
add("yangon","pindaya","高速バス（Elite Express・ビジネス）","バス","70,000チャット",None,"ヤンゴン（乗り場は不明）","17:30",
 ["Elite Express公式の「今日の便」に、ヤンゴン17:30発→ピンダヤ、ビジネスクラス70,000チャットの表示がありました。確認時は満席でした。",
  "ヤンゴンでの乗り場と、2026年8月に運行を始めたという情報は確認できていません。"],
 [ELITE],phones="elite")
add("mandalay","kyaukse","列車（ネピドー行き・チャウッセー停車）","列車",None,None,"マンダレー中央駅","06:00",
 ["2025年11月22日開始と発表されたネピドー〜マンダレーのエアコン列車。マンダレー06:00発、ネピドー11:00着（全体で5時間）。途中停車はチャウッセー、タジー、ピョーベ、タッコンです。",
  "全区間の料金は普通15,000チャット、上等20,000チャット。チャウッセーまでの料金と到着時刻は確認できていません。",
  "古い情報です。今も同じ時刻で走っているかは確認してください。"],
 [KTR],"古い情報",ticket={"where_to_buy":"オンラインのMMQR決済、または駅","how":"2025年11月の発表では、オンラインで5日前から購入できました。","advance_needed":"駅では上等は3日前、普通は1日前までの予約が必要とされていました（2025年11月）。","notes":[],"source":[KTR]})

FBNOTE="確認中：ハットリくん確認・FB投稿。出典は1件だけです。"
add("yangon","minbu","高速バス（Shwe Mandalay Express／ရွှေမန္တလေး Express）","バス","65,000〜70,000チャット",None,"ヤンゴン（乗り場は不明）","07:35",
 ["投稿の会社名は「ရွှေမန္တလေး Express」（Shwe Mandalay Express）。Shwe Mandalar Expressと同じ会社かは確認できていないため、別の名前のまま載せています。",
  "ヤンゴン〜マグウェ〜ミンブ。07:35発 VIP 70,000チャット、18:30発 普通65,000チャット。",
  "Facebookの公開プレビューで上記の料金と時刻を確認しました。投稿日2026-12-28はハットリくんの報告によるものです。ハットリくん確認・FB投稿。"],
 [fb("829391174360310/permalink/2180091299290284/","2026-12-28")])
add("yangon","yenangyaung","高速バス（Lin Htet Kyal Express）","バス","50,000チャット",None,"ヤンゴン（乗り場は不明）","18:00",
 ["18:00発、普通席50,000チャット。ヤンゴンからチャウパダウン、グエピィンを通り、イェナンジャウンなどへ向かう便です。",
  "Facebookの公開プレビューで確認しました。投稿によって料金などが少し違うとのことです。投稿日は不明。ハットリくん確認・FB投稿。"],
 [fb("829391174360310/permalink/2179048579394556/")])
add("yangon","gangaw","高速バス（High Class Express・確認中）","バス","180,000チャット",None,AM,"15:00",
 ["アウンミンガラー発、15:00、180,000チャット。Facebookの公開プレビューでは会社名しか確認できず、ガンゴー行きの時刻と料金は確認中です。",
  "投稿日2026-12-27はハットリくんの報告によるものです。ハットリくん確認・FB投稿。出発前に必ず確認してください。"],
 [fb("829391174360310/permalink/2179175869381827/","2026-12-27")],
 caution="マグウェ地域では戦闘の影響で道路の状況が変わることがあります。")

JA.update({"loikaw":"ロイコー","myaungmya":"ミャウンミャ"})
LK=fb("829391174360310/permalink/2181405929158821/","2026-12-29")
MK=fb("1694186790735573/permalink/3794879983999566/","2026-12-29")
MOFA=S("外務省 海外安全情報「ミャンマーの危険情報」（2026年12月24日）","https://www.anzen.mofa.go.jp/m/mbhazardinfo1_018.html","2026-12-24")
danger="カヤー州は戦闘が続いてきた危険な地域です。外務省の安全情報を確認し、出かける前に最新情報を確認してください。"
add("yangon","loikaw","高速バス（Shwe Kinnari Express・確認中）","バス","65,000チャット",None,"ヤンゴン（乗り場は不明）","16:00",
 ["カロー、ティキット、ナウンタヤー、ピンローン経由のロイコー行き。16:00発、65,000チャット。",
  "Facebookの公開プレビューでは会社名と経路を確認しました。出発時刻・料金・投稿日2026-12-29はハットリくんが確認したものです。ハットリくん確認・FB投稿。",
  "バスの広告があっても、カヤー州が安全になったという意味ではありません。"],
 [LK,MOFA],status="運休/危険",caution=danger)
routes[-1]["options"][0]["warning_reasons"]=[danger]
routes[-1]["options"][0]["steps"][0]["from"]="ヤンゴン"

add("mandalay","myaungmya","高速バス（Myat Mandalar Tun・17:30発・確認中）","バス","60,000チャット",None,"マンダレー","17:30",
 ["マンダレー17:30発→ミャウンミャ、60,000チャット。",
  "Facebookの公開プレビューでは会社名を確認しました。ミャウンミャ行きの時刻・料金・投稿日2026-12-29はハットリくんが確認したものです。ハットリくん確認・FB投稿。",
  "MMBusTicketの同じ会社の便（18:00発、65,000チャット）とは時刻と料金が違います。予約前に確認してください。Facebook投稿の電話番号は載せていません。"],
 [MK],caution="MMBusTicketでは、マンダレー→ミャウンミャのMyat Mandalar Tun Expressに「外国人不可」（Foreigner Not Allow）と表示されています。この便に外国人が乗れるかは不明です。")

add("yangon","shwebo","高速バス（Shwe Thitsar Express／ရွှေသစ္စာ Express）","バス","65,000チャット",None,"ヤンゴン（乗り場は不明）","16:00",
 ["16:00発、65,000チャット。Facebookの公開プレビューで確認しました。投稿日2026-12-26はハットリくんの報告によるものです。ハットリくん確認・FB投稿。"],
 [fb("1279509466301626/permalink/2264120934507136/","2026-12-26")],
 caution="2026年12月、シュエボ〜マンダレー道路周辺で戦闘があり、シュエボ〜マンダレー道路の迂回路も封鎖されたと報道されています。出発前に道路の状況を確認してください。")
routes[-1]["options"][0]["sources"].append(MCDM)
routes[-1]["options"][0]["sources"].append(IRR)

def agents(a,b,name,nums):
 r=next(r for r in routes if r["from"]==a and r["to"]==b)
 o=r["options"][0]
 src=o["sources"][0]
 o["agent_phones"]=[{"operator":name,"type":"agent","label":"切符販売所","phone":n,
   "tel":"+95"+re.sub(r"\D","",n)[1:],"source":dict(src),"post_date":src.get("date"),"checked":C,
   "note":"Facebook投稿に書かれた切符販売所の番号です。バス会社の公式ページで確認した番号ではありません。ハットリくん確認・FB投稿。"} for n in nums]
agents("yangon","minbu","Shwe Mandalay Express の切符販売所",["09-666625788","09-666625688"])
agents("yangon","yenangyaung","Lin Htet Kyal Express の切符販売所",["09-666625788","09-666625688"])
agents("yangon","gangaw","High Class Express の切符販売所",["09 796832545","09 979355600","09 788574074"])
agents("yangon","loikaw","Shwe Kinnari の切符販売所",["09 421 744 523"])

closure="シュエボ〜マンダレー道路は2026年12月10日から軍事状況により一時閉鎖され、12月28日にも再開していないとの警告が出ています。12月16日の報道では迂回路も封鎖されたとされています。料金や所要時間が大きく変わる可能性があります。出発前に道路の状況を確認してください。"
updates.append({"type":"shwebo","from":"mandalay","to":"shwebo","caution":closure,"sources":[MCDM,IRR]})
tip("mandalay","shwebo",closure,MCDM)
tip("mandalay","shwebo","2026年12月16日のイラワジ報道：ザガイン〜シュエボの道路をめぐってウェッレッ郡で戦闘があり、シュエボ〜マンダレー道路の迂回路も封鎖されたとされています。",IRR)
tip("ye_u","shwebo","2026年12月、シュエボ〜マンダレー道路が一時閉鎖され、12月28日時点でも再開していないとの警告が出ています。シュエボを通ってマンダレー方面へ向かう場合も、出発前に道路の状況を確認してください。",MCDM)

tip("yangon","pyay","GNLM（2026年7月25日）：73列車はヤンゴン05:30発→ピィ11:30着。帰りは74列車、ピィ13:00発→ヤンゴン19:00着。全区間はファースト15,000チャット、アッパー20,000チャット（目安）。鉄道のオンライン予約（ORTP）で購入できると報じられました。",GNLM_P)
tip("mandalay","madaya","GNLM（2026年8月13日）：マンダレー〜マダヤの列車は2019年8月以降止まっており、当時は祭りの期間（8月19日〜9月1日）だけテェゼー〜マダヤ間を運行する計画でした。現在の運行と、マダヤ行き1,000チャットという料金は確認中です。",MAD)
tip("yangon","hpa_an","HS ExpressのFacebook投稿：ヤンゴン〜パアン、07:30発 VIP 30,000チャット、11:30発 普通20,000チャット（目安）。パアン行きが1日7便という話は元の投稿が分からず確認中です。投稿日2026-12-06はハットリくん確認です。",fb("243659690352713/permalink/2003168331068498/","2026-12-06"))
tip("yangon","wakema","確認中：ヤンゴン発ワケーマ行きは、最終便が13時頃という情報があります（FB投稿・ハットリくん確認、2026年10月21日の投稿とのこと）。こちらで確認できたのは、ヤンゴンからワケーマへ何時までバスがあるかという質問だけで、13時という回答は確認できていません。",fb("1234137970401520/permalink/2566197803862190/","2026-10-21"))

# 既存の行き方に電話番号を付ける。会社がその行き方を運行していると読めるものだけ。
def ph(key,a,b,titles=None):
 updates.append({"type":"phones","from":a,"to":b,"titles":titles,"phones":PH[key]})

for b in ["pyu","penwegon","kyauktaga","nyaunglebin","daik_u"]:
 ph("sme","mandalay",b,["長距離バスの途中下車（マンダレー→バゴー便）"])
for b in ["kyaukse","pakokku","monywa"]:
 ph("sme","yangon",b,["高速バス（Shwe Mandalar Express）"])
ph("sme","yangon","wundwin",["高速バス（途中下車）"])
ph("sme","yangon","pyawbwe",["高速バス（Shwe Mandalar Express、タウンジー方面の便）"])
ph("sme","yangon","meiktila",["高速バス（2026-12-30発の予約サイト表示）"])
ph("mm","yangon","meiktila",["高速バス（2026-12-30発の予約サイト表示）"])
for b in ["kyaukse","wundwin","pyawbwe","yamethin"]:
 ph("mm","yangon",b,["高速バス（Mandalar Minn Express）"])
ph("mm","yangon","myingyan",["高速バス（Mandalar Minn Express の路線一覧）"])
ph("mm","yangon","hpa_an",["バス"])
ph("mm","yangon","thanbyuzayat",["バス"])
ph("jj","yangon","ngwe_saung",["直通バス（乗り換えなし）"])
ph("jj","yangon","chaung_tha",["直通バス"])
ph("jj","yangon","pathein",["バス"])
ph("jj","bagan","nyaung_shwe",["エアコンバス"])
for b in ["myaungmya","pyapon","bogale"]:
 ph("myat","mandalay",b,["長距離バス（Myat Mandalar Tun Express）"])

# JJ Express 公式ページの主な路線
JJ=S("JJ Express 公式 お問い合わせページ（主な路線一覧）","https://www.jjexpress.net/contact_us")
# 既存路線を変えないよう、会社の電話だけ路線単位で付ける
route_phones=[]
def rp(key,a,b,src):
 route_phones.append({"from":a,"to":b,"phones":[dict(x,route_source=src) for x in PH[key]]})
for a,b in [("yangon","mandalay"),("yangon","bagan"),("mandalay","nyaung_shwe")]:
 pass
rp("jj","yangon","mandalay",JJ)
rp("jj","yangon","bagan",JJ)
FA=S("Famous Traveller Express 公式 お問い合わせページ（主な路線一覧）","https://famoustravellerinternational.com/contact")
for a,b in [("yangon","mandalay"),("mandalay","kalaw"),("mandalay","monywa"),("yangon","pindaya")]:
 pass
for a,b in [("yangon","mandalay"),("mandalay","monywa"),("bagan","monywa"),("mandalay","pakokku")]:
 pass
rp("famous","yangon","mandalay",FA)
rp("famous","bagan","monywa",FA)
rp("famous","mandalay","monywa",FA)
rp("famous","mandalay","kalaw",FA)
rp("famous","yangon","myawaddy",FA)

# Famous Traveller の一覧にあるが、そのまま対応しない区間は入れない。上の候補は下で絞る。
route_phones[:]=[x for x in route_phones if (x["from"],x["to"]) in [("yangon","mandalay"),("yangon","bagan")]]
rp("famous","mandalay","monywa",FA)

for _r in routes:
 if _r["to"]=="shwebo":
  for _o in _r["options"]: _o["caution"]=closure

data={"meta":{"title":"ミャンマー路線 追加調査データ 第7弾（ハットリくん情報の確認と電話番号）","checked":C,
 "note":"料金・時間はすべて目安。既存の運休・危険の表示は解除しない。","preserve_direction":True},
 "places":[],"stops":[],"routes":routes,"corrections_to_existing":[],"verification_log":[],
 "common_problems":[{
 "id":"foreigner_nrc_round7","title_ja":"外国人は乗れない高速バスや、国民登録証が必要な高速バスがある",
 "text_ja":"Shwe Mandalar の予約サイトでは、ヤンゴン→パアンの09:00便（2026-12-30発）に「Foreigner Not Allow（外国人不可）」と国民登録証（NRC）持参の表示がありました。そのほかの便にもNRC持参の表示があります。買う前に便ごとの表示を確認してください。",
 "source":hp,"date":C,"checked":C,"applies_to":"高速バス"}
 ],
 "option_updates":updates,"route_phone_updates":route_phones}
json.dump(data,open(os.path.join(HERE,"routes_new.json"),"w"),ensure_ascii=False,indent=1)
print("routes",len(routes),"updates",len(updates),"route phones",len(route_phones))
