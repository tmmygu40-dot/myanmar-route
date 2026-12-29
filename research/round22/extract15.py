import re, html
from pathlib import Path
raw=Path("/workspace/myanmar-route-research22/sources/eleven_hinthada_rail.html").read_text(errors="ignore")
t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw, flags=re.I)
t=html.unescape(re.sub(r"<[^>]+>"," ",t))
t=re.sub(r"\s+"," ",t)
i=t.find("News Published")
print(t[i:i+2200])
