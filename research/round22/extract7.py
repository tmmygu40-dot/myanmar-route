import re, html
from pathlib import Path
base=Path("/workspace/myanmar-route-research22/sources")
raw=(base/"indo_bagan_inle.html").read_text(errors="ignore")
t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw, flags=re.I)
t=html.unescape(re.sub(r"<[^>]+>"," ",t))
t=re.sub(r"\s+"," ",t)
i=t.find("around a dozen buses")
print(t[i:i+1800])
