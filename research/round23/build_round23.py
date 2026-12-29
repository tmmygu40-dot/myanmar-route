#!/usr/bin/env python3
import json
from pathlib import Path

CHECKED="2026-12-29"
DVB={
 "name":"DVB「ရွှေဘို-မန္တလေး ကားလမ်းပိုင်း စစ်ရေးအခြေအနေကြောင့် ယာဉ်စီးခနှင့် ကုန်တင်ခ မြင့်တက်」（2026年12月17日）",
 "url":"https://burmese.dvb.no/post/927172",
 "checked":CHECKED,
 "date":"2026-12-17",
}
MOE={
 "name":"Moe Maka「December 29, 2026 (m.CDM Domestic News)」",
 "url":"https://moemaka.net/eng/2026/12/december-29-2026-m-cdm-domestic-news/",
 "checked":CHECKED,
 "date":"2026-12-29",
}
IR={
 "name":"The Irrawaddy「Thousands Flee as Myanmar Regime Burns Villages in Push for Key Sagaing Road」（2026年12月16日）",
 "url":"https://www.irrawaddy.com/news/burma/thousands-flee-as-myanmar-regime-burns-villages-in-push-for-key-sagaing-road.html",
 "checked":CHECKED,
 "date":"2026-12-16",
}
opt={
 "title":"回り道（2026年12月の報道）",
 "steps":[{
  "from":"マンダレー",
  "to":"シュエボ",
  "mode":"回り道",
  "fare":"迂回の運賃は65,000、90,000、100,000チャット程度（目安）。以前は35,000〜50,000チャット",
  "time":"丸一日、または1泊2日（目安）",
  "depart":"マンダレー",
 }],
 "fare":"迂回の運賃は65,000、90,000、100,000チャット程度（目安）。以前は35,000〜50,000チャット",
 "time":"丸一日、または1泊2日（目安）",
 "departure":"マンダレー",
 "notes":[
  "DVB（2026年12月17日）：マンダレー〜シュエボは、以前は3〜4時間でしたが、戦闘のため直行できず、ザガイン〜アウトウ分岐〜モンユワ〜ミンムー〜ティーサウン、またはアラドー〜ナウンジーアイン〜デパイェイン〜ムーカンジー〜セイッククン方面の回り道になり、丸一日、または1泊2日かかると報じられました。",
  "Moe Maka（2026年12月29日）は、シュエボ〜マンダレー道路が2026年12月10日から一時閉鎖され、12月28日にも再開していないと伝えています。",
  "イラワジ（2026年12月16日）は、迂回路も封鎖されたと報じています。回り道が今も通れるかは、出発前に現地で確認してください。",
  "直行できるという確認ではありません。運休・危険の表示は変えていません。",
  "料金・時間は目安です。確認日：2026-12-29。",
  "この行き方はマンダレー出発の報道です。反対向きは現地で確認してください。"
 ],
 "caution":"2026年12月、シュエボ方面の道路封鎖と迂回路の封鎖が報じられています。出発前に道路の状況を確認してください。",
 "sources":[DVB,MOE,IR],
 "status":"目安",
 "checked":CHECKED,
 "verification_status":"不明",
 "flag":"new",
}
data={
 "meta":{
  "title":"ミャンマー路線 追加調査データ 第23弾（残り56本）",
  "checked":CHECKED,
  "note":"2026年の報道がある路線に回り道の行き方を足す。古い行き方は残す。運休・危険は触らない。",
  "preserve_direction":True,
 },
 "places":[],"stops":[],
 "routes":[{"from":"mandalay","to":"shwebo","both":True,"flag":"new","options":[opt]}],
 "corrections_to_existing":[],"verification_log":[],"common_problems":[],"option_updates":[],"route_phone_updates":[],
}
out=Path("/workspace/myanmar-route/data/research/round23")
out.mkdir(parents=True,exist_ok=True)
s=json.dumps(data,ensure_ascii=False,indent=1)
(out/"routes_new.json").write_text(s)
Path("/workspace/myanmar-route-research23/routes_new.json").write_text(s)
print("wrote")
