#!/usr/bin/env python3
import os, subprocess, time
os.makedirs("/workspace/myanmar-route-research14/sources", exist_ok=True)
os.chdir("/workspace/myanmar-route-research14/sources")
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"
pairs=[
 ("jj_home.html","https://www.jjexpress.net/"),
 ("jj_contact.html","https://www.jjexpress.net/contact_us"),
 ("elite_today.html","https://www.eliteexpressmyanmar.com/en/today-trips/todaybus"),
 ("elite_home.html","https://www.eliteexpressmyanmar.com/"),
 ("hc_home.html","https://expressticket.innoveller.com/operator/highclass"),
 ("mms_home.html","https://www.mandalarminn.com.mm/"),
 ("mms_shop.html","https://operator-shopfront-prod.herokuapp.com/operator/mandalarminn"),
 ("easy_home.html","https://www.easybook.com/en-mm/bus"),
 ("sme_home.html","https://shwemandalarexpress.com.mm/"),
 ("sme_contact.html","https://shwemandalarexpress.com.mm/contact"),
]
for f,u in pairs:
    p=subprocess.run(["curl","-sS","-L","-m","25","-A",UA,"-o",f,"-w","%{http_code} %{url_effective} %{size_download}",u],capture_output=True,text=True)
    print(f, p.stdout, p.stderr.strip()[:200])
    time.sleep(0.5)
