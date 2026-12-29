# ミャンマー路線

ミャンマーの地図で行き先を押すと、出発地からの行き方（バス・列車・船など）、料金・所要時間の目安、乗り場、チケットの買い方が出るアプリです。

- 公開ページ: https://tmmygu40-dot.github.io/myanmar-route/
- データ: `data/routes.json`（場所 `places`、乗り場 `stops`（type: stop）、路線 `routes`）
- データを作り直す: 最初に python3 build_data.py、次に python3 enrich_data.py を実行します。続けて merge_research.py が動き、data/research/routes_new.json と data/research/roundN/routes_new.json（番号順）の追加調査データと既存ルートの訂正を統合します。
- 料金・時間はすべて「目安」です。各行き方に出典と確認日を付けています。わからないものは「情報未確認」と表示します。
