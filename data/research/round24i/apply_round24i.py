"""ハットリくん調査H（2026-12-30）。既存の運休・危険は解除しない。"""
import copy,json
from pathlib import Path
PATH=Path(__file__).resolve().parents[2]/"routes.json"
C="2026-12-30"
TAG="2025年以降の情報が見つからない"

def S(name,url=None,date=None):
 s={"name":name,"url":url,"checked":C}
 if date:s["date"]=date
 return s
def FB(date,url):
 return S(f"Facebook投稿（{date}、ハットリくん調べ）",url,date)

U=json.loads(Path(__file__).with_name("sources_h.json").read_text())

def main():
 d=json.loads(PATH.read_text())
 places={p["id"]:p["ja"] for p in d["places"]}
 def R(a,b):
  hits=[r for r in d["routes"] if r["from"]==a and r["to"]==b]
  if len(hits)!=1:raise SystemExit(f"路線の特定に失敗 {a} {b}")
  return hits[0]
 hubs={r["to"]:r["from"] for r in json.loads((PATH.parent/"research/round24/routes_new.json").read_text())["routes"]}
 def T(t):return R(hubs[t],t)
 def add_sources(o,ss):
  for field in ("sources","verification_evidence"):
   arr=o.setdefault(field,[])
   # 調査結果だけの初期出典は、実際の出典に置き換える
   arr[:]=[x for x in arr if x.get("name")!="MMBusTicketの検索結果と、2025年以降の運行情報の確認（2026-12-30）"]
   for s in ss:
    if not any(x.get("url")==s.get("url") and x.get("name")==s.get("name") for x in arr):
     arr.append(copy.deepcopy(s))
 def tip(r,text,s=None,top=False):
  arr=r.setdefault("tips",[])
  if any(x.get("text_ja")==text for x in arr):return
  t={"text_ja":text,"checked":C}
  if s:
   t["source"]=copy.deepcopy(s)
   if s.get("date"):t["date"]=s["date"]
  if top:arr.insert(0,t)
  else:arr.append(t)
 def warn(town,text,ss,new=True):
  r=T(town)
  tip(r,text,ss[0],top=True)
  o=r["options"][0]
  if new:
   o["verification_status"]="運休/危険"
  elif o.get("verification_status")!="運休/危険":
   raise SystemExit("既存の警告がありません "+town)
  reasons=o.setdefault("warning_reasons",[])
  if text not in reasons:reasons.append(text)
  if new:o["caution"]=text
  add_sources(o,ss)
 def note(town,text,s):
  r=T(town)
  tip(r,text,s)
  add_sources(r["options"][-1], [s])

 def src(k,name,date):return S(f"{name}（{date}）",U[k],date)
 dmg=src("thabaung_dmg","Development Media Group","2025-12-06")
 dvb=src("thabaung_dvb","DVB ビルマ語","2026-11-09")
 pad=src("padaung","The Irrawaddy","2025-12-25")
 kb=src("kyain_bni","BNI ビルマ語","2026-08-25")
 km=src("kyain_mei","Myanmar Economic Insights","2026-12-09")
 hp=src("hpapun","The Irrawaddy","2026-02-18")
 mpa=src("magway_mpa","Myanmar Pressphoto Agency","2026-05-18")
 cg=src("saw_cg","Chinland Guardian","2026-10-17")
 ns=src("khinu_nss","News Services Station","2026-12-14")
 kf=FB("2026-10-08",U["khinu_fb"])
 ym=src("yinmabin","The Irrawaddy","2026-06-26")
 bm=src("banmauk","The Irrawaddy","2025-09-22")
 ng=src("ngazun","Moe Maka","2026-12-29")
 ys=FB("2026-08-17",U["yesagyo"])
 wf=FB("2026-12-27",U["wetlet_fb"])
 wm=src("wetlet_mei","Myanmar Economic Insights","2026-12-17")

 warn("thabaung","危険：2025年12月6日の報道では、タバウン郡のタバウンレー村で軍とアラカン軍側の戦闘が続き、空爆も行われていました。町の中心部での戦闘とは書かれていません。現在の状態は現地で確認してください。出典日：2025-12-06。",[dmg])
 note("thabaung","注意：2026年11月9日のDVBは、11月7日にタバウン〜パテイン道路の検問所付近で、軍と警察がトラック1台と3人を拘束したと報じています。この記事には、道路の閉鎖や戦闘の記述はありません。出典日：2026-11-09。",dvb)
 add_sources(T("thabaung")["options"][0],[dvb])
 warn("padaung","危険：2025年12月25日の報道では、パダウン郡の軍需工場近くの丘と、パダウン〜タウンゴックの山岳道路の村々で戦闘がありました。現在の状態は現地で確認してください。出典日：2025-12-25。",[pad])

 note("kyainseikgyi","注意：2026年8月25日のBNIは、ザミ川の洪水により、チャインセイチーを通ってパヤトンスーへ向かう車が一時停止したと報じています。出典日：2026-08-25。",kb)
 note("kyainseikgyi","注意：2026年12月9日の記事は、チャインセイチー郡ダノンの橋で、11月25日から乗用車1台あたり最大15,000チャット（目安）の通行料がかかると報じています。この記事だけでは危険の根拠になりません。危険地域の表示は、以前からある2026年12月22日の戦闘の報道によるものです。出典日：2026-12-09。",km)
 for s in (kb,km):add_sources(T("kyainseikgyi")["options"][0],[s])
 T("kyainseikgyi")["options"][0] # existing danger retained
 warn("hpapun","危険：2026年2月18日の報道では、パプンの町とその周辺で戦闘と包囲が続き、パプン〜カママウン道路では前年10月に軍の増援が繰り返し襲撃されました。出典日：2026-02-18。",[hp],new=False)

 warn("saw","危険：2026年10月17日、ソー郡のポケパカイン〜レットピュー〜ワックー道路で、四輪車の一時的な通行禁止が発表されました。バイクは対象外でした。2026年5月18日の報道でも、ソーでは治安上の理由で商人が仕入れを止めていました。出典日：2026-10-17、2026-05-18。",[cg,mpa],)
 warn("myaing","危険：2026年5月18日の報道では、ミャインを含むマグウェ地域などで5月13日から厳しい移動・物資の制限が始まり、ミャイン郡で空爆が行われていました。出典日：2026-05-18。",[mpa])
 warn("khin_u","危険：2026年12月14日の報道では、カンバル〜シュエボ間の4本の道のうち3本が閉鎖され、その3本はキンウー方面につながっています。西側の1本だけが開いており、その道でも誘拐や金銭の要求があると報じられています。出典日：2026-12-14。",[ns])
 note("khin_u","ハットリくんは、販売所Man Thuの2026年10月8日のFacebook投稿も挙げていますが、公開部分から本文を確認できませんでした。出典日：2026-10-08。",kf)
 warn("yinmabin","危険：2026年6月26日の報道では、インマビン郡を通るカレワ〜モンユワ道路沿いで軍の攻勢があり、インマビン郡などで村の焼き払いがあったと報じられています。出典日：2026-06-26。",[ym])
 note("banmauk","未確認の注意：ハットリくんはバンモウを危険と報告しています。挙げられた記事（2025年9月22日）は、抵抗勢力が5日間の攻勢でバンモウを制圧したという古い報道です。2026年1月には町の一部が再び軍側に戻りました。その後の現在の状態は確認できていません。出典日：2025-09-22。行く前に現地で確認してください。",bm)
 warn("ngazun","危険：2026年12月29日の報道では、ガズンの町から出た軍側の部隊が、ガズン〜ミョータ道路の抵抗勢力の検問所をドローンで攻撃しました。ガズン郡の村々での焼き払いなども報じられています。出典日：2026-12-29。",[ng])

 warn("yesagyo","イェサジョー〜パコック道路では、検問所での過大な金銭要求などにより、路線バス・車が一時的に運休していました（2026年8月17日）。今も運休しているかは現地で確認してください。出典日：2026-08-17。",[ys])
 yes=T("yesagyo")["options"][0]
 # この路線は運休の情報のみ。危険の語を含めない。
 warn("wetlet","危険：2026年12月17日の記事では、12月9日からのウェッレでの軍事行動により、ザガイン〜ウェッレ〜シュエボの直接の道路が通れず、バスやトラックは遠回りしています。Facebookの警告投稿も、12月10日からウェッレ郡のシュエボ〜マンダレー道路について知らせています。出典日：2026-12-17、2026-12-27。",[wm,wf],new=False)
 for o in T("wetlet")["options"]:
  o["warning_reasons"]=[x.replace("facebookの","Facebookの") for x in o.get("warning_reasons",[])]
 for t in T("wetlet")["tips"]:
  t["text_ja"]=t["text_ja"].replace("facebookの","Facebookの")

 def option(a,b,title,mode,source,fare=None,time=None,dep=None,notes=(),caution=None,unknown_origin=False,create=False):
  hits=[r for r in d["routes"] if r["from"]==a and r["to"]==b]
  if not hits:
   if not create:raise SystemExit(f"路線なし {a} {b}")
   r={"from":a,"to":b,"both":False,"flag":"new","tips":[],"options":[]}
   d["routes"].append(r)
  else:r=hits[0]
  for o in r["options"]:
   if o["title"]==title:return o
  if r["options"] and all(o.get("verification_status")=="運休/危険" for o in r["options"]):
   raise SystemExit("運休・危険の路線には追加しません")
  fr="出発地は不明" if unknown_origin else places[a]
  nn=list(notes)+["料金・時間は目安です。行く前に現地で確認してください。確認日：2026-12-30。"]
  if r.get("both") and not unknown_origin:
   nn.append(f"{fr}→{places[b]}についての情報です。反対向きの時刻や料金は現地で確認してください。")
  o={"title":title,"steps":[{"from":fr,"to":places[b],"mode":mode,"fare":fare,"time":time,"depart":dep}],
     "fare":fare,"time":time,"departure":dep,"notes":nn,"caution":caution,
     "sources":[copy.deepcopy(source)],"verification_evidence":[copy.deepcopy(source)],
     "status":"目安","checked":C,"verification_status":"不明","flag":"new",
     "ticket":{"where_to_buy":None,"how":None,"advance_needed":None,"notes":[],"source":[]},
     "stops":[],"boarding_stops":[]}
  r["options"].append(o)
  return o

 def replace_placeholder(town):
  r=T(town)
  if len(r["options"])>1:
   r["options"]=[o for o in r["options"] if not (o["title"]=="行き方（情報未確認）" and o["verification_status"]=="不明")]

 th=FB("2025-07-24",U["thanatpin"])
 option("yangon","thanatpin","乗り合い車（Pegu Hinsa・ヤンゴン発）","乗り合い車",th,
   fare="30,000チャット（ハットリくん調べ・目安）",dep="ヤンゴン（自宅まで迎え）",
   notes=["ハットリくん調べ（Facebook、2025-07-24）：Pegu Hinsaの乗り合い車がヤンゴンからタナッピンへ。料金30,000チャット、自宅まで迎えに来ます。",
          "こちらの公開ページでは本文を確認できませんでした。1年以上前の情報で、出典は1つです。電話番号はありません。"],create=True)

 angel=S("Findglocal ANGEL Expressの投稿（2026-12-26）",U["angel"],"2026-12-26")
 eleven=src("eleven","Eleven Media","2026-02-27")
 for town in ("yebyu","thayetchaung"):
  option("yangon",town,"長距離バス（ANGEL Express・ヤンゴン発、途中停車）","長距離バス",angel,
    dep="ヤンゴン 13:00（目安）",
    notes=["ANGEL Expressの2026年12月26日の投稿では、ヤンゴンからダウェイ・ミェイクへ走るバスが出る案内があります。",
           "同じページの経路案内は、ヤンゴン→カラインアウン→イェービュ→ダウェイ→タエッチャウン→パロックなど→ミェイクです。ヤンゴン発13:00（目安）。出発時刻は変わることがあります。",
           f"ハットリくんは、このバスは夜間に走らないと報告しています。{places[town]}で降車できるか、その区間だけの料金がいくらかは、バス会社に確認してください。",
           "出典は1つのため、不明です。"],create=True)
  o=next(o for o in R("yangon",town)["options"] if o["title"].startswith("長距離バス（ANGEL"))
  add_sources(o,[eleven])
  hist="過去の閉鎖：2026年2月のEleven Mediaは、2月8日からダウェイ〜ミェイク間の道路が戦闘で閉鎖されたと報じています。パロック〜タエッチャウン付近も含まれ、ダウェイ〜ヤンゴン道路も閉鎖されました。後の2026年11月にはダウェイ〜ミェイク道路が再開した報道があります。出典日：2026-02-27。"
  tip(R("yangon",town),hist,eleven)
  # 既存のダウェイ発の路線にも案内を残すが、ダウェイからの乗車は断定しない
  tip(T(town),f"ヤンゴン発のANGEL Expressが{places[town]}を通る、という情報があります（2026-12-26）。ダウェイから乗れるかは確認できていません。",angel)
  add_sources(T(town)["options"][0],[angel])

 gn=src("kyunsu","Global New Light of Myanmar","2025-07-29")
 option("myeik","kyunsu","フェリー（チョンスー〜ミェイク）","フェリー",gn,
   notes=["GNLM（2025-07-29）は、天候で止まっていたチョンスー〜ミェイクのフェリーが再開したと報じています。記事ではフェリーは通常1日2往復です。",
          "1年以上前の情報のため、今の運行は不明です。天候で止まることがあります。",
          "2026年6月12日には、ミェイク郡とチョンスー郡を結ぶミンタン〜マウンラウ橋も開通しました。"])
 br=[s for o in T("kyunsu")["options"] for s in o.get("sources",[]) if "elevenmyanmar.com" in (s.get("url") or "")]
 if br:add_sources(T("kyunsu")["options"][-1],br[:1])
 replace_placeholder("kyunsu")

 shan=[
 ("mong_nai","2025-12-22","mongnai","公開ページでは本文を確認できませんでした。1年以上前の情報です。","目安"),
 ("langkho","2026-09-15","langkho","公開部分に見えたのは、タウンジーからヤンゴン、マンダレーなどへ向かう車の一覧です。ランコーについての部分は確認できませんでした。",""),
 ("kyethi","2026-12-01","kyethi","公開部分に見えたのは車の出発案内の一部です。チェーティー行きかどうか、出発地は確認できませんでした。公開部分には2/12/26という日付表示もあります（ハットリくんの記録は2026-12-01）。","")]
 for town,date,k,extra,_ in shan:
  s=FB(date,U[k])
  o=option(hubs[town],town,f"車（{places[town]}方面・Facebook投稿）","車",s,
    notes=[f"ハットリくん調べ（Facebook、{date}）：{places[town]}への車の便があります。出発地、料金、時刻はハッとりくんの記録には書かれていないため不明です。".replace("ハッとり","ハットリ"),
           extra,"出典は1つのため、不明です。"],unknown_origin=True)
  if town=="langkho":
   ps=S("ランコーの車と同じ販売者の投稿（2026-12-16、ハットリくん調べ。2026-09-15の投稿の公開部分にも同じ番号）",U["langkho"],"2026-12-16")
   o.setdefault("agent_phones",[])
   for ph in ("09897795913","09680129389"):
    if not any(x.get("phone")==ph for x in o["agent_phones"]):
     o["agent_phones"].append({"operator":"ランコー方面の車の販売所","type":"agent","label":"切符販売所","phone":ph,
       "tel":"+95"+ph[1:],"source":copy.deepcopy(ps),"post_date":"2026-12-16","checked":C,
       "note":"Facebook投稿の販売所の番号です。公式ページで確認した番号ではありません。2026年12月16日の情報はハットリくんによるものです。"})
  replace_placeholder(town)

 tip(T("thanatpin"),"ヤンゴンからタナッピンへ向かう乗り合い車（Pegu Hinsa）の情報があります（2025-07-24、ハットリくん調べ）。バゴーから乗れるかは確認できていません。",th)
 add_sources(T("thanatpin")["options"][0],[th])

 for town in ("kawa","mottama"):
  tip(T(town),"ハットリくん調べ（2026-12-30）でも、この町の行き方の情報は見つかりませんでした。")

 # 2025〜2026年の日付つき出典がある町から印を外す
 dated=["thabaung","padaung","kyainseikgyi","hpapun","saw","myaing","khin_u","yinmabin","banmauk","ngazun","yesagyo","wetlet","thanatpin","yebyu","thayetchaung","kyunsu","mong_nai","langkho","kyethi"]
 for town in dated:
  r=T(town)
  r["tips"]=[t for t in r.get("tips",[]) if t.get("text_ja")!=TAG]
  for o in r["options"]:
   newnotes=[]
   for n in o.get("notes",[]):
    if "2025年以降の日付がある運行情報を今回は確認できていません。" in n:
     n=f"{places[r['from']]}から{places[town]}への、現在の交通手段・料金・時刻は確認できていません。"
    newnotes.append(n)
   o["notes"]=newnotes

 PATH.write_text(json.dumps(d,ensure_ascii=False,indent=1))

if __name__=="__main__":
 main()
