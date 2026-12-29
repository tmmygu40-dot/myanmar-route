#!/bin/bash
cd /workspace/myanmar-route-research22/sources
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36'
curl -sL -A "$UA" -o ta_hpaan_kinpun.html -w "ta %{http_code} %{size_download}\n" "https://www.tripadvisor.com/ShowTopic-g3601197-i35176-k12215871-Hpa_An_to_Kinpun-Hpa_An_Kayin_State.html"
curl -sL -A "$UA" -o easy_tgi_bagan.html -w "easy %{http_code} %{size_download}\n" "https://www.easybook.com/en-sg/bus/booking/taunggyi-to-bagan"
curl -sL -A "$UA" -o shwebo_dojo.html -w "shwebo %{http_code} %{size_download}\n" "https://www.traveldojo.com/shwebo/"
curl -sL -A "$UA" -o boat_sched.html -w "boat %{http_code} %{size_download}\n" "https://myanmartravelinformation.com/free-tour-info/before-you-come/boat-schedules.html"
curl -sL -A "$UA" -o listingal_pyay2.html -w "list %{http_code} %{size_download}\n" "https://listingal.com/en/myanmar/southern-myanmar/pyay/topic5407"
