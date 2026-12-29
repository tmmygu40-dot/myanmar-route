from pathlib import Path
memo=Path('/workspace/myanmar-route-research22/notes22.md').read_text().split('\n\n',1)[1]
p=Path('/workspace/myanmar-route/docs/RESUME.md')
p.write_text('# 次回ここから再開（2026-12-29 日本時間）\n\n第22弾（残り68本）まで作業。\n\n'+memo+'\n'+p.read_text())
p=Path('/workspace/myanmar-route/docs/PROGRESS.md')
p.write_text('## 2026-12-29（日本時間）第22弾：残り68本\n\n'+memo+'- アプリのコミット c043681\n\n'+p.read_text())
