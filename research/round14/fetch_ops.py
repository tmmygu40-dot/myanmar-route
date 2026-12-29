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
    cmd=["curl","-sS","-L","-m","35","-A",UA,"-o",str(dest),"-w","%{http_code}|%{url_effective}|%{size_download}"]
    if cookie:
        cmd += ["-c",cookie,"-b",cookie]
    if extra:
        cmd[1:1]=extra
    cmd.append(url)
    p=subprocess.run(cmd, capture_output=True, text=True)
    return p.stdout, p.stderr.strip()[:160]

# ---------- JJ ----------
jj=ROOT/"jj"; jj.mkdir(exist_ok=True)
cookie="/tmp/r14jjbatch.txt"
home=jj/"session.html"
curl("https://www.jjexpress.net/", home, cookie=cookie)
token=re.search(r'name="_token"[^>]*value="([^"]+)"', home.read_text(errors="ignore")).group(1)
jj_pairs=[
 ("Yangon","Bago "),
 ("Yangon","Mawlamyine"),
 ("Yangon","Ngwe Saung"),
 ("Yangon","Chaung Tha"),
 ("Yangon","Taunggyi"),
 ("Yangon","Bagan"),
 ("Yangon","Naypyitaw"),
 ("Yangon","Pyin Oo Lwin "),
 ("Yangon","Meiktila"),
 ("Yangon","Mandalay"),
 ("Mandalay","Taunggyi"),
 ("Mandalay","Bagan"),
 ("Mandalay","Naypyitaw"),
 ("Mandalay","Pyin Oo Lwin "),
 ("Mandalay","KyaukSe "),
 ("Mandalay","Yangon"),
 ("Taunggyi","Mandalay"),
 ("Taunggyi","Yangon"),
 ("Mawlamyine","Yangon"),
 ("Mawlamyine","Bago "),
 ("Bago ","Yangon"),
 ("Bagan","Mandalay"),
 ("Pyin Oo Lwin ","Mandalay"),
 ("Ngwe Saung","Yangon"),
 ("Chaung Tha","Yangon"),
]
summary=[]
for date in ["30-12-2026","31-12-2026"]:
  for frm,to in jj_pairs:
    post=jj/"post.json"
    cmd=["curl","-sS","-L","-m","30","-A",UA,"-c",cookie,"-b",cookie,"-e","https://www.jjexpress.net/",
         "-H","X-Requested-With: XMLHttpRequest","-o",str(post),"-w","%{http_code}"]
    for k,v in [("_token",token),("is_foreigner","false"),("passenger_type","male"),("bus_from",frm),("bus_to",to),("departure_date",date),("adult","1"),("type","bus"),("promo","")]:
        cmd += ["--data-urlencode", f"{k}={v}"]
    cmd.append("https://www.jjexpress.net/find_bus")
    p=subprocess.run(cmd, capture_output=True, text=True)
    raw=post.read_text(errors="ignore")
    try:
        data=json.loads(raw)
    except Exception:
        summary.append({"site":"jj","from":frm,"to":to,"date":date,"status":"badjson","raw":raw[:120]})
        time.sleep(1.2)
        continue
    url=data.get("redirect_url")
    if not url:
        summary.append({"site":"jj","from":frm,"to":to,"date":date,"status":"noredirect","raw":raw[:180]})
        time.sleep(1.0)
        continue
    fn=jj/f"{frm.strip().replace(' ','_')}__{to.strip().replace(' ','_')}__{date}.html"
    st,_=curl(url, fn, cookie=cookie)
    body=fn.read_text(errors="ignore") if fn.exists() else ""
    s=textify(body)
    prices=re.findall(r"Local - ([0-9,]+) MMK", s)
    times=re.findall(r"Depature Time : ([0-9:]+ [AP]M)", s)
    durs=re.findall(r"Duration : ([^|]+)", s)
    foreign = "Foreigner" in s
    summary.append({"site":"jj","from":frm.strip(),"to":to.strip(),"date":date,"http":st,"prices":prices[:12],"times":times[:12],"durs":[d.strip()[:40] for d in durs[:6]],"nprice":len(prices),"home": "Search Express Bus In Myanmar" in s and "Book Now" not in s})
    print("JJ", date, frm.strip(), "->", to.strip(), st, "prices", prices[:8], "times", times[:6])
    time.sleep(1.1)

json.dump(summary, open(ROOT/"jj_summary.json","w"), ensure_ascii=False, indent=1)
print("JJ done", len(summary))
