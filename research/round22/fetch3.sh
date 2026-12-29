#!/bin/bash
cd /workspace/myanmar-route-research22/sources
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36'
curl -sL -A "$UA" -o rail_home.html -w "home %{http_code} %{size_download}\n" "https://www.railways.gov.mm/train-schedule?lang=en"
# try shan sections
for s in thazi-kalaw kalaw-shwenyaung thazi-shwenyaung hinthada-pathein mdy-shwebo; do
  curl -sL -A "$UA" -o "rail_$s.html" -w "$s %{http_code} %{size_download}\n" "https://www.railways.gov.mm/train-schedule?section=$s&view=grid&lang=en"
done
curl -sL -A "$UA" -o pyay_search.html -w "pyaywiki %{http_code} %{size_download}\n" "https://en.wikipedia.org/wiki/Pyay"
