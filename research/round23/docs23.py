from pathlib import Path
memo=Path('/workspace/myanmar-route-research23/notes23.md').read_text().strip()+'\n'
root=Path('/workspace/myanmar-route/docs')
p=root/'RESUME.md'
p.write_text('# 次回ここから再開（2026-12-29 日本時間）\n\n'+memo+'\n'+p.read_text())
p=root/'PROGRESS.md'
p.write_text('## 2026-12-29（日本時間）第23弾：残り56本\n\n'+memo+'\n'+p.read_text())
