import re, json
from pathlib import Path
raw=Path("/workspace/myanmar-route-research21/sources/twante_yt.html").read_text(errors="ignore")
for pat in ["publishDate","uploadDate","dateText"]:
    for m in re.finditer(pat, raw):
        print(pat, raw[m.start():m.start()+120].replace("\n"," "))
        break
# description
m=re.search(r'"shortDescription":"(.*?)"(?:,")', raw)
if m:
    print("DESC", m.group(1)[:1500].encode().decode("unicode_escape", errors="ignore"))
else:
    i=raw.find("shortDescription")
    print("desc idx", i, raw[i:i+800] if i>=0 else "")
