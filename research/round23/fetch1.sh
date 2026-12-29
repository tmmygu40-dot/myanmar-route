#!/bin/bash
cd /workspace/myanmar-route-research23/sources
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
get() { code=$(curl -sL -A "$UA" --max-time 22 -o "$1" -w "%{http_code} %{size_download}" "$2"); echo "$1 $code"; }
get mandalarminn.html "https://mandalarminn.com.mm/"
get elite.html "https://www.eliteexpressmyanmar.com/"
get famous.html "https://famoustravellerinternational.com/"
get shwe.html "https://shwemandalarexpress.com.mm/"
get jj.html "https://www.jjexpress.net/"
get mmbus.html "https://www.mmbusticket.com/"
get rail_list.html "https://www.railways.gov.mm/train-schedule?view=list&lang=en"
get dojo_ngwe.html "https://www.traveldojo.com/ngwe-saung/"
get dojo_pathein.html "https://www.traveldojo.com/pathein/"
