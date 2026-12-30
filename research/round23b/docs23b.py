from pathlib import Path
memo = Path("/tmp/research23b/notes23b.md").read_text().strip() + "\n"
root=Path("/workspace/myanmar-route/docs")
p=root/"RESUME.md"
p.write_text("# 次回ここから再開（2026-12-30 日本時間）\n\n第23弾追記（ハットリくん調査E）まで作業。\n\n"+memo+"\n"+p.read_text())
p=root/"PROGRESS.md"
p.write_text("## 2026-12-30（日本時間）第23弾追記：ハットリくん調査E\n\n"+memo+"\n"+p.read_text())
