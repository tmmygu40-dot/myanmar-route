# ミャンマー路線 第3弾調査メモ（途中版）
確認日: 2026-12-29（日本時間）

## 状態
- **途中で打ち切り**。routes_new.json はまだ作っていません。集めた出典だけ sources/ に保存しています。
- /workspace/myanmar-route/ と /workspace/myanmar-route-research/ は変更していません（existing_snapshot.txt は読んだ内容の控え）。

## 保存した出典
- sources/wv/ : Wikivoyage のページ。小さい町（ワケーマ、ニャウンドン、パンタノー、ミャウンミャ、レパダンなど）には Wikivoyage のページがありませんでした。
- sources/getin/ : 上のページから「行き方」の部分だけ抜き出したもの。
- sources/web/ : Travelfish（タウンウー、マンダレー、モーラミャイン、パアン、ダウェイ、ミェイク、バガン、ピィ、パテイン、ヤンゴン）、Myanmar Travels（ヤンゴン環状線、2026-08-12）、IMNA（2026-02-11、紛争地域の出身者は推薦状がないとバスの切符を売らない）、Wikitravel（ビリン）、MYANMORE（ニャウンドン、2017-10-02）、Wikipedia（ビルー島、ボージョーアウンサン橋）。
- sources/web/sme/home.html : シュエマンダラー・エクスプレス公式サイト。行き先の一覧に、ピュー、ペンウェゴン、チャウッターガー、ダイクウー、ビリン、ピョーベ、タッコン、ウンドウィン、サインガイン、クメ、ミャッンゲー、レーグーなど小さい町が入っています。検索結果は JavaScript で読み込まれるため、料金・時刻はまだ取れていません。
- 12go は curl だと空（202）、WebFetch だと「便なし」表示でした。

## 使えそうな内容（まだ JSON にしていない）
- ヤンゴン環状線：Myanmar Travels（2026-08-12）によると運行中。料金 800チャット、始発 07:05、最終 16:45、1周およそ2.5時間。切符はどの駅でも買える。
- ビルー島（チャウンゾン）：2017年5月9日にボージョーアウンサン橋が開通（Wikipedia）。Travelfish（2016年ごろ）の船の時刻は橋ができる前の情報なので古い。
- ニャウンドン：MYANMORE（2017-10-02）によると、ヤンゴンのダゴン・エーヤー・バスターミナルからバスで 1,000〜2,000チャット、1時間以内。古い情報。
- ビリン：Wikitravel によると、ヤンゴンのアウンミンガラーからバスで約4時間、06:30から14:30まで1時間おき。列車もある（約4時間）。日付なし。
- タウンウー：Travelfish によると、ヤンゴンからバスで6〜7時間、4,000チャット。メイクテーラ、カロー、マンダレーへのバスもある。古い情報。
- マンダレーのバスターミナル：Travelfish によると、ティリマンダラ（23rd Street）はモンユワ・シュエボ・パコック方面。
- バガン（ニャウンウー）：Travelfish によると、ニャウンウーの小さいローカルバス乗り場からマグウェ・パコック・モンユワ方面。モンユワ行きの乗り合いタクシーはパコック経由で3.5時間、4,000チャット。
- モーラミャイン発のヤンゴン行きバスは、途中のタトン・チャイトー・バゴーで降りられる（Travelfish）。
- ダウェイ方面：南へ向かう通過バスは途中の町で乗せないことがある（Travelfish、2016年）。
- IMNA（2026-02-11）：ラカイン、シャン州北部、モゴック、マグウェ、モンユワ・ミャウン・シュエボの国民登録証を持つ人は、警察署と区の推薦状がないと高速バスの切符を買えない。困りごと（tips）の候補。
- 使わないほうがよい出典：curiousexpeditions（パンタノー）、zormor（ワケーマ）、traveldojo は、中身が自動生成っぽく、あいまい。takeyourbackpack（ワケーマ）も米ドル表示であいまい。

## 残っている作業
1. シュエマンダラーの検索（find-bus）から、小さい町ごとの料金・時刻を取る。
2. デルタ、バゴー地域、モン州、マグウェ、ザガイン、南シャン、ヤンゴン郊外の町どうしの路線を調べる。
3. X・Facebook・Reddit・TripAdvisor で困りごと（tips）を集め、common_problems を作る。
4. Nominatim で座標を取る。
5. routes_new.json、build script、notes を仕上げる。

## 続き（2人目の作業、2026-12-29）
- Phase A 完了：build_round3.py を作り、routes_new.json を保存。新しい町・場所 7、乗り場 5、路線 18（行き方 21）、既存データへの訂正 2。
- Phase B 途中：X は検索したが、困りごとの投稿は見つからず（複合条件の検索は0件）。ウェブでは次の出典を見つけた（まだ JSON には入れていない）：
  - IMNA 2026-02-11 推薦状がないと高速バスの切符を売らない https://monnews.org/2026/02/11/bus-companies-refuse-tickets-without-recommendation-letters-from-conflict-areas/
  - Eleven 2026-05-12 アウンミンガラーで客引きブローカーが逮捕（タクシーの押し売り・ぼったくり） https://elevenmyanmar.com/news/yangon-bus-terminal-brokers-arrested-for-extorting-taxi-drivers-and-passengers
  - asia-study アウンミンガラー案内（2026-11-01 更新）表示が少なく迷いやすい https://asia-study.com/en/aungmingalar-busstation/
  - BNI/KNG 2026-12-11 マンダレー〜ミッチーナーの運賃が約27万→約37万チャットに上昇（迂回のため） https://www.bnionline.net/en/news/fares-mandalay-myitkyina-route-surge-vehicles-take-alternative-roads
  - Eleven 2026-08-15 YBS 市内バス運賃が 9/1 から 200→300、400→600チャット https://elevenmyanmar.com/news/ybs-bus-fares-to-increase-from-200-to-300-kyats-and-400-to-600-kyats-starting-september-1
  - MDN 2026-03-30 ティンジャン中は高速バスの値上げをしないよう指示 https://mdn.gov.mm/en/highway-bus-lines-instructed-not-raise-ticket-prices-during-thingyan
  - 2026-05-11 ヤンゴン〜マンダレーの新しい急行（5列車/6列車）。列車の切符が数日前に売り切れる https://thailand-construction.com/myanmars-yangon-mandalay-modernised-express-launches-amid-fuel-crisis/
  - Facebook グループの投稿（検索結果の抜粋のみ）：2026年は外国人も DEMU 列車に乗れるとのコメント。日付は不明なので、使うなら要確認。
  - Reddit の投稿は 403 で読めなかった。
- Phase C 途中：シュエマンダラーの検索は POST /find-bus で、結果は JSON の redirect_url（例 /buses/Yangon/Phyuu?departureDate=12/30/2026&passenger=local&seat=1）。sme_search.sh を作った。結果ページはまだ読んでいない。
- 残り：tips_round3.json を作って build_round3.py を再実行、SME の結果ページから小さい町の料金・時刻を取る、Googleドライブと GitHub への進捗メモ更新。
