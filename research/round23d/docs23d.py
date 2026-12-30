from pathlib import Path
base=Path("/workspace/myanmar-route")
body="""- ハットリくん調査Eの出典と、残りの路線の情報を追加。確認記録は research/round23d/notes23d.md。
- タジー→シュエニャウンのGNLM記事は主に2025年11月のタウンジー観光列車だが、同じ記事にタジー05:00発の旅客列車も載っている。
- マンダレー→タダウーは夕方の列車の時刻を要確認にした。モーラミャイン→ミヤワディは裏付けのない料金を削除。
- 「2025年以降の情報が見つからない」：54路線 → 47路線。日付付きの2025〜2026年の出典URLがある7路線だけ外した。
- 運休・危険を含め、どの行き方の状態も変えていない。キャッシュ myanmar-route-v32。
- 場所208、路線283、行き方443。不明182、古い情報143、運行確認81、運休・危険37。
- ホームページ（ストアではなくホームページ）：https://tmmygu40-dot.github.io/myanmar-route/

"""
for name,title in [("RESUME.md","# 次回ここから再開（2026-12-30 日本時間）"),("PROGRESS.md","## 2026-12-30（日本時間）第23弾追記：ハットリくん調査Eの出典")]:
 p=base/"docs"/name
 p.write_text(title+"\n\n"+body+p.read_text())
