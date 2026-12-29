#!/bin/bash
cd /workspace/myanmar-route-research23/sources
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
get() { code=$(curl -sL -A "$UA" --max-time 22 -o "$1" -w "%{http_code} %{size_download}" "$2"); echo "$1 $code"; sleep 1; }
get famous_mdy_monywa.html "https://famoustravellerinternational.com/buses/Mandalay/Monywa?departureDate=2026-12-30&passenger=local&seat=1"
get famous_monywa_mdy.html "https://famoustravellerinternational.com/buses/Monywa/Mandalay?departureDate=2026-12-30&passenger=local&seat=1"
get famous_routes.html "https://famoustravellerinternational.com/page/routes"
get mm_routes.html "https://mandalarminn.com.mm/page/routes"
get elite_today.html "https://eliteexpressmyanmar.com/en/today-trips/todaybus"
get shwe_bago_hpaan.html "https://shwemandalarexpress.com.mm/buses/Bago/Hpa-An?departureDate=2026-12-30&passenger=local&seat=1"
get shwe_thaton_hpaan.html "https://shwemandalarexpress.com.mm/buses/Thaton/Hpa-An?departureDate=2026-12-30&passenger=local&seat=1"
get shwe_bagan_kalaw.html "https://shwemandalarexpress.com.mm/buses/Bagan~Nyaung-U/Kalaw?departureDate=2026-12-30&passenger=local&seat=1"
get shwe_bagan_inle.html "https://shwemandalarexpress.com.mm/buses/Bagan~Nyaung-U/Nyaung%20Shwe?departureDate=2026-12-30&passenger=local&seat=1"
get shwe_kalaw_hsipaw.html "https://shwemandalarexpress.com.mm/buses/Kalaw/Hsipaw?departureDate=2026-12-30&passenger=local&seat=1"
get boots_bagan.html "https://www.bootsnall.com/myanmar/bagan"
