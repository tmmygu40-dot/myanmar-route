#!/usr/bin/env python3
import json, shutil
from pathlib import Path

CHECKED="2026-12-30"
SRC={"name":"ハットリくん調べ（Facebook投稿、2026-12-30受け取り、URL未確認）","url":None,"checked":CHECKED}
base=json.loads(Path("/tmp/routes-before-E.json").read_text()) if Path("/tmp/routes-before-E.json").exists() else None
MYA="ミヤワディ〜パアンで、軍の検問が貨物を押収し、路線が4〜5か月止まっている、という証言があります（2026年12月25日、元はDVB）。2026年4月に再開したというFB投稿の報告とは別に、この注意も確認してください。"

def make(a,b,both,title,frm,to,mode,fare,dep,extra,caution=None):
    notes=list(extra)+[
      "ハットリくんが2026-12-30に知らせたFacebook投稿の情報です。元の投稿のアドレスと投稿日は未確認なので、不明です。",
      "料金・時間は目安です。確認日：2026-12-30。"
    ]
    if both:
        notes.append(frm+"出発の情報です。反対向きの時刻や料金は現地で確認してください。")
    o={"title":title,"steps":[{"from":frm,"to":to,"mode":mode,"fare":fare,"time":"記載なし","depart":(frm+" "+dep+"発") if dep else frm}],
       "fare":fare,"time":"記載なし","departure":(frm+" "+dep+"発") if dep else frm,
       "notes":notes,"caution":caution,"sources":[dict(SRC)],"verification_evidence":[dict(SRC)],
       "status":"目安","checked":CHECKED,"verification_status":"不明","flag":"new"}
    return {"from":a,"to":b,"both":both,"flag":"new","options":[o]}

routes=[
 make("pathein","ngwe_saung",True,"ハイエース（FB投稿・未確認）","パテイン","グエサウンビーチ","ハイエース","35,000チャット（目安）","10:05",
      ["ハイエース、10:05発、35,000チャット（目安）。1人分か車1台分かは報告に書かれていません。"]),
 make("bagan","kalaw",False,"Bagan Thar（FB投稿・未確認）","バガン","カロー","Bagan Thar","40,000〜45,000チャット（目安）","7:30 / 11:00",
      ["Bagan Thar、7:30発と11:00発、40,000〜45,000チャット（目安）。"]),
 make("thazi","shwenyaung",True,"列車（FB投稿・未確認）","タジー","シュエニャウン","列車","この報告には料金なし","05:00",
      ["列車、05:00発。料金と所要時間の報告はありません。"]),
 make("mandalay","tada_u",True,"列車（FB投稿・未確認）","マンダレー","タダウー","列車","1,500チャット（目安）",None,
      ["列車、1,500チャット（目安）。2026年7月に運行が始まったという報告です。"]),
 make("mawlamyine","myawaddy",True,"2026年4月に再開（FB投稿・未確認）","モーラミャイン","ミヤワディ","交通機関の記載なし","約100,000チャット（目安）",None,
      ["2026年4月に再開し、約100,000チャット（目安）という報告です。交通機関の種類は書かれていません。",MYA],
      "ミヤワディ地区は外務省レベル3（渡航中止勧告）。"+MYA),
]

cautions=[
 ("pathein","thandwe","パテイン→タンドウェは道が寸断されている、という報告があります。"),
 ("shwebo","kanbalu","シュエボ→カンバルの道は封鎖中、という報告があります。"),
 ("hopin","indawgyi","ホーピン→インドージーは再び閉鎖された、という報告があります。"),
 ("chauk","salay","チャウッ→サレーは直行便がない、という報告があります。"),
]
updates=[]
for a,b,text in cautions:
 updates.append({"type":"tip","from":a,"to":b,"tip":{"text_ja":"注意："+text+"（Facebook投稿、未確認）出発前に現地で確認してください。","source":dict(SRC),"checked":CHECKED}})

data={"meta":{"title":"ミャンマー路線 追加調査データ 第23弾追記（ハットリくん調査E）","checked":CHECKED,
 "note":"Facebook投稿の報告。すべて不明・目安。運休・危険は触らない。","preserve_direction":True},
 "places":[],"stops":[],"routes":routes,"corrections_to_existing":[],"verification_log":[],"common_problems":[],
 "option_updates":updates,"route_phone_updates":[]}
out=Path("/workspace/myanmar-route/data/research/round23b")
out.mkdir(parents=True,exist_ok=True)
s=json.dumps(data,ensure_ascii=False,indent=1)
(out/"routes_new.json").write_text(s)
Path(__file__).with_name("routes_new.json").write_text(s)
print("routes",len(routes),"cautions",len(updates))
