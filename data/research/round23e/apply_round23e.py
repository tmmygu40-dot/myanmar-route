"""ハットリくん調査F（2026-12-30）。運休・危険は解除しない。"""
import copy, json, re
from pathlib import Path

PATH = Path(__file__).resolve().parents[2] / "routes.json"
C = "2026-12-30"
TAG = "2025年以降の情報が見つからない"

def S(name, url=None, date=None):
    s = {"name": name, "url": url, "checked": C}
    if date:
        s["date"] = date
    return s

STAR = S("Star Palace Travel 予約ページ（2026-12-20発）",
 "https://www.starpalacetravel.com/bus/route-details/99/2452/Pathein/Ngwe%20Saung?departureDate=2026-12-20&passenger=local&seat=1&tabKey=sector_R0ZorSvk78DL","2026-12-20")
def FB(date, group, post):
    return S(f"Facebook投稿（投稿日{date}、ハットリくん調べ）",
             f"https://www.facebook.com/groups/{group}/permalink/{post}/", date)

BAGAN2=FB("2026-09-06","236005362081413","1391240736557864")
KY2=FB("2026-10-30","371359454659845","1687363276392783")
KOFIND=("https://www.findglocal.com/MM/Yangon/164992800021885/Ko-Linn-"
 "%E1%80%A1%E1%80%B1%E1%80%AC%E1%80%84%E1%80%BA%E1%80%99%E1%80%82%E1%80%BA%E1%80%9C%E1%80%AC%E1%80%A1%E1%80%9D%E1%80%B8%E1%80%95%E1%80%BC%E1%80%B8%E1%80%80%E1%80%AC%E1%80%B8%E1%80%80%E1%80%BC%E1%80%AE%E1%80%B8%E1%80%9D%E1%80%84%E1%80%BA%E1%80%B8")
KO=S("Findglocal Ko Linn（Yoe Yoe Layの告知、2026-11-02）",KOFIND,"2026-11-02")
KHINE=S("Findglocal Ko Linn（Khine Wadiの告知、2026-07-02）",KOFIND,"2026-07-02")
DVB=S("DVB（ビルマ語、2026-11-21）","https://burmese.dvb.no/post/886858","2026-11-21")
TM=FB("2026-08-03","909558917398102","1590809739273013")
PYAY=FB("2026-04-23","4528318323848017","27101582389428289")
RIDER=S("乗車した人の動画投稿（2026-07-20、ハットリくん調べ、URLなし）",None,"2026-07-20")
TRAIN=S("train.devulg.com 列車時刻表（日付なし、2026-12-30確認）","https://train.devulg.com/get_train_table.php?train_id=36")
AK=S("切符販売所AKの投稿（2026-11-01という日付の報告、ハットリくん調べ、URLなし）",None,"2026-11-01")

def main():
 d=json.loads(PATH.read_text())
 places={p["id"]:p["ja"] for p in d["places"]}

 def R(a,b):
  hits=[r for r in d["routes"] if (r["from"],r["to"])==(a,b)]
  if len(hits)!=1: raise SystemExit(f"路線の特定に失敗: {a} {b}")
  return hits[0]

 def tip(r,text,s,top=False):
  t={"text_ja":text,"source":copy.deepcopy(s),"checked":C}
  if s.get("date"): t["date"]=s["date"]
  tips=r.setdefault("tips",[])
  if not any(x.get("text_ja")==text for x in tips):
   if top: tips.insert(0,t)
   else: tips.append(t)

 def add_option(a,b,title,mode,fare=None,time=None,dep=None,notes=(),sources=(),status="不明",caution=None):
  r=R(a,b)
  if any(o.get("title")==title for o in r["options"]): return
  if all(o.get("verification_status")=="運休/危険" for o in r["options"]):
   raise SystemExit("運休・危険の路線には追加しません")
  fr,to=places[a],places[b]
  nn=list(notes)+["料金・時間は目安です。行く前に現地で確認してください。確認日：2026-12-30。"]
  if r.get("both"):
   nn.append(f"{fr}→{to}についての情報です。反対向きの時刻や料金は現地で確認してください。")
  o={"title":title,"steps":[{"from":fr,"to":to,"mode":mode,"fare":fare,"time":time,"depart":dep}],
     "fare":fare,"time":time,"departure":dep,"notes":nn,"caution":caution,
     "sources":copy.deepcopy(list(sources)),"verification_evidence":copy.deepcopy(list(sources)),
     "status":"目安","checked":C,"verification_status":status,"flag":"new",
     "ticket":{"where_to_buy":None,"how":None,"advance_needed":None,"notes":[],"source":[]},
     "stops":[],"boarding_stops":[]}
  r["options"].append(o)

 def existing(a,b,titles):
  hits=[o for o in R(a,b)["options"] if o.get("title") in titles]
  if len(hits)!=1: raise SystemExit(f"行き方の特定に失敗: {a} {b}")
  return hits[0]

 def sources(o,extra):
  for field in ["sources","verification_evidence"]:
   arr=o.setdefault(field,[])
   for s in extra:
    if not any(x.get("url")==s.get("url") and x.get("name")==s.get("name") for x in arr):
     arr.append(copy.deepcopy(s))

 def note(o,text):
  if text not in o.setdefault("notes",[]): o["notes"].append(text)

 # パテイン→グエサウン：別々の2つの出典が一致
 o=existing("pathein","ngwe_saung",["ハイエース（FB投稿・未確認）","ハイエース（Star Palace Travelなど）"])
 assert o["verification_status"] in ("不明","運行確認")
 o["title"]="ハイエース（Star Palace Travelなど）"
 o["verification_status"]="運行確認"
 o["time"]="約2時間"
 o["steps"][0]["time"]="約2時間"
 sources(o,[STAR])
 o["notes"]=[n for n in o["notes"] if not n.startswith("Facebook投稿（投稿日2026-11-06、ハットリくん調べ）1件")]
 o["notes"]=[("ハイエース、10:05発、35,000チャット（目安）。Star Palace Travelの掲載でも同じです。" if n.startswith("ハイエース、10:05発") else n) for n in o["notes"]]
 note(o,"2026年11月6日のFacebook投稿（ハットリくん調べ）と、Star Palace Travelの2026年12月20日発の予約ページで、出発時刻と料金が一致したため運行確認にしました。")

 # バガン→カロー：同じ会社の告知の再投稿
 o=existing("bagan","kalaw",["Bagan Thar（FB投稿・未確認）"])
 sources(o,[BAGAN2])
 note(o,"2026年9月6日の別のFacebook投稿にも、Bagan Tharの7:30発45,000チャット、11:00発40,000チャットが載っています（目安、ハットリくん調べ）。公開部分を見ると、2026年9月9日の投稿と同じBagan Tharの告知に見えるため、独立した2つ目の出典とは数えず、不明のままです。")

 # チャイティーヨー→モーラミャイン
 first=S("Facebook投稿（Yoe Yoe Lay、投稿日2026-11-30、ハットリくん調べ・未確認）",
 "https://www.facebook.com/groups/23923530727232511/permalink/29882280458024145/","2026-11-30")
 add_option("kyaiktiyo","mawlamyine","Yoe Yoe Lay（不明）","バス（Yoe Yoe Lay）",
  notes=["2026年10月30日と11月30日のFacebook投稿に、Yoe Yoe Layのヤンゴン〜チャイティーヨー〜モーラミャイン方面の便が載っています（ハットリくん調べ）。10月30日の報告では、ヤンゴンを08:00〜08:30に出発し、30,000〜35,000チャット（目安）。チャイティーヨーからの時刻と料金は不明です。どちらもYoe Yoe Layの告知に当たるため、独立した2つの出典とは数えず不明です。"],
  sources=[KY2,first],
  caution="Yoe Yoe Layには外国人が乗れない便があります（MMBusTicket、2026年12月15日の便、ハットリくん調べ）。予約サイトで確認してください。")

 for a,b in [("hpa_an","kyaiktiyo"),("thaton","hpa_an")]:
  add_option(a,b,"Yoe Yoe Layの直通便（不明）","バス（Yoe Yoe Lay）",
   notes=["2026年11月2日、Ko LinnのページにYoe Yoe Layの直通便の告知が載りました。チャイティーヨー、タトン、モーラミャイン、パアンなどを通る毎日の路線です。時刻と料金は書かれていません。以前のFacebook報告は日付がないため不明です。"],
   sources=[KO],
   caution="Yoe Yoe Layには外国人が乗れない便があります（MMBusTicket、2026年12月15日の便、ハットリくん調べ）。予約サイトで確認してください。")

 add_option("ye","mawlamyine","Khine Wadi（不明）","バス（Khine Wadi）",
  notes=["2026年7月2日のKhine Wadiの告知に、ヤンゴン→モーラミャイン→ムドン→タンビュザヤット→イェーのバスが載っています。ヤンゴン発は8:00、9:30、15:00、17:00（目安）で、イェーからモーラミャインへ行く方向の時刻と料金は不明です。"],
  sources=[KHINE])

 add_option("yangon","nyaungdon","長距離バス（2026年11月の報道）","長距離バス",
  notes=["DVB（2026年11月21日）は、ヤンゴンのダゴン・エーヤーとラインタヤーの長距離バスターミナルから、ニャウンドンなどへ車が出ており、運賃が値上がりしていると報じています。ヤンゴン〜エーヤワディ地域では、1人10,000〜15,000チャット程度から、11月第2週に17,000〜30,000チャット程度になりました（目安）。ニャウンドンだけの料金は書かれていません。"],
  sources=[DVB])

 add_option("yangon","mawlamyinegyun","長距離バス（2026年11月の報道）","長距離バス",
  fare="17,000チャット（目安）",
  notes=["DVB（2026年11月21日）によると、モーラミャインジュン〜ヤンゴンの長距離車は1席10,000チャットから17,000チャット（目安）に値上がりしました。ヤンゴンのダゴン・エーヤーとラインタヤーのターミナルから出る車があります。"],
  sources=[DVB])

 add_option("taungoo","meiktila","車（旧道・不明）","車（旧道）",
  dep="タウンングー 14:30〜15:00ごろ発",
  notes=["2026年8月3日のFacebook投稿：メイクテーラとタウンングーを旧道で結ぶ車。メイクテーラ発6:00、タウンングーからの帰りは14:30〜15:00ごろ（目安、ハットリくん調べ）。投稿の公開部分は2026年8月4日の車についての案内です。料金は不明です。"],
  sources=[TM])

 tip(R("katha","bhamo"),"2025年6月12日のFacebook投稿は、マンダレー→バモーの車が1人250,000チャット（目安）という内容で、カタからの便の情報はありません（ハットリくん調べ）。カタ→バモーの確認には使っていません。",
     S("Facebook投稿（2025-06-12、マンダレー→バモー、ハットリくん調べ、URLなし）",None,"2025-06-12"))

 tip(R("pyay","shwedaung"),"2026年4月23日、シュエダウとピィの間で貸し切りの乗用車を出すという広告がありました。この報告は路線バスの確認ではありません。料金と時刻は不明です。",PYAY)

 # マンダレー→タダウー
 o=existing("mandalay","tada_u",["列車（FB投稿・未確認）"])
 dep="マンダレー 夕方17:30発（目安）"
 o["departure"]=dep
 o["steps"][0]["depart"]=dep
 o["time"]="約1時間30分"
 o["steps"][0]["time"]="約1時間30分"
 o["notes"]=[n for n in o["notes"] if not n.startswith("夕方の列車の出発時刻は要確認")]
 note(o,"夕方の列車はマンダレー17:30発、タダウー19:00着、約1時間30分（目安）。乗車した人の2026年7月20日の動画投稿では、5:00と17:30の列車があり、料金は1,500チャット（目安）です。別の投稿には17:15という時刻もありました。出発前に時刻を確認してください。")
 sources(o,[RIDER,TRAIN])
 assert o["verification_status"]=="不明"

 # ダウェイ⇄コータウン
 boat="運休あり・要確認：ダウェイ⇄コータウンの船は、切符販売所AKの投稿によると、2026年11月3日に再開、11月10日に運休、11月16日に再開しました（不明・未確認）。"
 add_option("dawei","kawthaung","船（運休あり・要確認）","船",
  notes=[boat,"この投稿の日付は2026年11月1日と報告されていますが、11月10日と16日の話も含まれているため、投稿日は要確認です。"],
  sources=[AK],caution=boat)
 tip(R("dawei","kawthaung"),boat,AK,top=True)

 for k in [("hpa_an","kyaiktiyo"),("thaton","hpa_an"),("ye","mawlamyine"),("yangon","nyaungdon"),
           ("yangon","mawlamyinegyun"),("taungoo","meiktila"),("pyay","shwedaung"),("mandalay","tada_u")]:
  r=R(*k)
  r["tips"]=[t for t in r.get("tips",[]) if not t.get("text_ja","").startswith(TAG)]

 # 外国人の注意
 tun=S("Facebook投稿（2026-12-28、ハットリくん調べ）","https://www.facebook.com/groups/2060835870803532/permalink/4840545616165863/","2026-12-28")
 mahar=S("Facebook投稿（2026-12-19、ハットリくん調べ）","https://www.facebook.com/groups/1050592116109262/permalink/1917555619412903/","2026-12-19")
 golden=S("Facebook投稿（2026-12-22、ハットリくん調べ、URLなし）",None,"2026-12-22")
 mm=S("MMBusTicket（2026-12-15の便、ハットリくん調べ）","https://www.mmbusticket.com/main/trip/772-3845711-14179-0-1?isForeigner=false&integrity=603CB4FE0EAE509B481AF279D39FAD355B9403E874CBCAE04221E775EE57AAA5","2026-12-15")
 booking=S("ハットリくん調べ（MMBusTicket・Easybook、2026-12-30受け取り、各掲載日は不明）")

 F=[
  ("tun",("yangon","bagan"),"注意：Tun Ayar Expressのバガン→ヤンゴンは外国人は乗れない、という報告があります（2026-12-28、Facebook）。予約サイトで確認してください。",tun),
  ("mahar",("yangon","kalaw"),"注意：Mahar ExpressとHigh Classのヤンゴン→カローは外国人は乗れない、という報告があります（2026-12-19、Facebook）。予約サイトで確認してください。",mahar),
  ("golden",("yangon","magway"),"注意：Golden Mandalay Expressのマグウェ⇄ヤンゴンは外国人は乗れない、という報告があります（2026-12-22、Facebook）。予約サイトで確認してください。",golden),
  ("yoe",None,"注意：Yoe Yoe Layは外国人は乗れない、とMMBusTicketの2026年12月15日の便に表示されていました（ハットリくん調べ）。予約サイトで確認してください。",mm),
 ]
 directed=[]
 for fid,k,text,s in F:
  if k: tip(R(*k),text,s)
  directed.append({"from":k[0] if k else None,"to":k[1] if k else None,"text":text,"source":s})
 # 反対向きだけの表示を補う
 d["direction_cautions"]=[
  {"from":"bagan","to":"yangon","text":F[0][2],"source":tun},
  {"from":"magway","to":"yangon","text":F[2][2],"source":golden},
  {"from":"kalaw","to":"yangon","text":"参考："+F[1][2].replace("注意：",""),"source":mahar},
 ]

 companies=[
  ("Shwe Kyun Thit",r"Shwe Kyun Thit","MMBusTicket"),
  ("GI Express",r"\bGI Express","MMBusTicket"),
  ("Yar Zar Min",r"Yar Zar Min","MMBusTicket"),
  ("Moe Htet Arkar",r"Moe Htet Arkar","MMBusTicket"),
  ("Ayeyarwaddy",r"Ayeyarwaddy|Ayeyarwady Thar","MMBusTicket"),
  ("Shwe Mandalar / Shwe Mandalay",r"Shwe Mandal(?:ar|ay)","MMBusTicket・Easybook"),
  ("High Class",r"High Class","MMBusTicket"),
  ("Taung Paw Thar",r"Taung Paw Thar","MMBusTicket"),
  ("Tun Ayar",r"Tun Ayar","Easybook"),
  ("Khaing Mandalay",r"Khaing Mandalay","Easybook"),
  ("JJ Express",r"JJ Express","Easybook"),
 ]
 for r in d["routes"]:
  blob="\n".join(json.dumps({k:o.get(k) for k in ["title","steps","notes"]},ensure_ascii=False) for o in r["options"])
  found=[]
  for name,pat,site in companies:
   if re.search(pat,blob,re.I):
    label=name
    if name.startswith("Shwe Mandalar"):
     pass
    if name=="Ayeyarwaddy" and not re.search("Ayeyarwaddy",blob,re.I):
     # Ayeyarwady Thar と同一会社かは不明
     continue
    found.append(f"{label}（{site}）")
  if found:
   tip(r,"注意：次の会社には外国人は乗れない便がある、と予約サイトに表示されていました（ハットリくん調べ、2026-12-30受け取り。各便の日付は不明）："+"、".join(found)+"。予約サイトで確認してください。",booking)

 common=d.setdefault("common_problems",[])
 def problem(pid,title,text,s,applies):
  if any(c.get("id")==pid for c in common):
   common[:]=[c for c in common if c.get("id")!=pid]
  c={"id":pid,"title_ja":title,"text_ja":text,"source":copy.deepcopy(s),"checked":C,"applies_to":applies}
  if s.get("date"): c["date"]=s["date"]
  return c
 entries=[
  problem("foreigner_general_F","外国人は乗れない便が多い。予約サイトで確認を",
   "外国人は乗れない便が多い。予約サイトで確認を。MMBusTicketで外国人不可と表示されていた会社：Shwe Kyun Thit、GI Express、Yar Zar Min、Moe Htet Arkar、Ayeyarwaddy、Shwe Mandalar、High Class、Taung Paw Thar、Yoe Yoe Lay。Easybook：Tun Ayar、Shwe Mandalay、Khaing Mandalay、JJ Express。Yoe Yoe Layは2026年12月15日の便。ほかの予約サイトの表示は掲載日不明（ハットリくん調べ、2026-12-30受け取り）。",
   booking,"高速バス"),
 ]
 for fid,k,text,s in F:
  entries.append(problem("foreigner_"+fid+"_F","外国人は乗れないバス："+{"tun":"Tun Ayar Express","mahar":"Mahar Express / High Class","golden":"Golden Mandalay Express","yoe":"Yoe Yoe Lay"}[fid],
    text.replace("注意：",""),s,{"tun":"バガン→ヤンゴン","mahar":"ヤンゴン→カロー","golden":"マグウェ⇄ヤンゴン","yoe":"Yoe Yoe Layのバス"}[fid]))
 common[:]=entries+common

 # 公式ページで確認できた電話番号のみ
 shwe=S("Shwe Mandalar Express 公式ページ", "https://shwemandalarexpress.com/")
 famous=S("Famous Traveller 公式 切符売り場一覧","https://famous-v2.official-crystal.com/page/our_stations")
 SH={
  "hpa_an":("パアン",["09-977181180","09-788877858"]),
  "mawlamyine":("モーラミャイン",["09-792401187","09-8703194","09-31193595"]),
  "mandalay":("マンダレー",["09-2028322","09-91006424"]),
  "monywa":("モンユワ",["071-28227","09-2220069"]),
  "lashio":("ラシオ",["082-26662","09-49222438"]),
 }
 FA={
  "yangon":("ヤンゴン",["09-788006611","09-788006622","09-788006633","09-788006644"]),
  "pyay":("ピィ",["09-788009922"]),
  "mandalay":("マンダレー",["09-788770011","09-788770022","09-788770033","09-788770044","09-788770055"]),
  "monywa":("モンユワ",["09-788008822"]),
  "bagan":("バガン",["09-788997733","09-788997744"]),
  "taunggyi":("タウンジー",["09-788996611","09-788996622"]),
  "pakokku":("パコック",["09-788778822","09-788778833","09-788778844"]),
 }

 def addphones(r,operator,table,s):
  arr=r.setdefault("operator_phones",[])
  for city in [r["from"],r["to"]]:
   if city not in table: continue
   label,nums=table[city]
   for num in nums:
    tel="+95"+num.lstrip("0").replace("-","")
    if any(p.get("operator")==operator and p.get("tel")==tel for p in arr): continue
    arr.append({"operator":operator,"label":label+"の切符売り場","phone":num,"tel":tel,"source":copy.deepcopy(s),"checked":C})

 for r in d["routes"]:
  blob=json.dumps({k:v for k,v in r.items() if k!="operator_phones"} | {"existing_phones":[p for p in r.get("operator_phones",[]) if not p.get("town_gate_only")]},ensure_ascii=False)
  if re.search(r"Shwe Mandal(?:ar|ay)",blob,re.I):
   addphones(r,"Shwe Mandalar Express",SH,shwe)
  if re.search(r"Famous Traveller",blob,re.I):
   addphones(r,"Famous Traveller Express",FA,famous)

 # Famous Travellerの各町の番号を、その町へ向かうヤンゴン発の路線にも載せる。
 # その会社がその路線を運行しているとは書かず、町の切符売り場として表示する。
 for city in FA:
  if city=="yangon": continue
  shown=set()
  for r in d["routes"]:
   for p in r.get("operator_phones") or []:
    if p.get("operator")=="Famous Traveller Express":
     shown.add(p.get("phone"))
  if not set(FA[city][1]).issubset(shown):
   candidates=[r for r in d["routes"] if {r["from"],r["to"]}=={"yangon",city}]
   if not candidates:
    candidates=[r for r in d["routes"] if city in (r["from"],r["to"])]
   if candidates:
    r=candidates[0]
    arr=r.setdefault("operator_phones",[])
    label,nums=FA[city]
    for num in nums:
     tel="+95"+num.lstrip("0").replace("-","")
     arr.append({"operator":"Famous Traveller Express","label":label+"の切符売り場（この路線の運行とは別）","phone":num,"tel":tel,"source":copy.deepcopy(famous),"checked":C,"town_gate_only":True})

 PATH.write_text(json.dumps(d,ensure_ascii=False,indent=1))
 print("round23e applied")

if __name__=="__main__":
 main()
