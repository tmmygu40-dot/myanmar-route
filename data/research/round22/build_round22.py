#!/usr/bin/env python3
import json, subprocess
from pathlib import Path

CHECKED = "2026-12-29"
base = json.loads(subprocess.check_output(["git","-C","/workspace/myanmar-route","show","6222e17:data/routes.json"]))
existing = {(r["from"],r["to"]):r for r in base["routes"]}

def src(name,url,date):
    return {"name":name,"url":url,"checked":CHECKED,"date":date}

def dojo(slug,name,date="2026-10-31"):
    y,m,d=date.split("-")
    return src(f"TravelDojo「{name} Travel Guide 2026」（{y}年{int(m)}月{int(d)}日更新）",f"https://www.traveldojo.com/{slug}/",date)

routes=[]
def add(a,b,title,frm,to,mode,fare,time,depart,notes,sources):
    o={
      "title":title,
      "steps":[{"from":frm,"to":to,"mode":mode,"fare":fare,"time":time,"depart":depart}],
      "fare":fare,"time":time,"departure":depart,
      "notes":notes+["出典は1つ（時刻表と運賃表が同じ発行元の場合も含む）のため、不明です。","料金・時間は目安です。確認日：2026-12-29。"],
      "sources":sources,"status":"目安","checked":CHECKED,"verification_status":"不明","flag":"new"
    }
    if existing[(a,b)].get("both"):
        o["notes"].append(f"この行き方の時刻・料金は主に{frm}出発の情報です。反対向きは現地で確認してください。")
    routes.append({"from":a,"to":b,"both":bool(existing[(a,b)].get("both")),"flag":"new","options":[o]})
    return o

MM=src("MMBusTicket「Taunggyi - Bagan/Nyaung-U」（2026年12月30日発の掲載）","https://www.mmbusticket.com/main/tripResultsFragment?sourceId=Taunggyi&destId=Bagan%2FNyaung-U&date=2026-12-30&numSeats=1&isForeigner=false&vehicleType=express","2026-12-29")
EL=src("Eleven Media「ပုသိမ်-ဟင်္သာတ-ကြံခင်း အစုန်/အဆန် ရထားခရီးစဉ်များ ပြန်လည်ပြေးဆွဲ」（2026年10月17日）","https://news-eleven.com/article/316122","2026-10-17")
TR=src("Trip.com「Thazi to Kalaw by Train」（2026年11月9日）","https://pk.trip.com/moments/detail/thazi-1911225-156797006?locale=en-PK","2026-11-09")
IN=src("Indochina Tour「How to get from Bagan to Inle Lake」（2026年7月3日更新）","https://www.indochinatour.com/myanmar-guide/how-to-get-from-bagan-to-inle-lake.html","2026-07-03")
RT=src("Myanma Railways ヤンゴン〜マンダレー時刻表（2026年12月29日更新）","https://www.railways.gov.mm/train-schedule?section=ygn-mdy&view=grid&lang=en","2026-12-29")
RF=src("Myanma Railways 旅客運賃表","https://www.railways.gov.mm/fares?lang=en","2026-12-29")

o=add("taunggyi","bagan","小型車（予約サイト、2026年12月30日）","タウンジー","バガン（ニャウンウー）","小型車",
 "35,000〜60,000チャット（目安）","約8〜10時間（目安）","タウンジー",
 ["2026年12月30日発：08:00発 Seinnansoe（Sein Nan Soe）、カロー・タジー・メイッティーラ・チャッパダウン経由、16:00着予定、8時間、60,000チャット（目安）。",
  "2026年12月30日発：14:30発 Bagan Inn Thar、カロー・メイッティーラ・チャッパダウン経由、翌日00:30着予定、10時間、35,000チャット（目安）。",
  "予約サイトには、どちらの便も外国人は乗れないと表示されています（国民登録証が必要な現地人向け）。",
  "08:00発の便は、出発予定の約1時間前に迎えに来ると表示されています。"],[MM])
o["notes"][0]=o["notes"][0].replace("Seinnansoe（Sein Nan Soe）","Sein Nan Soe")
o["foreigner_note"]={"text":"予約サイトには、この2便はどちらも外国人は乗れないと表示されています。","sources":[MM],"verification_status":"不明","checked":CHECKED}

add("hinthada","pathein","列車181・182（2026年10月に再開）","ヒンタダ","パテイン","列車","この記事には料金なし","この記事には所要時間なし","ヒンタダ",
 ["Eleven Media（2026年10月17日）：パテイン〜ヒンタダ〜チャンインの旅客急行列車は、洪水のため2026年8月4日から一時運休し、10月15日から181列車・182列車の両方向が再開した、と報じています。",
  "この記事は再開の報道です。出発時刻・料金は書かれていません。"],[EL])

o=add("thazi","kalaw","列車（2026年11月の旅行記）","タジー","カロー","列車","アッパー 8,000チャット（目安）","約7時間（目安）","タジー 05:00発",
 ["Trip.comの旅行記（2026年11月9日）：タジーを5時に出るタウンジー方面の普通列車に乗り、昼ごろカローに到着。約7時間でした。",
  "この旅行では、切符は朝4時から駅で販売され、現金のみ。事前購入やオンライン予約はできませんでした。祭りの時期で満員でした。",
  "TravelDojoのカロー案内（2026年10月31日更新）は、カローに入る旅客列車は少ないと書いています。旅行記のほうが新しく、実際にカローまで乗った記録です。"],[TR])
o["ticket"]={"where_to_buy":"タジー駅","how":"当日の朝4時から駅で現金で購入（旅行記の時点）","advance_needed":None,
 "notes":["2026年11月の旅行記では、事前購入やオンライン予約はできませんでした。"],"source":[TR]}

add("bagan","nyaung_shwe","バス（2026年7月の案内）","バガン","ニャウンシュエ（インレー湖）","バス","この案内にはチャットの料金なし","約8〜12時間（目安）","バガン",
 ["Indochina Tour（2026年7月3日更新）：バガンからインレー湖へ毎日十数本のバスがあり、最も早い便は7時、最も遅い便は20時。朝早くと夕方の便が多いです。昼食休憩を含め8〜12時間。",
  "2026年7月の案内で、確認日から90日より前の情報です。運賃の具体的な金額は書かれていません。"],[IN])

add("mawlamyine","dawei","長距離バス（2026年10月の案内）","モーラミャイン","ダウェイ","バス","この案内にはダウェイ向けの料金なし","この案内にはダウェイ向けの所要時間なし","モーラミャイン",
 ["TravelDojo（2026年10月31日更新）：モーラミャインとダウェイなどは、定期の高速バスや民間の長距離バスで結ばれています。",
  "同じ案内にある料金と時間はヤンゴン行きのものなので、ダウェイ行きには使っていません。モーラミャインからダウェイ方面へ出る乗り場は、下の注意も確認してください。"],[dojo("mawlamyine","Mawlamyine")])

KY=dojo("kyaikkhami","Kyaikkhami","2026-11-06")
o=add("yangon","kyaikkami","バス（モーラミャイン乗り継ぎ、2026年11月）","ヤンゴン","チャイカミ","バス・乗り合いミニバス",
 "通過料金の記載なし／モーラミャイン〜チャイカミは数千チャット程度（目安）","丸1日を見込む（目安）","ヤンゴン",
 ["TravelDojo（2026年11月6日）：ヤンゴンから長距離バスでモーラミャインへ行き、そこからチャイカミへ乗り継ぎます。夜行バスも多いと書かれています。夕方以降に到着する場合に備え、宿泊や乗り継ぎを事前に確認してください。",
  "モーラミャイン〜チャイカミは定期バスと乗り合いミニバスで約45〜75分、料金は通常数千チャット（目安）。"],[KY])
o["notes"][0]="TravelDojo（2026年11月6日）：ヤンゴンから長距離バスでモーラミャインへ行き、そこからチャイカミへ乗り継ぎます。夜行バスも多いと書かれています。バスで行く場合は丸1日を見込むよう案内されています。"
o["fare"]="この案内には合計の料金なし／モーラミャイン〜チャイカミは数千チャット程度（目安）"
o["steps"]=[
 {"from":"ヤンゴン","to":"モーラミャイン","mode":"バス","fare":"この案内には料金なし","time":"数時間（具体的な時間の記載なし）","depart":"ヤンゴン"},
 {"from":"モーラミャイン","to":"チャイカミ","mode":"バス・乗り合いミニバス","fare":"数千チャット程度（目安）","time":"約45〜75分（目安）","depart":"モーラミャイン"}]

add("taungoo","mandalay","列車（公式時刻表、2026年12月）","タウンングー駅","マンダレー","列車",
 "11列車：オーディナリー 9,000／アッパー 16,000／エアコン付きアッパー 26,000チャット。3・5・9列車：ファースト 21,000／アッパー 29,000チャット（目安）",
 "時刻表から計算すると約6時間34分〜8時間38分（目安）","タウンングー駅",
 ["公式時刻表（2026年12月29日更新）：3列車 タウンングー09:24 → マンダレー16:00。",
  "5列車 タウンングー10:24 → マンダレー17:00。",
  "9列車 タウンングー11:56 → マンダレー18:30。",
  "11列車 タウンングー11:22 → マンダレー20:00。",
  "時刻表と運賃表はどちらも国鉄が出しているため、独立した2つの出典とは数えていません。"],[RT,RF])

add("mandalay","monywa","バス（2026年10月の案内）","マンダレー","モンユワ","バス","3,000〜10,000チャット（目安）","約3〜4時間（目安）","マンダレー",
 ["TravelDojo（2026年10月31日更新）：マンダレーとモンユワの間に、路線バスと高速バスが頻繁に走っています。時間は道路状況により変わります。",
  "ザガイン地方では2026年12月に道路封鎖の報道があります。この案内は10月のものなので、出発前に道路の状況を確認してください。"],[dojo("monywa","Monywa")])

PA=dojo("pakokku","Pakokku")
add("mandalay","pakokku","高速バス・乗り合い車（2026年10月の案内）","マンダレー","パコック","高速バス・乗り合い車",
 "5,000〜12,000チャット（目安）","約3〜4時間（目安）","マンダレー",
 ["TravelDojo（2026年10月31日更新）：マンダレーからパコックへ高速バスと乗り合い車があります。3〜4時間、5,000〜12,000チャット（目安）。"],[PA])

add("bagan","pakokku","バス・乗り合いミニバス（2026年10月の案内）","バガン（ニャウンウー）","パコック","バス・乗り合いミニバス",
 "パコックへの近隣都市間バス全般で3,000〜12,000チャット（目安）","約1〜1時間30分（目安）","バガン（ニャウンウー）",
 ["TravelDojo（2026年10月31日更新）：パコックとバガン（ニャウンウー）の間に定期バスと乗り合いミニバスがあり、約1〜1時間30分です。",
  "3,000〜12,000チャットは、バガンとマンダレーなどパコック方面の都市間バス全体について書かれた料金で、この区間だけの料金ではありません。ニャウンウー空港からパコックへは2,000〜6,000チャット（目安）と別に書かれています。"],[PA])

add("mandalay","kalay","長距離バス（2026年10月の案内）","マンダレー","カレー","長距離バス","8,000〜20,000チャット（目安）","約8〜10時間（目安）","マンダレー",
 ["TravelDojo（2026年10月31日更新）：マンダレーからカレーへ定期の高速バスがあり、約8〜10時間、片道8,000〜20,000チャット（目安）。同じ案内の別の箇所では、カレー行きのバス全般を8,000〜25,000チャットとしています。",
  "カレーまで直通する旅客列車はない、とも書かれています。"],[dojo("kalaymyo","Kalay")])

add("mandalay","amarapura","タクシー・乗り合いミニバス（2026年10月の案内）","マンダレー","アマラプラ","タクシー・乗り合いミニバス",
 "マンダレー駅からタクシー・バイクタクシー 約2,000〜6,000チャット／バスターミナルから乗り合い等 数百〜数千チャット（目安）",
 "約20〜30分（目安）","マンダレー駅・マンダレーのバスターミナル",
 ["TravelDojo（2026年10月31日更新）：マンダレー駅からアマラプラへはタクシーかバイクタクシーで約20〜30分。マンダレーのバスターミナルからはローカルのミニバス、乗り合いタクシー、トゥクトゥクが頻繁にあり、約20〜30分です。"],[dojo("amarapura","Amarapura")])

data={"meta":{"title":"ミャンマー路線 追加調査データ 第22弾（残り68本）","checked":CHECKED,
 "note":"2025〜2026年の情報が見つかった路線に新しい行き方を足す。古い行き方は残す。運休・危険は触らない。","preserve_direction":True},
 "places":[],"stops":[],"routes":routes,"corrections_to_existing":[],"verification_log":[],"common_problems":[],"option_updates":[],"route_phone_updates":[]}
assert len(routes)==len({(r["from"],r["to"]) for r in routes})==12
out=Path("/workspace/myanmar-route/data/research/round22")
out.mkdir(parents=True,exist_ok=True)
s=json.dumps(data,ensure_ascii=False,indent=1)
(out/"routes_new.json").write_text(s)
Path("/workspace/myanmar-route-research22/routes_new.json").write_text(s)
print("routes",len(routes))
