import re, html
from pathlib import Path
base=Path("/workspace/myanmar-route-research22/sources")
files = {
 "dojo_thanlyin.html": ["kyauktan", "thongwa", "bus", "ferry"],
 "dojo_dawei.html": ["mawlamyine", "kawthaung", "myeik", "ye", "bus", "boat"],
 "dojo_kalaw.html": ["thazi", "bagan", "hsipaw", "taungoo", "train", "bus"],
 "dojo_pakokku.html": ["mandalay", "bagan", "bus", "boat"],
 "dojo_monywa.html": ["mandalay", "ye-u", "ye u", "mingin", "bus"],
 "dojo_katha.html": ["naba", "bhamo", "boat", "train", "bus"],
 "dojo_hpaan.html": ["kyaiktiyo", "bago", "thaton", "dawei", "myawaddy", "bus"],
 "dojo_pyay.html": ["pathein", "shwedaung", "bus station", "highway"],
 "dojo_taungoo.html": ["mandalay", "meiktila", "kalaw", "train", "bus"],
 "dojo_myeik.html": ["bokpyin", "kawthaung", "dawei", "boat", "bus"],
 "dojo_bagan.html": ["kalaw", "inle", "nyaung", "pakokku", "magway", "bus"],
 "mawlamyine_dojo.html": ["dawei", "ye", "myawaddy", "kyaikkami", "bus"],
 "kyaikkami_dojo.html": ["yangon", "mawlamyine", "bus"],
 "pathein_dojo.html": ["ngwe", "myaungmya", "hinthada", "pyay", "bus"],
}
for name, keys in files.items():
    p = base/name
    if not p.exists():
        print("missing", name); continue
    raw=p.read_text(errors="ignore")
    t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw, flags=re.I)
    t=html.unescape(re.sub(r"<[^>]+>"," ",t))
    t=re.sub(r"\s+"," ",t)
    dates=re.findall(r"(?:dateModified|datePublished|article:modified_time)[^0-9]{0,40}(20\d\d-\d\d-\d\d)", raw)
    print("\n========", name, "dates", dates[:3], "len", len(t))
    low=t.lower()
    shown=set()
    for k in keys:
        i=low.find(k.lower())
        if i<0:
            print("  no", k); continue
        # avoid repeating same window
        bucket=i//200
        if bucket in shown:
            continue
        shown.add(bucket)
        print(" --", k, ":", t[max(0,i-70):i+320])
