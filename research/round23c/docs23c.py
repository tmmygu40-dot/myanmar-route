from pathlib import Path
base = Path("/workspace/myanmar-route")
body = """- ハットリくんのFacebook検索で2025年以降の投稿がなかった22路線に、「Facebookでも2025年以降の投稿なし（ハットリくん調べ・2026-12-30）。行く前に現地で確認を」を追加。
- 原文は docs/bob-discussion/hattori_E_none_2026-12-30.md。状態と既存の注意は変えていない。キャッシュ myanmar-route-v31。
- 場所208、路線283、行き方443。不明182、古い情報143、運行確認81、運休・危険37。「2025年以降の情報が見つからない」は54路線のまま。
- ホームページ（ストアではなくホームページ）：https://tmmygu40-dot.github.io/myanmar-route/

"""
for name, title in [("RESUME.md", "# 次回ここから再開（2026-12-30 日本時間）"), ("PROGRESS.md", "## 2026-12-30（日本時間）第23弾追記：Facebookで新しい投稿がなかった22路線")]:
    p = base / "docs" / name
    p.write_text(title + "\n\n" + body + p.read_text())
