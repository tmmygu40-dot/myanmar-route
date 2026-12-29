#!/bin/bash
cd /workspace/myanmar-route-research22/sources
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36'
fetch() {
  local src="$1" dst="$2" name="$3"
  curl -sL -A "$UA" -H "HX-Request: true" -o "mmbus_$name.html" -w "mmbus $name %{http_code} %{size_download}\n" "https://www.mmbusticket.com/main/tripResultsFragment?sourceId=$src&destId=$dst&date=2026-12-30&numSeats=1&isForeigner=false&vehicleType=express"
}
fetch Pathein "Ngwe Saung" pathein_ngwesaung
fetch Pyay Pathein pyay_pathein
fetch Bagan Kalaw bagan_kalaw
fetch Mandalay Monywa mandalay_monywa
fetch Yangon Kyaikkami yangon_kyaikkami
fetch Mawlamyine Dawei mawlamyine_dawei
fetch Bago "Hpa-An" bago_hpaan
fetch Bagan "Nyaung Shwe" bagan_nyaungshwe
curl -sL -A "$UA" -o pyay_listingal.html -w "pyay %{http_code} %{size_download}\n" "https://listingal.com/en/myanmar/southern-myanmar/pyay/topic5407"
curl -sL -A "$UA" -o jj_home.html -w "jj %{http_code} %{size_download}\n" "https://www.jjexpress.net/"
curl -sL -A "$UA" -o shwe_home.html -w "shwe %{http_code} %{size_download}\n" "https://shwemandalarexpress.com.mm/"
