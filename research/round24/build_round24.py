import json
from pathlib import Path

C="2026-12-30"
TAG="2025年以降の情報が見つからない"

def S(name,url=None,date=None):
 s={"name":name,"url":url,"checked":C}
 if date: s["date"]=date
 return s

# id, ja, my, en, region, lat, lng, coord source, hub, hub query note
towns=[
("thabaung","タバウン","သာပေါင်း","Thabaung","エーヤワディ地域",17.0449935,94.8042624,"OpenStreetMap node 4345474856 place=town 「သာပေါင်းမြို့」","pathein"),
("padaung","パダウン","ပန်းတောင်း","Padaung","バゴー地域",18.7179740,95.1535260,"OpenStreetMap node 4828213195 place=town 「ပန်းတောင်း」","pyay"),
("kawa","カワー","ကဝ","Kawa","バゴー地域",17.0891732,96.4603044,"OpenStreetMap node 1290233958 place=town 「ကဝ」","bago"),
("thanatpin","タナッピン","သနပ်ပင်","Thanatpin","バゴー地域",17.2932802,96.5786126,"OpenStreetMap node 26576179 place=town 「သနပ်ပင်」","bago"),
("htantabin_bago","タンタビン","ထန်းတပင်","Htantabin","バゴー地域",18.8423710,96.4877525,"OpenStreetMap node 4828224409 place=town 「ထန်းတပင်」","taungoo"),
("mottama","モッタマ","မုတ္တမ","Mottama","モン州",16.5255057,97.6084052,"OpenStreetMap node 26576145 place=town 「မုတ္တမ」","mawlamyine"),
("kyaikmaraw","チャイマラウ","ကျိုက်မရော","Kyaikmaraw","モン州",16.3691190,97.7250556,"OpenStreetMap node 5713372050 place=town 「ကျိုက်မရော」","mawlamyine"),
("kyainseikgyi","チャインセイチー","ကြာအင်းဆိပ်ကြီး","Kyainseikgyi","カイン（カレン）州",16.0413857,98.1209715,"OpenStreetMap node 5553376269 place=town 「ကြာအင်းဆိပ်ကြီးမြို့」","hpa_an"),
("hlaingbwe","ラインブエ","လှိုင်းဘွဲ","Hlaingbwe","カイン（カレン）州",17.1262648,97.8145321,"OpenStreetMap node 13455822790 place=city 「လှိုင်းဘွဲမြို့」","hpa_an"),
("hpapun","パプン","ဖာပွန်","Hpapun","カイン（カレン）州",18.0644871,97.4443398,"OpenStreetMap node 13451962206 place=town 「ဖာပွန်မြို့」","hpa_an"),
("tanintharyi_town","タニンダーリ","တနင်္သာရီ","Tanintharyi","タニンダーリ地域",12.0911435,99.0111487,"OpenStreetMap node 3811897987 place=town 「တနင်္သာရီ」","myeik"),
("yebyu","イェービュ","ရေဖြူ","Yebyu","タニンダーリ地域",14.2452257,98.2020030,"OpenStreetMap node 3812842936 place=town 「ရေဖြူမြို့」","dawei"),
("thayetchaung","タエッチャウン","သရက်ချောင်း","Thayetchaung","タニンダーリ地域",13.8678756,98.2636492,"OpenStreetMap node 5057777221 place=town 「သရက်ချောင်း」","dawei"),
("kyunsu","チョンスー","ကျွန်းစု","Kyunsu","タニンダーリ地域",12.4784028,98.4578761,"OpenStreetMap node 7412835658 place=town 「ကျွန်းစု」","myeik"),
("saw","ソー","ဆော","Saw","マグウェ地域",21.1523995,94.1558364,"OpenStreetMap way 293716923 place=town 「ဆော」","magway"),
("myaing","ミャイン","မြိုင်","Myaing","マグウェ地域",21.6125600,94.8543170,"OpenStreetMap node 4818592848 place=town 「မြိုင်」","pakokku"),
("yesagyo","イェサジョー","ရေစကြို","Yesagyo","マグウェ地域",21.6329490,95.2487324,"OpenStreetMap node 653695292 place=town 「ရေစကြို」","pakokku"),
("khin_u","キンウー","ခင်ဦး","Khin-U","ザガイン地域",22.7715830,95.6217428,"OpenStreetMap node 2846578755 place=town 「ခင်ဦး」","shwebo"),
("wetlet","ウェッレ","ဝက်လက်","Wetlet","ザガイン地域",22.3680785,95.7880232,"OpenStreetMap node 2519918714 place=town 「ဝက်လက်」","shwebo"),
("mawlaik","モーライ","မော်လိုက်","Mawlaik","ザガイン地域",23.6333330,94.4166670,"OpenStreetMap node 26576161 place=town 「မော်လိုက်」","monywa"),
("yinmabin","インマビン","ယင်းမာပင်","Yinmabin","ザガイン地域",22.0777890,94.9001390,"OpenStreetMap node 4813718550 place=town 「ယင်းမာပင်」","monywa"),
("banmauk","バンモウ","ဗန်းမောက်","Banmauk","ザガイン地域",24.4006009,95.8550392,"OpenStreetMap node 4358931894 place=town 「ဗန်းမောက်」","katha"),
("thabeikkyin","タベイッキン","သပိတ်ကျဉ်း","Thabeikkyin","マンダレー地域",22.8855623,95.9752991,"OpenStreetMap node 4820694549 place=town 「သပိတ်ကျဉ်း」","mandalay"),
("patheingyi","パテインジー","ပုသိမ်ကြီး","Patheingyi","マンダレー地域",22.0125630,96.1543030,"OpenStreetMap node 4820843880 place=town 「ပုသိမ်ကြီး」","mandalay"),
("ngazun","ガズン","ငါန်းဇွန်","Ngazun","マンダレー地域",21.8981030,95.6877173,"OpenStreetMap node 4331161314 place=town 「ငါန်းဇွန်」","mandalay"),
("mong_nai","モンナイ","မိုးနဲ","Mong Nai","シャン州",20.5095040,97.8727339,"OpenStreetMap node 4165365833 place=town 「မိုးနဲ」","taunggyi"),
("langkho","ランコー","လင်းခေး","Langkho","シャン州",20.3438933,98.0057791,"OpenStreetMap node 3822714168 place=city 「လင်းခေး」","taunggyi"),
("laihka","ライカ","လဲချား","Laihka","シャン州",21.2712786,97.6680857,"OpenStreetMap node 3808540559 place=city 「လဲချား」","taunggyi"),
("hsihseng","シーセン","ဆီဆိုင်","Hsihseng","シャン州",20.1606430,97.2528180,"OpenStreetMap node 4798636763 place=city 「ဆီဆိုင်」","taunggyi"),
("kyethi","チェーティー","ကျေးသီး","Kyethi","シャン州",21.9286912,97.8205980,"OpenStreetMap node 3822714181 place=town 「ကျေးသီး」","loilem"),
]

places=[]
for pid,ja,my,en,region,lat,lng,src,hub in towns:
 places.append({"id":pid,"ja":ja,"my":my,"en":en,"kind":"town","region":region,"aliases":[en,ja],"lat":lat,"lng":lng,"coord_source":src,"coord_checked":C,"flag":"new"})

base=json.loads(Path("/workspace/myanmar-route/data/routes.json").read_text())
ja={p["id"]:p["ja"] for p in base["places"]}
for p in places: ja[p["id"]]=p["ja"]

mm=Path("/workspace/myanmar-route-research24/sources/mmbus")

def mm_kind(hub, dest_names):
 for name in dest_names:
  fn=(hub+"_"+name).replace("/","_").replace(" ","_").replace("(","").replace(")","")+".html"
  # hub ids differ from query names
  pass
 return None

# Map town to mmbus file prefixes we queried
queries={
"thabaung":[("Pathein","Thabaung"),("Yangon","Thabaung")],
"padaung":[("Pyay","Padaung"),("Yangon","Padaung")],
"kawa":[("Bago","Kawa"),("Yangon","Kawa")],
"thanatpin":[("Bago","Thanatpin"),("Yangon","Thanatpin")],
"htantabin_bago":[("Taungoo","Zigon(Htantabin)"),("Yangon","Zigon(Htantabin)")],
"mottama":[("Mawlamyine","Moke Ta Ma"),("Yangon","Moke Ta Ma")],
"kyaikmaraw":[("Mawlamyine","Kyaikmaraw"),("Yangon","Kyaikmaraw")],
"kyainseikgyi":[("Hpa-An","Kyainseikgyi"),("Mawlamyine","Kyainseikgyi"),("Yangon","Kyainseikgyi")],
"hlaingbwe":[("Hpa-An","Hlaingbwe"),("Yangon","Hlaingbwe")],
"hpapun":[("Hpa-An","Hpapun"),("Yangon","Hpapun")],
"tanintharyi_town":[("Myeik","Tanintharyi"),("Dawei","Tanintharyi"),("Yangon","Tanintharyi")],
"yebyu":[("Dawei","Yebyu"),("Yangon","Yebyu")],
"thayetchaung":[("Dawei","Thayetchaung"),("Yangon","Thayetchaung")],
"kyunsu":[("Myeik","Kyunsu"),("Yangon","Kyunsu")],
"saw":[("Magway","Saw"),("Yangon","Saw")],
"myaing":[("Pakokku","Myaing"),("Yangon","Myaing")],
"yesagyo":[("Pakokku","Yesagyo"),("Yangon","Yesagyo")],
"khin_u":[("Shwebo","Khin-U"),("Mandalay","Khin-U"),("Yangon","Khin-U")],
"wetlet":[("Shwebo","Wetlet"),("Mandalay","Wetlet")],
"mawlaik":[("Monywa","Mawlaik"),("Yangon","Mawlaik")],
"yinmabin":[("Monywa","Yin Mar Bin"),("Mandalay","Yin Mar Bin"),("Yangon","Yin Mar Bin")],
"banmauk":[("Katha","Banmauk"),("Mandalay","Banmauk"),("Yangon","Banmauk")],
"thabeikkyin":[("Mandalay","Thabeikkyin"),("Yangon","Thabeikkyin")],
"patheingyi":[("Mandalay","Patheingyi"),("Yangon","Patheingyi")],
"ngazun":[("Mandalay","Ngazun"),("Mandalay","Nganzun"),("Yangon","Ngazun")],
"mong_nai":[("Taunggyi","Mong Nai"),("Yangon","Mong Nai")],
"langkho":[("Taunggyi","Langkho"),("Yangon","Langkho")],
"laihka":[("Taunggyi","Laihka"),("Yangon","Laihka")],
"hsihseng":[("Taunggyi","Hsihseng"),("Yangon","Hsihseng")],
"kyethi":[("Taunggyi","Kyethi"),("Loilem","Kyethi"),("Yangon","Kyethi")],
}

def file_kind(src,dst):
 fn=(src+"_"+dst).replace("/","_").replace(" ","_").replace("(","").replace(")","")+".html"
 p=mm/fn
 if not p.exists(): return "missing"
 t=p.read_text(errors="ignore")
 if "No trip is available" in t: return "none"
 if "BAD_REQUEST" in t: return "bad"
 if p.stat().st_size>1500 and "429" not in t[:20]: return "trips"
 return "other"

summary={}
for pid,qs in queries.items():
 summary[pid]=[(a,b,file_kind(a,b)) for a,b in qs]
Path("/workspace/myanmar-route-research24/mmbus_summary.json").write_text(json.dumps(summary,ensure_ascii=False,indent=1))

danger={
"hpapun":("危険：2026年9月9日の報道では、カママウン〜パプン道路の一部は再開しましたが、パロンジー〜パプンの区間はまだ再開作業中とされています。行く前に現地で確認してください。",
  S("Myanmar International TV「Parts of Kamamaung–Hpapun Route Reopened」（2026年9月9日）","https://www.myanmaritv.com/news/parts-kamamaung%E2%80%93hpapun-route-reopened-tatmadaw-columns-continuing-efforts-reopen-remaining","2026-09-09")),
"wetlet":("危険：2026年12月の報道では、ウェッレ周辺で戦闘があり、シュエボ〜モンユワ道路の一部などが一時封鎖されたとされています。行く前に現地で確認してください。",
  S("BNI「Heavy fighting in Sagaing Region displaces thousands, forces road closures」（2026年12月18日）","https://www.bnionline.net/en/news/heavy-fighting-sagaing-region-displaces-thousands-forces-road-closures","2026-12-18")),
"kyainseikgyi":("危険：2026年12月22日の報道では、チャインセイチー方面を含むカイン州とモン州の境で、軍の攻勢と空爆が続いていたとされています。行く前に現地で確認してください。",
  S("BNI「Junta launches offensive and steps up airstrikes along Karen–Mon State border」（2026年12月22日）","https://www.bnionline.net/en/news/junta-launches-offensive-and-steps-airstrikes-along-karen-mon-state-border","2026-12-22")),
}
caution={
"banmauk":("注意：2026年1月22日の報道では、バンモウの町の一部をめぐる戦闘が続いていたとされています。その後の状況は今回確認できていません。行く前に現地で確認してください。",
  S("BNI「Half of Banmauk Town falls back into junta and SNA control」（2026年1月22日）","https://www.bnionline.net/en/news/half-banmauk-town-falls-back-junta-and-sna-control","2026-01-22")),
"kyaikmaraw":("注意：2026年12月22日の報道では、チャイマラウ方面を含むカイン州とモン州の境で戦闘と空爆があったとされています。行く前に現地で確認してください。",
  S("BNI「Junta launches offensive and steps up airstrikes along Karen–Mon State border」（2026年12月22日）","https://www.bnionline.net/en/news/junta-launches-offensive-and-steps-airstrikes-along-karen-mon-state-border","2026-12-22")),
}

routes=[]
for pid,ja_name,my,en,region,lat,lng,src,hub in towns:
 hub_ja=ja[hub]
 town_ja=ja[pid]
 checks=summary[pid]
 bits=[]
 for a,b,k in checks:
  label={"none":"便なし","bad":"地名を認識せず","trips":"便あり","missing":"未取得","other":"確認できず"}[k]
  bits.append(f"{a}→{b}は{label}")
 mmnote="MMBusTicket（2026年12月31日発）の検索："+"、".join(bits)+"。予約サイトに便がないことは、地元のバスがないという意味ではありません。"
 notes=[
  f"{hub_ja}から{town_ja}への行き方は、2025年以降の日付がある運行情報を今回は確認できていません。",
  mmnote,
  "料金・時間は不明です。行く前に現地で確認してください。確認日：2026-12-30。"
 ]
 status="不明"
 reasons=None
 caut=None
 tips=[{"text_ja":TAG,"checked":C}]
 if pid in danger:
  text,source=danger[pid]
  status="運休/危険"
  reasons=[text]
  caut=text
  tips.append({"text_ja":text,"source":source,"checked":C,"date":source.get("date")})
 if pid in caution:
  text,source=caution[pid]
  tips.append({"text_ja":text,"source":source,"checked":C,"date":source.get("date")})
 if pid=="kyunsu":
  notes.insert(1,"GNLM（2025年7月29日）は、天候で止まっていたチョンスー〜ミェイクのフェリーが再開したと報じています。")
  notes.insert(2,"Eleven Media（2026年6月13日）は、ミェイクとチョンスーを結ぶミンタン〜マウンラウ橋が6月12日に開通したと報じています。定期バスの時刻と料金は確認できていません。")
 sources=[]
 if pid=="kyunsu":
  sources=[
   S("GNLM「Kyunsu, Myeik ferries back in service after weather halt」（2025年7月29日）","https://www.gnlm.com.mm/kyunsu-myeik-ferries-back-in-service-after-weather-halt/","2025-07-29"),
   S("Eleven Media「Min Than–Maung Hlaw Bridge connecting Myeik and Kyunsu officially opened」（2026年6月13日）","https://elevenmyanmar.com/news/2100-foot-min-than-maung-hlaw-bridge-connecting-myeik-and-kyunsu-officially-opened?language=en","2026-06-13"),
  ]
 op={"title":"行き方（情報未確認）","steps":[{"from":hub_ja,"to":town_ja,"mode":"交通手段は未確認","fare":None,"time":None,"depart":hub_ja}],
     "fare":None,"time":None,"departure":hub_ja,"notes":notes,"caution":caut,
     "sources":sources,"verification_evidence":sources,
     "status":"目安","checked":C,"verification_status":status,"flag":"new",
     "ticket":{"where_to_buy":None,"how":None,"advance_needed":None,"notes":[],"source":[]},
     "stops":[],"boarding_stops":[]}
 if reasons: op["warning_reasons"]=reasons
 routes.append({"from":hub,"to":pid,"both":True,"flag":"new","tips":tips,"options":[op]})

data={"meta":{"title":"ミャンマー路線 第24弾 主な町30","checked":C,"note":"候補30町を追加。行き方は確認できた範囲だけ。","preserve_direction":True},
 "places":places,"stops":[],"routes":routes,"corrections_to_existing":[],"verification_log":[],"common_problems":[],
 "option_updates":[],"route_phone_updates":[]}
out=Path("/workspace/myanmar-route/data/research/round24")
out.mkdir(parents=True,exist_ok=True)
s=json.dumps(data,ensure_ascii=False,indent=1)
(out/"routes_new.json").write_text(s)
Path("/workspace/myanmar-route-research24/routes_new.json").write_text(s)
print("places",len(places),"routes",len(routes))
for pid,rows in summary.items():
 print(pid, rows)
