"""ハットリくん調査Eの追加出典（2026-12-30）。運行状態は変えない。"""
import copy, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PATH = HERE.parents[1] / "routes.json"
CHECKED = "2026-12-30"
TAG = "2025年以降の情報が見つからない"
SOFT = "2025年以降の情報が見つからない（ただし、ハットリくんのFacebook調査の報告はあります。未確認です）"

def src(name, url=None, date=None):
    s = {"name": name, "url": url, "checked": CHECKED}
    if date:
        s["date"] = date
    return s

HATTORI = src("ハットリくん調べ（Facebook投稿、2026-12-30受け取り、URLなし・未確認）")
FB_PATHEIN = src("Facebook投稿（投稿日2026-11-06、ハットリくん調べ・未確認）", "https://www.facebook.com/groups/506450303195868/permalink/2567196937121184/", "2026-11-06")
FB_BAGAN = src("Facebook Bagan Reviews（投稿日2026-09-09、ハットリくん調べ・未確認）", "https://www.facebook.com/groups/2460927883993092/permalink/28315597174766142/", "2026-09-09")
GNLM = src("GNLM（2025-11-01）", "https://www.gnlm.com.mm/taunggyi-pawmu-taunggyi-sightseeing-train-trip-to-operate-from-1-nov/", "2025-11-01")
BNI = src("BNI（Than Lwin Times、2026-04-07）", "https://www.bnionline.net/en/news/junta-imposes-exorbitant-tolls-following-reopening-myawaddy-kawkareik-highway", "2026-04-07")
DVB = src("DVB（2026-04-02）", "https://english.dvb.no/myawaddy-kawkareik-portion-of-asia-highway-reopened-in-karen-state/", "2026-04-02")
FB_K = src("Facebook投稿（Yoe Yoe Lay、投稿日2026-11-30、ハットリくん調べ・未確認）", "https://www.facebook.com/groups/23923530727232511/permalink/29882280458024145/", "2026-11-30")
YE = src("BNI（Independent Mon News Agency、2025-08-26）", "https://www.bnionline.net/en/news/fighting-blocks-ye-dawei-highway-hundreds-vehicles-stranded", "2025-08-26")
DW = src("Dawei Watch（2025-12-27）", "https://www.daweiwatch.com/27/12/2025/123766/", "2025-12-27")

RUNNING = [
 (("hpa_an","kyaiktiyo"),""),(("thaton","hpa_an"),""),
 (("kyaiktiyo","mawlamyine"),"Yoe Yoe Lay"),(("ye","mawlamyine"),""),
 (("thanlyin","kyauktan"),"YBS"),(("mandalay","tamu"),""),
 (("yangon","myaungmya"),""),(("mandalay","mount_popa"),""),
 (("katha","bhamo"),"直通バス"),(("yangon","nyaungdon"),""),
 (("taungoo","meiktila"),""),(("yangon","mawlamyinegyun"),""),
 (("thanlyin","thongwa"),""),(("yangon","kayan"),"YBS 34番"),
 (("pyay","shwedaung"),""),
]
CAUTIONS = [
 (("ngathaingchaung","thandwe"),"注意：ガティンジャン→タンドウェは道が寸断されている、という報告があります（不明・未確認）。行く前に現地で確認してください。",HATTORI),
 (("ye","dawei"),"注意：イェー→ダウェイは道路封鎖が繰り返されている、という報告があります（ハットリくん調べ・未確認）。2025年8月26日のBNIは、戦闘のため前日にイェー〜ダウェイの道路が一時封鎖され、数百台の車が動けなくなったと報じています。行く前に現地で確認してください。",YE),
 (("dawei","kawthaung"),"注意：ダウェイ→コータウンは、船が動いている一方で道路封鎖もある、という報告があります（ハットリくん調べ・未確認、船の料金と時刻は不明）。2025年12月27日のDawei Watchは、ミェイク〜コータウンなど南部の道路の封鎖を報じています。行く前に現地で確認してください。",DW),
 (("myeik","bokpyin"),"注意：ミェイク→ボピィンは船が動いている、という報告があります（不明・未確認）。状況が変わることがあるため、料金と時刻を含め、行く前に現地で確認してください。",HATTORI),
 (("naba","katha"),"注意：ナバ→カタは交通が不安定だ、という報告があります（不明・未確認）。行く前に現地で確認してください。",HATTORI),
 (("mandalay","madaya"),"注意：マンダレー→マダヤの鉄道は運休している、という報告があります（不明・未確認）。行く前に現地で確認してください。",HATTORI),
]
REMOVE = [("pathein","ngwe_saung"),("bagan","kalaw"),("thazi","shwenyaung"),("mawlamyine","myawaddy"),("kyaiktiyo","mawlamyine"),("ye","dawei"),("dawei","kawthaung")]

def main():
 d = json.loads(PATH.read_text())
 places = {p["id"]: p["ja"] for p in d["places"]}

 def route(k):
  hits=[r for r in d["routes"] if (r["from"],r["to"])==tuple(k)]
  if len(hits)!=1: raise SystemExit("路線の特定に失敗: "+str(k))
  return hits[0]

 previous=json.loads((HERE.parent/"round23b"/"routes_new.json").read_text())
 oldtitles={(r["from"],r["to"]):r["options"][0]["title"] for r in previous["routes"]}
 newtitles={
  ("thazi","shwenyaung"):"列車（2025年11月の報道・未確認）",
  ("mawlamyine","myawaddy"):"2026年4月にミヤワディ〜コカレイッ道路が再開（報道）",
 }
 def option(k):
  titles=[oldtitles[k]]+([newtitles[k]] if k in newtitles else [])
  hits=[o for o in route(k)["options"] if o.get("title") in titles]
  if len(hits)!=1: raise SystemExit("行き方の特定に失敗: "+str(k))
  return hits[0]

 def set_sources(o, sources):
  o["sources"]=copy.deepcopy(sources)
  keep=[e for e in o.get("verification_evidence",[]) if isinstance(e,dict) and e.get("url") and not e["name"].startswith("ハットリくん調べ") and e.get("url") not in [s["url"] for s in sources]]
  o["verification_evidence"]=copy.deepcopy(sources)+keep

 def addnote(o,text):
  if text not in o.setdefault("notes",[]): o["notes"].append(text)

 def tip(k,text,s):
  t={"text_ja":text,"source":copy.deepcopy(s),"checked":CHECKED}
  if s.get("date"): t["date"]=s["date"]
  tips=route(k).setdefault("tips",[])
  if not any(x.get("text_ja")==text for x in tips): tips.append(t)

 oldnote="ハットリくんが2026-12-30に知らせたFacebook投稿の情報です。元の投稿のアドレスと投稿日は未確認なので、不明です。"
 for k,s in [(("pathein","ngwe_saung"),FB_PATHEIN),(("bagan","kalaw"),FB_BAGAN)]:
  o=option(k)
  set_sources(o,[s])
  n=f"Facebook投稿（投稿日{s['date']}、ハットリくん調べ）1件の情報です。公開ページでは投稿の一部しか見られず、料金と時刻の詳細は裏付けが取れていないため、不明です。"
  o["notes"]=[n if x==oldnote else x for x in o["notes"]]

 k=("thazi","shwenyaung")
 o=option(k)
 o["title"]=newtitles[k]
 set_sources(o,[GNLM])
 n="GNLMの2025年11月1日の記事は、主にタウンジー〜パウムーの観光列車についてです。同じ記事に、タジー〜シュエニャウンの旅客列車（141列車）がタジーを5時に出て、タウンジーまで延長すると書かれています。2025年11月1〜4日の祭り期間の記事で、今の運行は不明です。"
 o["notes"]=[n if x==oldnote else x for x in o["notes"]]

 k=("mandalay","tada_u")
 o=option(k)
 dep="マンダレー（夕方の列車は要確認）"
 o["departure"]=dep
 o["steps"][0]["depart"]=dep
 addnote(o,"夕方の列車の出発時刻は要確認です。Facebookの投稿で、17:30発とするものと17:15とするものがあります（17:30発とする投稿をハットリくんが報告。URLなし）。行く前に現地で確認してください。")
 assert o["verification_status"]=="不明"

 k=("mawlamyine","myawaddy")
 o=option(k)
 o["title"]=newtitles[k]
 o["fare"]=None
 o["steps"][0]["fare"]=None
 set_sources(o,[DVB,BNI])
 o["notes"]=[x for x in o["notes"] if "100,000" not in x and x!=oldnote]
 reopen="2026年4月2日に、ミヤワディ〜コカレイッの道路が再開したとDVBとBNIが報じています。現在モーラミャインからミヤワディへ通れるかは不明です。料金と交通機関の種類は不明です。"
 if reopen not in o["notes"]: o["notes"].insert(0,reopen)
 addnote(o,"BNI（2026年4月7日）によると、再開後の検問で、バスの乗客1人ごとに10,000チャットを要求されたという報告があります（目安）。")

 for k,detail in RUNNING:
  r=route(k)
  label=places[k[0]]+"→"+places[k[1]]
  way=("は"+detail+"で") if detail else "は"
  text=f"{label}{way}運行している、というFacebook投稿の報告があります（ハットリくん調べ・不明・未確認）。料金と時刻は不明です。行く前に現地で確認してください。"
  s=FB_K if k==("kyaiktiyo","mawlamyine") else HATTORI
  tip(k,text,s)

 for k,text,s in CAUTIONS:
  tip(k,text,s)

 tip(("hpa_an","dawei"),"Facebookでも2025年以降の投稿なし（ハットリくん調べ・2026-12-30）。行く前に現地で確認を",src("ハットリくん調べ（Facebook検索、2026-12-30受け取り）"))

 reported=[k for k,_ in RUNNING]+[k for k,_,_ in CAUTIONS]
 for k in reported:
  if k in REMOVE: continue
  for t in route(k).get("tips",[]):
   if t.get("text_ja")==TAG:
    t["text_ja"]=SOFT
    t["checked"]=CHECKED

 for k in REMOVE:
  r=route(k)
  r["tips"]=[t for t in r.get("tips",[]) if not t.get("text_ja","").startswith(TAG)]

 PATH.write_text(json.dumps(d,ensure_ascii=False,indent=1))
 print("round23d applied; removed tags",len(REMOVE))

if __name__=="__main__":
 main()
