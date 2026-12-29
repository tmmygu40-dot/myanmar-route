#!/usr/bin/env python3
import re, html, subprocess, json, time
from pathlib import Path
OUT=Path("/workspace/myanmar-route-research14/sources/jj")
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"
cookie="/tmp/r14jj2.txt"
home=OUT/"home_session2.html"
subprocess.run(["curl","-sS","-L","-m","30","-A",UA,"-c",cookie,"-b",cookie,"-o",str(home),"https://www.jjexpress.net/"])
t=home.read_text(errors="ignore")
token=re.search(r'name="_token"[^>]*value="([^"]+)"', t).group(1)

def search(frm, to, date):
    dest=OUT/"post.json"
    cmd=["curl","-sS","-L","-m","30","-A",UA,"-c",cookie,"-b",cookie,"-e","https://www.jjexpress.net/",
         "-H","X-Requested-With: XMLHttpRequest","-H","Accept: application/json",
         "-o",str(dest),"-w","%{http_code}"]
    for k,v in [("_token",token),("is_foreigner","false"),("passenger_type","male"),("bus_from",frm),("bus_to",to),("departure_date",date),("adult","1"),("type","bus"),("promo","")]:
        cmd += ["--data-urlencode", f"{k}={v}"]
    cmd.append("https://www.jjexpress.net/find_bus")
    p=subprocess.run(cmd, capture_output=True, text=True)
    raw=dest.read_text(errors="ignore")
    print("POST", frm, to, date, p.stdout, raw[:400])
    try:
        data=json.loads(raw)
    except Exception:
        return
    url=data.get("redirect_url")
    if not url:
        return
    lst=OUT/f"list_{frm.strip().replace(' ','_')}_{to.strip().replace(' ','_')}_{date}.html"
    p=subprocess.run(["curl","-sS","-L","-m","30","-A",UA,"-c",cookie,"-b",cookie,"-e","https://www.jjexpress.net/","-o",str(lst),"-w","%{http_code} %{url_effective} %{size_download}",url],capture_output=True,text=True)
    body=lst.read_text(errors="ignore")
    s=re.sub(r"<script.*?</script>|<style.*?</style>","",body,flags=re.S|re.I)
    s=html.unescape(re.sub(r"<[^>]+>"," | ",s))
    s=re.sub(r"(\s*\|\s*)+"," | ",s)
    s=re.sub(r"\s+"," ",s)
    print("LIST", p.stdout)
    for key in ["invalid", "No bus", "no bus", "MMK", "Kyats", "Seat"]:
        pass
    i=s.find("The selected")
    print(s[i:i+200] if i>=0 else "")
    # print around price
    m=re.search(r"(MMK|Kyat|kyat|Price|Departure)", s)
    print(s[m.start()-200:m.start()+1600] if m else s[1500:3200])

search("Yangon","Mandalay","31-12-2026")
