#!/bin/bash
cd /workspace/myanmar-route-research22/sources
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36'
curl -sL -A "$UA" -o eleven_pathein_rail.html -w "rail %{http_code} %{size_download}\n" "https://elevenmyanmar.com/news/pathein-hinthada-kyangin-railway-section-reopens-for-train-services"
curl -sL -A "$UA" -o trip_thazi.html -w "thazi %{http_code} %{size_download}\n" "https://pk.trip.com/moments/detail/thazi-1911225-156797006?locale=en-PK"
curl -sL -A "$UA" -o indo_bagan_inle.html -w "inle %{http_code} %{size_download}\n" "https://www.indochinatour.com/myanmar-guide/how-to-get-from-bagan-to-inle-lake.html"
curl -sL -A "$UA" -o ngwe_howto.html -w "ngwe %{http_code} %{size_download}\n" "https://myanmar.com/ngwe-saung-beach/how-to-get-to/"
curl -sL -A "$UA" -o kyaikkami_dojo.html -w "khami %{http_code} %{size_download}\n" "https://www.traveldojo.com/kyaikkhami/"
curl -sL -A "$UA" -o eleven_beach.html -w "beach %{http_code} %{size_download}\n" "https://elevenmyanmar.com/news/over-22000-local-foreign-tourists-visit-ayeyawady-beaches-during-new-year-holiday"
curl -sL -A "$UA" -o gomyanmar_katha.html -w "katha %{http_code} %{size_download}\n" "https://www.go-myanmar.com/getting-to-katha"
curl -sL -A "$UA" -o rail_list.html -w "raillist %{http_code} %{size_download}\n" "https://www.railways.gov.mm/train-schedule?view=list&lang=en"
