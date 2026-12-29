#!/bin/bash
cd /workspace/myanmar-route-research22/sources
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
code=$(curl -sL -A "$UA" --max-time 25 -o shwe_home2.html -w "%{http_code} %{size_download}" "https://shwemandalarexpress.com.mm/"); echo "shwe $code"
code=$(curl -sL -A "$UA" --max-time 25 -o jj_home2.html -w "%{http_code} %{size_download}" "https://www.jjexpress.net/"); echo "jj $code"
code=$(curl -sL -A "$UA" --max-time 25 -o famous_home.html -w "%{http_code} %{size_download}" "https://famoustravellerinternational.com/"); echo "famous $code"
code=$(curl -sL -A "$UA" --max-time 25 -o dnn_home.html -w "%{http_code} %{size_download}" "https://www.doenyinaung.com/"); echo "dnn $code"
code=$(curl -sL -A "$UA" --max-time 25 -o mmbus_home.html -w "%{http_code} %{size_download}" "https://www.mmbusticket.com/"); echo "mmbus $code"
code=$(curl -sL -A "$UA" --max-time 25 -o listingal_pyay4.html -w "%{http_code} %{size_download}" "https://listingal.com/en/myanmar/southern-myanmar/pyay/topic5407"); echo "listingal $code"
