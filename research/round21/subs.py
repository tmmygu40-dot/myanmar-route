import re
from pathlib import Path
p=Path("/workspace/myanmar-route-research21/sources/twante.en-US.vtt")
lines=[]
for line in p.read_text(errors="ignore").splitlines():
    if not line.strip() or "-->" in line or line.startswith("WEBVTT") or line.startswith("Kind:") or line.startswith("Language:"):
        continue
    line=re.sub(r"<[^>]+>","",line).strip()
    if line and (not lines or lines[-1]!=line):
        lines.append(line)
print("\n".join(lines))
