import re, html
from pathlib import Path
base=Path("/workspace/myanmar-route-research22/sources")
checks = {
"dojo_magwe.html": ["bagan","popa","taungdwingyi","pakokku"],
"dojo_bago.html": ["hpa-an","hpa an","inle","nyaung"],
"dojo_taunggyi.html": ["bagan","kalaw"],
"dojo_hinthada.html": ["pathein","myanaung","train"],
"dojo_amarapura.html": ["mandalay","bus","pickup"],
"dojo_meiktila.html": ["taungoo","thazi","myingyan"],
"dojo_myingyan.html": ["thazi","mandalay","bus"],
"dojo_kyaiktiyo.html": ["hpa-an","hpa an","mawlamyine","bago"],
"dojo_myawaddy.html": ["mawlamyine","hpa"],
"dojo_thaton.html": ["hpa-an","hpa an","mawlamyine"],
"dojo_kalaymyo.html": ["mandalay","tamu","yangon"],
"dojo_bhamo.html": ["katha","boat","bus"],
"dojo_hsipaw.html": ["kalaw","mandalay","train"],
"dojo_shwenyaung.html": ["thazi","kalaw","train"],
"dojo_kyauktan.html": ["thanlyin","yangon","bus"],
"dojo_thandwe.html": ["pathein","ngathaing","bus"],
"dojo_pyay.html": ["pathein","shwedaung","bus station","highway bus"],
"pathein_dojo.html": ["ngwe","pyay","hinthada","myaungmya","thandwe","ngathaing"],
"eleven_hinthada_rail.html": ["2024","2025","2026"],
}
for name, keys in checks.items():
    p=base/name
    if not p.exists():
        print("missing", name); continue
    raw=p.read_text(errors="ignore")
    dates=re.findall(r"(?:dateModified|datePublished|article:modified_time|article:published_time)[^0-9]{0,40}(20\d\d-\d\d-\d\d)", raw)
    t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw, flags=re.I)
    t=html.unescape(re.sub(r"<[^>]+>"," ",t))
    t=re.sub(r"\s+"," ",t)
    print("\n====", name, dates[:3])
    low=t.lower()
    for k in keys:
        i=low.find(k.lower())
        if i<0:
            print("  no", k)
        else:
            print("  ", k, ":", t[max(0,i-100):i+280])
