# 次回ここから再開（2026-12-29 日本時間）

使用量の上限が近いため、第6弾の途中で調査を止めた。兄貴の次のGOまで調査は再開しない。
第6弾の統合：コミット 1fda458。現在、場所138か所・路線185本・乗り場36か所。
ホームページ（GitHub Pages、ストアではありません）：https://tmmygu40-dot.github.io/myanmar-route/

## 残っている調査
1. ミンブ・イェナンジャウン・ガンゴー：地図に場所があるだけで、行き方がまだない。
2. マグウェ・シュエボ・ザガイン・カレーワ：最近の運行情報を探す。
3. マンダレーからの近距離バス：乗り場、運行会社、料金、時刻。
4. タジー（Thazi）からの接続、およびタゼー（Taze）周辺。第6弾ではタジーの新しい接続を入れていなかった。
5. ワケーマ・ラプッタ・マウビンの詳しい行き方：第5b弾で原典が見つからなかった情報を再確認する。
6. Shwe Mandalar の小さい町までの料金：途中の町で降りる場合の正確な料金・乗車時刻を確認する。
7. 座標のない乗り場：残っている作業として3か所が挙がっている。現在の data/routes.json で座標が入っていないのは次の5か所。
   - ヤンゴン鉄道 事前予約窓口（ボージョーアウンサン通り、サクラタワー向かい）
   - ヤンゴン ソーボーヂーゴン・バスステーション（空港近く）
   - カロー 中央バス乗り場
   - ニャウンウー ローカルバス乗り場（メインロード沿い）
   - タウンングー バス会社の切符売り場（町の東側に点在）
8. チン州とカヤー州の町。
9. モン州・カイン州、バゴー地域、シャン州南部の町（docs/bob-discussion/towns_to_add.md を参照）。
10. ハットリくんの大きい一覧への回答：受け取った情報は、出典ごとに確認してから入れる。

## ハットリくん40町の答え（未確認・出典確認待ち）
アプリのデータには入れていない。すべて目安。
- ヤンゴン発は、ほぼアウンミンガラー発。
- ネット予約の便に「外国人不可・身分証必須」の表示が多い。
- 鉄道に新しい特急があり、公式に時刻表・料金がある。
- 数字が取れた町：メイッティーラ、モンユワ、パアン、マグウェ、パコック、タウンジー、カロー、ピイ（鉄道）。
- 例：タウンジー行きはヤンゴン19:00発・75,000チャット。パアンは1日7便・20,000〜40,000チャット。
- 情報がなかった町：シングー、サレー、ガンゴー、カンバル、イェーウー、カレーワ、ピンダヤ。
- 注意：シュエボーは2026年12月に道路封鎖があり、料金・時間が大きく変わっている。
- 次回：アプリに入れる前に、1件ずつ元の出典で確認する（ハットリくんに出典URLを頼んである）。

## 再開するときの作業
- 第6弾の元データ：data/research/round6/、作業フォルダー /workspace/myanmar-route-research6/。
- 新しい調査は data/research/round7/ に置き、python3 build_data.py && python3 enrich_data.py で統合する。
- 料金・時刻は目安とし、出典と確認日を付ける。90日以内の独立した出典が2件あれば運行確認。

---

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
