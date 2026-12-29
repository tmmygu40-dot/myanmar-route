# 次回ここから再開（2026-12-29 日本時間）

第8弾（中部の町）まで完了。この作業で一度停止。
現在、場所140か所・路線204本・行き方277件・乗り場36か所。
ホームページ（GitHub Pages、ストアではありません）：https://tmmygu40-dot.github.io/myanmar-route/
料金・時刻・電話番号はすべて目安。確認日は2026-12-29（日本時間）。

## 第8弾で済んだこと
- 新しい場所：タゼー、サリン。
- 新しい行き方：ヤンゴン→マグウェ、マンダレー→マグウェ、ヤンゴン→ミンブ（MMBusTicket）、マンダレー→ミンブ、ヤンゴン→イェナンジャウン（Lin Htet Kyal、運行確認）、マンダレー→イェナンジャウン、ヤンゴン→ザガイン、ヤンゴン→タゼー、ヤンゴン→サリン、マンダレー→サリン、ヤンゴン→チャウッ、ヤンゴン→タウンドウィンジー、ヤンゴン→アウンラン、ヤンゴン→ミャインジャン、マンダレー→モゴック（2件）、マンダレー→アマラプラ（古い情報）。
- 運行確認にしたのは、ヤンゴン→イェナンジャウンの Lin Htet Kyal 18:00だけ。FacebookとMMBusTicketの2出典。料金は50,000と45,000で違う。
- ミンブはMMBusTicketの会社が Golden Mandalay で、Facebookの Shwe Mandalay とは名前が違うため不明のまま。
- ガンゴーは2つ目の便が見つからず不明。High Class Express公式の電話を追加。Facebookの販売所番号とは分けたまま。
- シュエボ：DVB 2026年12月17日の回り道と料金上昇を追記。道路閉鎖の注意は維持。
- カレーワ：2026年7月の道路再開をヒントに追加。急行船の運休は維持。
- 不具合報告ボタンは残っている。

## 残っている調査（次はこの順で）
1. ガンゴーの2つ目の便情報。
2. ミンブの Facebook「Shwe Mandalay」と同じ会社かどうか。
3. マンダレーからの近距離：マダヤ、チャウッセー、ザガイン、ピンウールィン、ミャインジャン、アマラプラの新しい料金。
4. シュエボのヤンゴン直行の別出典。道路が再開したか。
5. モンユワ→カレーワのバス時刻・料金。
6. タジー（Thazi）からの接続。
7. ワケーマ・ラプッタ・マウビンの詳しい行き方。
8. Shwe Mandalar の小さい町までの料金。
9. 座標のない乗り場5か所。
10. チン州とカヤー州。危険表示は解除しない。
11. モン州・カイン州、バゴー地域、シャン州南部（docs/bob-discussion/towns_to_add.md）。

## 再開するときの作業
- 第8弾の元データ：data/research/round8/、作業フォルダー /workspace/myanmar-route-research8/。
- 新しい調査は data/research/round9/ に置き、python3 build_data.py && python3 enrich_data.py で統合する。

---

## 以前の記録

## 第7弾で済んだこと
- 公式・報道で確認：ヤンゴン→タウンジー（Shwe Mandalar 19:00、70,000〜75,000チャット）、ヤンゴン→カロー、ヤンゴン→パアン（Shwe Mandalar 09:00、17,000〜20,000チャット、外国人不可・NRC必要）、ヤンゴン→ピンダヤ（Elite Express 17:30、70,000チャット）、ヤンゴン〜ピィ鉄道、マンダレー→チャウッセーの列車（2025年の古い情報）。
- シュエボ〜マンダレー道路：2026年12月10日から一時閉鎖、12月28日も再開していないとの警告。注意書きを追加。ヤンゴン→シュエボのFacebook情報も追加。
- ミンブ・イェナンジャウン・ガンゴー：Facebookの情報で初めて行き方を追加（すべて不明）。
- ロイコー・ミャウンミャ：Facebookの情報を追加。ロイコーの追加便は「運休/危険」。チン州の既存の危険表示も維持。
- 公式の電話番号：Shwe Mandalar、Mandalar Minn、JJ Express、Famous Traveller、Myat Mandalar Tun、Elite Express。6社・28路線。押すと電話をかけられる。
- Shwe Mandalar の番号は本体ドメイン shwemandalarexpress.com.mm に載っている2番号だけを採用。別ドメイン shwemandalar.official-crystal.com は公式か確定できないため、そのページだけにある番号（092228735）は載せていない。
- Facebook投稿の切符販売所番号は「販売所の番号（FB投稿・目安）」として公式番号と分けて表示。ミャウンミャにはFacebook由来の電話番号を付けていない。
- 不具合報告：各行き先の上と下に「この路線の間違いを報告」。路線名が入った info@nekopoke.jp 宛てのメールを作れる。既存の不具合報告ボタンも維持。

## 確認中のままのもの（次の出典が必要）
- パアン「1日7便・20,000〜40,000チャット」、マハール（Mahar Express）のカロー便。
- メイッティーラのTikTok料金表、モンユワ・マグウェのEasybook料金（開けなかった、または本文を取得できなかった）。
- ピンダヤ便が2026年8月に始まったという情報、ヤンゴンの乗り場。
- ワケーマ最終13時頃、Aung Chan Thar。マダヤ行き列車1,000チャット。モゴックの料金。
- Facebook投稿の日付は、ハットリくんからの報告による。公開プレビューで読めなかった時刻・料金は確認中として表示。
- Ayeyarwady Thar、Golden Mandalay の公式電話番号は未確認。

## 残っている調査（次はこの順で）
1. 【一部完了】ミンブ・イェナンジャウン・ガンゴー：Facebook 1件ずつのため、別の出典で再確認する。
2. マグウェ・シュエボ・ザガイン・カレーワ：最近の運行情報を探す。シュエボ〜マンダレー道路が再開したかも確認する。
3. マンダレーからの近距離バス：乗り場、運行会社、料金、時刻。
4. タジー（Thazi）からの接続、およびタゼー（Taze）周辺。
5. ワケーマ・ラプッタ・マウビンの詳しい行き方。
6. Shwe Mandalar の小さい町までの料金：途中の町で降りる場合の正確な料金・乗車時刻。
7. 座標のない乗り場：現在5か所。
   - ヤンゴン鉄道 事前予約窓口（ボージョーアウンサン通り、サクラタワー向かい）
   - ヤンゴン ソーボーヂーゴン・バスステーション（空港近く）
   - カロー 中央バス乗り場
   - ニャウンウー ローカルバス乗り場（メインロード沿い）
   - タウンングー バス会社の切符売り場（町の東側に点在）
8. チン州とカヤー州の町。危険表示は自動で解除しない。
9. モン州・カイン州、バゴー地域、シャン州南部の町（docs/bob-discussion/towns_to_add.md を参照）。
10. 【確認作業は実施済み】ハットリくんの大きい一覧：確認中のものを再確認する。

## 再開するときの作業
- 第7弾の元データ：data/research/round7/、作業フォルダー /workspace/myanmar-route-research7/。
- 新しい調査は data/research/round8/ に置き、python3 build_data.py && python3 enrich_data.py で統合する。
- 料金・時刻は目安とし、出典と確認日を付ける。90日以内の独立した出典が2件あれば運行確認。

---

## ハットリくん追加のFacebook情報（2026-12-29確認・アプリ取り込み済み）
すべて目安。ハットリくん確認・FB投稿。ロイコー以外は「不明」。ロイコーは「運休/危険」。
- ヤンゴン→ミンブ：Shwe Mandalay Express（投稿の名前のまま。Shwe Mandalarとはまとめていない）。07:35 VIP 70,000チャット／18:30 普通65,000チャット。投稿2026-12-28。公開プレビューで確認。
  https://facebook.com/groups/829391174360310/permalink/2180091299290284/
  販売所の番号（FB投稿・目安）：09-666625788 ／ 09-666625688（イェナンジャウンと同じ販売所）
- ヤンゴン→イェナンジャウン：Lin Htet Kyal Express。18:00、50,000チャット。投稿によって少し違う。投稿日不明。公開プレビューで確認。
  https://facebook.com/groups/829391174360310/permalink/2179048579394556/
  販売所の番号（FB投稿・目安）：09-666625788 ／ 09-666625688
- ヤンゴン（アウンミンガラー）→ガンゴー：High Class Express。15:00、180,000チャット。投稿2026-12-27。こちらで読めたのはプレビューの一部のみ。
  https://facebook.com/groups/829391174360310/permalink/2179175869381827/
  販売所の番号（FB投稿・目安）：09 796832545 ／ 09 979355600 ／ 09 788574074
- ヤンゴン（乗り場の記載なし）→ロイコー：Shwe Kinnari。カロー・ピンローン経由。16:00、65,000チャット。投稿2026-12-29。カヤー州の危険表示を維持。
  https://facebook.com/groups/829391174360310/permalink/2181405929158821/
  販売所の番号（FB投稿・目安）：09 421 744 523
- マンダレー→ミャウンミャ：Myat Mandalar Tun。17:30、60,000チャット。投稿2026-12-29。Facebookの電話番号なし。
  https://facebook.com/groups/1694186790735573/permalink/3794879983999566/
- 情報が見つからなかった町：ワケーマ、サリン、シングー、カンバル、イェーウー、カレーワ、マダヤ。
- 画像だけの広告で読めなかった町：ラプッタ、モゴック、ミャインジャン。

---

## 以前の記録：第6弾とハットリくんからの受領内容
以下は受け取り時点の記録です。「未確認」「未取り込み」などは当時の状態を表します。現在の結果は上の「第7弾で済んだこと」を見てください。

## 第6弾 調査の進み具合（coverage）
2026-12-29（日本時間）。状態: done=路線と出典あり / partial=場所だけ、または弱い出典だけ / none=出典なし


### マンダレー地域
| 町 | 状態 | メモ |
|---|---|---|
| ミャインジャン Myingyan | partial | 場所を追加。ヤンゴンからの路線は Mandalar Minn の一覧のみ。タジー方面の鉄道は古い記載。 |
| チャウッセー Kyaukse | done | ヤンゴン〜チャウッセーの高速バス（2社、2026-12-30発）。鉄道は古い情報。 |
| メイクテーラ Meiktila links | done | ヤンゴン〜メイクテーラを2社の予約サイトで補足。 |
| モゴック Mogok | partial | 2025年11月のバス料金報道。古い情報。 |
| シングー Singu | partial | 道路の古い記載と2026年1月の再開報道。 |
| マダヤ Madaya | partial | 鉄道・道路の古い記載のみ。 |
| ウンドウィン Wundwin | done | ヤンゴン〜ウンドウィンの高速バス（2社）。 |
| ヤメティン Yamethin | partial | ヤンゴンからのバスは1社のみ。鉄道は古い情報。 |
| ピョーベ Pyawbwe | partial | ヤンゴンからのバスは1社のみで不明。 |
| タジー Thazi links | none | 今回は新しい接続を追加していない。 |
| タダウー Tada-U | partial | 空港の古い記載のみ。 |

### マグウェ地域
| 町 | 状態 | メモ |
|---|---|---|
| マグウェ Magway | partial | Mandalar Minn の路線一覧にヤンゴン〜マグウェ、マンダレー〜マグウェ。予約サイトでは2026-12-30発の便は表示なし。 |
| ミンブ Minbu | none | 場所のみ。 |
| サレー Salay | partial | チャウッとの道路の古い記載。 |
| チャウッ Chauk | partial | 道路の古い記載のみ。 |
| イェナンジャウン Yenangyaung | none | 場所のみ。 |
| タウンドウィンジー Taungdwingyi | partial | 道路・鉄道の古い記載のみ。 |
| ガンゴー Gangaw | none | 場所のみ。パコックとの便は未確認。 |
| パコック Pakokku links | partial | ヤンゴン〜パコックは Shwe Mandalar 1社。 |
| アウンラン Aunglan | partial | 鉄道の古い記載のみ。 |
| タヤ Thayet | partial | 船の古い記載のみ。 |

### ザガイン地域
| 町 | 状態 | メモ |
|---|---|---|
| モンユワ Monywa links | partial | ヤンゴン〜モンユワは Shwe Mandalar 1社。 |
| シュエボ Shwebo links | partial | イェーウー〜シュエボの古い記載のみ。 |
| カンバル Kanbalu | partial | 鉄道駅の古い記載のみ。 |
| イェーウー Ye-U | partial | バス協会の古い記載のみ。 |
| ザガイン Sagaing | partial | 2025年4月、地震でザガイン橋が壊れ、無料の渡し船が出たという報道。今の状況は未確認。 |
| カレーワ Kalewa | partial | モンユワ〜カレーワ道路の戦闘報道（2026年6月）。新しい便情報なし。 |
| ミンギン Mingin | partial | 道路の古い記載と戦闘報道。 |

## ハットリくん40町の答え：出どころ回答（2026-12-29 19:47受領・未取り込み）
次のGOで各リンクを開いて確認してから取り込む。裏が取れないものは「確認中」扱い。
1. タウンジー：Shwe Mandalar公式 ヤンゴン19:00発・75,000チャット https://shwemandalarexpress.com.mm/bus/route-details/247/6370/Yangon/Taunggyi?departureDate=2026-04-24&passenger=local&seat=1&tabKey=sector_ypO3OKWn0zrw
2. パアン：「1日7便・20,000〜40,000」は元投稿不明。HS Express 30,000（FB 2026-12-06） https://www.facebook.com/groups/243659690352713/permalink/2003168331068498/
3. メイッティーラ：Mandalar Min 42,000/35,000（TikTok料金表 2026-03-14改定） https://www.tiktok.com/@.express46/photo/7619537825645645077
   モンユワ：Easybook 55,000〜59,000 https://www.easybook.com/en-mm/bus/booking/yangon-to-monywa
   マグウェ：Easybook 40,000〜60,000（URL未提示）／パコック：Easybook＋Shwe Mandalar公式／カロー：Shwe Mandalar・Famous Traveller確認、Mahar Express不明
4. ピイ鉄道：GNLM 2026-07-25 73Up 05:30発→11:30着、1等15,000/上等20,000 https://www.gnlm.com.mm/yangon-pyay-demu-train-service-to-kick-off-on-31-july/
5. シュエボー封鎖：Irrawaddy 2026-12-16 https://www.irrawaddy.com/news/burma/thousands-flee-as-myanmar-regime-burns-villages-in-push-for-key-sagaing-road.html
6. 外国人不可表示：Easybook（モンユワ・マグウェ線）、MMBusTicket（Foreign not allowed／NRC）

## 追加要望（2026-12-29 兄貴）
- 路線ごとにバス会社の電話番号（予約・問い合わせ）を載せる。公式サイト・公式FBページ等で確認できたものだけ、出典と確認日付き。すでに調べた路線の会社（Shwe Mandalar、Mandalar Minn、JJ Express、Myat Mandalar Tun 等）も次のGOで番号を集める。

## ハットリくん追加回答 1〜4（2026-12-29 19:52受領・出典URL未受領・未確認）
- ピンダヤ：Elite Express ヤンゴン17:30発 70,000チャット、2026年8月運行開始
- シュエボー：ヤンゴン直行16:00発 65,000チャット（2026年12月の投稿）。マンダレーからの直行道路は12/28時点で閉鎖のまま、迂回路は未確認
- サレー、ガンゴー、カンバル、イェーウー、カレーワ：確かな数字なし（不明のまま）
- ワケマ：会社候補 Aung Chan Thar など、ヤンゴン発最終13時頃。船情報なし
- 5〜8（マンダレー近距離、チン・カヤー、FBグループ、電話番号）はハットリくん再調査中

## ハットリくん1〜4 出典（2026-12-29 19:53受領・次のGOでリンク確認）
- ピンダヤ開始日：FBページ「The Best Traveling Myanmar」2026-08-25投稿（URLなし）。17:30発70,000：Elite Express公式 Today Trips（ハットリ確認2026-12-29） https://www.eliteexpressmyanmar.com/mm/today-trips-mm?start=40
- シュエボー ヤンゴン直行16:00/65,000：FBグループ「အောင်မဂ်လာအဝေးပြေး ကားလက်မှတ်အရောင်းဌာန」2026-12-26 https://www.facebook.com/groups/1279509466301626/permalink/2264120934507136/
  マンダレー道閉鎖：m.CDM Domestic News 12/29号（DVB 12/28転載） https://moemaka.net/eng/2026/12/december-29-2026-m-cdm-domestic-news/
- ワケマ 会社名：FBコメント欄2026-04-22（非公式）。最終13時頃：FBグループ「ဝါးခယ်မသူ ဝါးခယ်မသားများ ဆုံဆည်းရာ」2026-10-21 https://www.facebook.com/groups/1234137970401520/permalink/2566197803862190/

## ハットリくん5〜8（2026-12-29 19:55受領・未確認）
兄貴が一緒に貼ったリンク：https://www.facebook.com/t76el9icfd/posts/pfbid0Y6orHEJsF69aK4LuNTBWx5smEY98LzzSj5FhWm5vKgDYFqHRCo1Mg38kQiLdRCevl ／ https://facebook.com/groups/829391174360310/ （どの項目の出典か未確認）
- 5 マンダレー近距離：バス数字は4町とも取れず。マダヤ行き列車1,000チャット（DVB 2026-08）。チャウッセー：マンダレー06:00発ネピドー行き列車が停車（情報省 2025-11）。モゴック料金は確認中。
- 6 チン・カヤー：外国人は普通に行けない（各国が渡航中止）。ロイコーは陸路一部再開報道あり、12/29にも攻撃報道。ハカは道使えず出入り制限。→危険バッジ維持。
- 7 FBグループ：実在確認7つ（例「長距離バスゲートを探す・チケットを探す」約57,000人）。MMBusTicket公式ページも稼働。グループ名・URLの一覧は未受領。
- 8 電話：Shwe Mandalar 09765461126〜092228735（公式サイトFAQ、と主張。番号の範囲表記が不自然なので要確認）。JJ Express、Famous Traveller、Myat Mandalar Tun、Eliteは「前に公式ページから取得済み」とのことだが、こちらは未受領。

## ハットリくん追加：FBグループ7つと電話番号（2026-12-29 19:56受領・次のGOで各ページ確認）
FBグループ（情報集め用、アプリには載せない）：
1. အဝေးပြေး ကားဂိတ်ရှာမယ်၊ ကားလက်မှတ်ရှာမယ် https://facebook.com/groups/829391174360310/
2. ကားလက်မှတ် နဲ့ ခရီးသွားဝန်ဆောင်မှု https://facebook.com/groups/1694186790735573/
3. အောင်မဂ်လာအဝေးပြေး ကားဂိတ်များနှင့် လက်မှတ်အရောင်းဌာန https://facebook.com/groups/1206440520162612/
4. မန္တလေးကားဂိတ်များ နှင့် ကားလက်မှတ်ဖြတ်လိုသူများ https://facebook.com/groups/566593868856032/
5. မြဝတီကားလက်မှတ်အရောင်းဌာန https://facebook.com/groups/3800929363467866/
6. ပုဂံခရီးသွားမယ်လည်မယ် https://facebook.com/groups/1872145289848666/
7. မြန်မာပြည်တွင်း ခရီးသွားဝန်ဆောင်မှု လုပ်ငန်း https://facebook.com/groups/748386819442668/
電話番号（公式ページで要再確認してから掲載）：
- JJ Express：+95 9772823000／09-977181230 https://www.jjexpress.net/contact_us
- Famous Traveller：099788113366 https://famoustravellerinternational.com/contact
- Myat Mandalar Tun：09 2050907／09 2050919（ヤンゴン窓口） https://www.myatmandalartun.com/form/contact.html
- Elite Express：09 977 838 311 公式FB投稿 https://www.facebook.com/Elite.Express.Com.Mm/posts/pfbid0C8eJLe8xg2sPPYD7T6SNRkF66eHKLcDrg3DN37oXP3ffAmJnNPhTJTbJKiQiqy7il
- Shwe Mandalar：FAQに「Phone: 09765461126 ~ 092228735」（2番号を〜でつないだ表記、本数不明） https://shwemandalar.official-crystal.com/faqs ※公式ドメイン shwemandalarexpress.com.mm と違うので公式か要確認
