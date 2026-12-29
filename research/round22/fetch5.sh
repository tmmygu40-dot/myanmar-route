#!/bin/bash
cd /workspace/myanmar-route-research22/sources
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
fetch() {
  name="$1"; url="$2"
  code=$(curl -sL -A "$UA" --max-time 25 -o "$name" -w "%{http_code} %{size_download}" "$url")
  echo "$name $code"
}
fetch mt_bagan_inle.html "https://myanmartrains.info/bus-times-tickets-bagan-to-inle-lake/"
fetch easy_mdy_pakokku.html "https://www.easybook.com/en-kh/bus/booking/mandalay-to-pakokku"
fetch easy_tgi_bagan2.html "https://www.easybook.com/bus/booking/taunggyi-to-baganshwepyihighwayterminal"
fetch wiki_kyaiktiyo.html "https://en.wikivoyage.org/wiki/Kyaiktiyo"
fetch wiki_ngwe.html "https://en.wikivoyage.org/wiki/Ngwe_Saung"
fetch fromto_ye.html "https://fromto.travel/en/myanmar/ye/mawlamyine"
fetch listingal_pyay3.html "https://listingal.com/en/myanmar/southern-myanmar/pyay/topic5407"
