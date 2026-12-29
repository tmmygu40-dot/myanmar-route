#!/usr/bin/env python3
import re, html, subprocess, json, time, urllib.parse
from pathlib import Path
ROOT=Path("/workspace/myanmar-route-research14/sources")
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"

def textify(body):
    s=re.sub(r"<script.*?</script>|<style.*?</style>","",body,flags=re.S|re.I)
    s=html.unescape(re.sub(r"<[^>]+>"," | ",s))
    s=re.sub(r"(\s*\|\s*)+"," | ",s)
    return re.sub(r"\s+"," ",s)

def curl(url, dest, extra=None, cookie=None):
    cmd=["curl","-sS","-L","-m","35","-A",UA,"--globoff","-o",str(dest),"-w","%{http_code}|%{url_effective}|%{size_download}"]
    if cookie:
        cmd += ["-c",cookie,"-b",cookie]
    if extra:
        cmd[1:1]=extra
    cmd.append(url)
    p=subprocess.run(cmd, capture_output=True, text=True)
    return p.stdout

# JJ retry spaces
jj=ROOT/"jj"
cookie="/tmp/r14jjbatch.txt"
home=jj/"session.html"
token=re.search(r'name="_token"[^>]*value="([^"]+)"', home.read_text(errors="ignore")).group(1)
for date in ["30-12-2026","31-12-2026"]:
  for frm,to in [("Yangon","Ngwe Saung"),("Yangon","Chaung Tha"),("Yangon","Pyin Oo Lwin "),("Ngwe Saung","Yangon"),("Chaung Tha","Yangon"),("Pyin Oo Lwin ","Yangon")]:
    post=jj/"post.json"
    cmd=["curl","-sS","-L","-m","30","-A",UA,"-c",cookie,"-b",cookie,"-e","https://www.jjexpress.net/","-H","X-Requested-With: XMLHttpRequest","-o",str(post),"-w","%{http_code}"]
    for k,v in [("_token",token),("is_foreigner","false"),("passenger_type","male"),("bus_from",frm),("bus_to",to),("departure_date",date),("adult","1"),("type","bus"),("promo","")]:
        cmd += ["--data-urlencode", f"{k}={v}"]
    cmd.append("https://www.jjexpress.net/find_bus")
    subprocess.run(cmd, capture_output=True, text=True)
    raw=post.read_text(errors="ignore")
    try:
        data=json.loads(raw)
    except Exception:
        print("JJ bad", frm, to, date, raw[:100]); continue
    url=data.get("redirect_url")
    if not url:
        print("JJ none", frm.strip(), to.strip(), date, raw[:120]); continue
    url=url.replace(" ","%20")
    fn=jj/f"{frm.strip().replace(' ','_')}__{to.strip().replace(' ','_')}__{date}.html"
    st=curl(url, fn, cookie=cookie)
    s=textify(fn.read_text(errors="ignore")) if fn.exists() else ""
    prices=re.findall(r"Local - ([0-9,]+) MMK", s)
    times=re.findall(r"Depature Time : ([0-9:]+ [AP]M)", s)
    nobus="no " in s.lower() and "tickets for this date" in s.lower()
    print("JJ", date, frm.strip(), "->", to.strip(), st, "prices", prices, "times", times, "nobus", nobus)
    time.sleep(1.0)

# Mandalar Minn
mms=ROOT/"mms"; mms.mkdir(exist_ok=True)
ids={
"Yangon":"194","Mandalay":"195","Kalaw":"197","Dawei":"199","Bagan":"201","PyinOoLwin":"202","Myeik":"205",
"Meiktila":"207","Magway":"209","Yamethin":"210","Thanbyuzayat":"211","Kyaukse":"214","Taunggyi":"216",
"Pyawbwe":"219","Mawlamyine":"220","Ye":"221","ShweNyaung":"222","NaypyitawBawga":"218","NyaungShwe":"213",
"Kawthaung":"288","Popa":"351","Kyaukpadaung":"215","Pakokku":"1966","Taungoo":"2831","Bokpyin":"289",
}
pairs=[
 ("Yangon","Mawlamyine"),("Yangon","Dawei"),("Yangon","Myeik"),("Yangon","Kawthaung"),
 ("Yangon","Ye"),("Yangon","Thanbyuzayat"),("Yangon","Taungoo"),("Yangon","Magway"),
 ("Yangon","NyaungShwe"),("Yangon","Kalaw"),("Yangon","Kyaukse"),("Yangon","Yamethin"),
 ("Yangon","Pyawbwe"),("Yangon","Pakokku"),("Yangon","Meiktila"),("Yangon","Popa"),
 ("Mandalay","Taunggyi"),("Mandalay","Bagan"),("Mandalay","PyinOoLwin"),("Mandalay","Kyaukse"),
 ("Mandalay","Kalaw"),("Mandalay","NyaungShwe"),("Mandalay","Magway"),("Mandalay","Pakokku"),
 ("Mandalay","Mawlamyine"),("Mandalay","Dawei"),("Mandalay","Taungoo"),("Mandalay","Meiktila"),
 ("Taunggyi","Mandalay"),("Taunggyi","Yangon"),("Taunggyi","NyaungShwe"),("Taunggyi","Kalaw"),
 ("Mawlamyine","Yangon"),("Mawlamyine","Dawei"),("Mawlamyine","Ye"),("Mawlamyine","Thanbyuzayat"),
 ("Mawlamyine","Mandalay"),
]
for date in ["2026-12-30","2026-12-31"]:
  for a,b in pairs:
    q=urllib.parse.urlencode({"nationality":"local","sourceId":ids[a],"destinationId":ids[b],"departureDate":date,"numberOfTravellers":"1","lang":"en"})
    url="https://operator-shopfront-prod.herokuapp.com/operator/mandalarminn?"+q
    fn=mms/f"{a}__{b}__{date}.html"
    st=curl(url, fn)
    s=textify(fn.read_text(errors="ignore")) if fn.exists() else ""
    # trip indicators
    prices=re.findall(r"(?:MMK|Ks)\s*([0-9,]+)|([0-9,]{4,})\s*(?:MMK|Ks)", s)
    flat=[p[0] or p[1] for p in prices]
    no = bool(re.search(r"no trip|not found|No buses|no bus|No result", s, re.I))
    print("MMS", date, a, "->", b, st, "prices", flat[:8], "no", no, "len", len(s))
    time.sleep(0.7)

# High Class
hc=ROOT/"hc"; hc.mkdir(exist_ok=True)
hids={"Yangon":"137","Mandalay":"618","Bhamo":"148","Gangaw":"459","Hakha":"458","Hopin":"143","InDaw":"146","Kale":"139","Mogaung":"145","Mogok":"617","Mohnyin":"144","Myitkyina":"138","Naypyitaw":"619","Tigyaing":"461","ShweKu":"147"}
hpairs=[
 ("Yangon","Mogok"),("Mandalay","Mogok"),("Yangon","Myitkyina"),("Mandalay","Myitkyina"),
 ("Yangon","Mohnyin"),("Mandalay","Mohnyin"),("Yangon","Hopin"),("Mandalay","Hopin"),
 ("Yangon","Bhamo"),("Mandalay","Bhamo"),("Yangon","Kale"),("Mandalay","Kale"),
 ("Yangon","Gangaw"),("Mandalay","Gangaw"),("Yangon","InDaw"),("Mandalay","InDaw"),
 ("Mandalay","Tigyaing"),("Yangon","Hakha"),("Mandalay","Naypyitaw"),("Yangon","Naypyitaw"),
]
for date in ["2026-12-30","2026-12-31"]:
  for a,b in hpairs:
    q=urllib.parse.urlencode({"nationality":"local","sourceId":hids[a],"destinationId":hids[b],"departureDate":date,"numberOfTravellers":"1"})
    url="https://expressticket.innoveller.com/operator/highclass?"+q
    fn=hc/f"{a}__{b}__{date}.html"
    st=curl(url, fn)
    s=textify(fn.read_text(errors="ignore")) if fn.exists() else ""
    prices=re.findall(r"([0-9,]{4,})\s*(?:MMK|Ks)", s)
    no=bool(re.search(r"no trip|No buses|not found|No result", s, re.I))
    print("HC", date, a, "->", b, st, "prices", prices[:8], "no", no, "len", len(s))
    time.sleep(0.7)
print("DONE")
