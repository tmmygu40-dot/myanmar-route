import re, html
from pathlib import Path
base=Path("/workspace/myanmar-route-research22/sources")
checks = {
"dojo_kyaiktiyo.html": ["hpa", "mawlamyine", "bus"],
"dojo_myawaddy.html": ["mawlamyine", "bus", "road"],
"dojo_thaton.html": ["hpa", "bus", "train"],
"dojo_bhamo.html": ["katha", "boat", "bus", "river"],
"dojo_hsipaw.html": ["kalaw", "train", "bus"],
"dojo_shwenyaung.html": ["thazi", "train", "bus"],
"pathein_dojo.html": ["ngwe saung", "pyay", "hinthada", "myaungmya"],
"eleven_hinthada_rail.html": ["published", "August", "2024", "2025", "2026"],
"dojo_amarapura.html": ["Mandalay centre", "Getting around", "bus"],
"dojo_kalaymyo.html": ["Tamu", "Mandalay"],
}
for name, keys in checks.items():
    raw=(base/name).read_text(errors="ignore")
    dates=re.findall(r"(?:dateModified|datePublished|article:modified_time|article:published_time)[^0-9]{0,40}(20\d\d-\d\d-\d\d)", raw)
    t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw, flags=re.I)
    t=html.unescape(re.sub(r"<[^>]+>"," ",t))
    t=re.sub(r"\s+"," ",t)
    print("\n====", name, dates[:4])
    low=t.lower()
    for k in keys:
        i=low.find(k.lower())
        if i<0:
            print("  no", k)
        else:
            print("  ", k, ":", t[max(0,i-120):i+340])
