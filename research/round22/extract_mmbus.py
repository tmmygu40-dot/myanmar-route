import re, html
from pathlib import Path
base=Path("/workspace/myanmar-route-research22/sources/mmbus22")
for p in sorted(base.glob("*.html")):
    raw=p.read_text(errors="ignore")
    if p.stat().st_size < 400:
        print(p.name, p.stat().st_size, raw.strip().replace("\n"," ")[:180])
    else:
        t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw, flags=re.I)
        t=html.unescape(re.sub(r"<[^>]+>"," ",t))
        t=re.sub(r"\s+"," ",t)
        print("\n====", p.name, p.stat().st_size)
        print(t[:2500])
