from pathlib import Path
base=Path("/workspace/myanmar-route")
body="""- ハットリくん調査Fを反映。原文は docs/bob-discussion/hattori_F_2026-12-30.md、確認記録は research/round23e/notes23e.md。
- 運行確認にしたのは1件：パテイン→グエサウンのハイエース。行き方を8件追加（すべて不明）。
- 外国人は乗れないバスの注意を、該当路線と全体の「よくある困りごと」に追加。公式ページで確認できた電話番号29件を追加。
- 「2025年以降の情報が見つからない」：47路線 → 39路線。運休・危険は解除していない。キャッシュ myanmar-route-v33。
- 場所208、路線283、行き方451。不明189、古い情報143、運行確認82、運休・危険37。
- ホームページ（ストアではなくホームページ）：https://tmmygu40-dot.github.io/myanmar-route/

"""
for name,title in [("RESUME.md","# 次回ここから再開（2026-12-30 日本時間）"),("PROGRESS.md","## 2026-12-30（日本時間）第23弾追記：ハットリくん調査F")]:
 p=base/"docs"/name
 p.write_text(title+"\n\n"+body+p.read_text())
