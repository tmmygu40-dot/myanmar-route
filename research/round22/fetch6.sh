#!/bin/bash
cd /workspace/myanmar-route-research22/sources
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
fetch() {
  name="$1"; url="$2"
  code=$(curl -sL -A "$UA" --max-time 25 -o "$name" -w "%{http_code} %{size_download}" "$url")
  echo "$name $code"
}
fetch mizzima_kalay_tamu.html "https://eng.mizzima.com/2026/08/11/37363"
fetch dojo_thanlyin.html "https://www.traveldojo.com/thanlyin/"
fetch dojo_dawei.html "https://www.traveldojo.com/dawei/"
fetch dojo_kawthaung.html "https://www.traveldojo.com/kawthaung/"
fetch dojo_kalaw.html "https://www.traveldojo.com/kalaw/"
fetch dojo_pakokku.html "https://www.traveldojo.com/pakokku/"
fetch dojo_monywa.html "https://www.traveldojo.com/monywa/"
fetch dojo_katha.html "https://www.traveldojo.com/katha/"
fetch dojo_hpaan.html "https://www.traveldojo.com/hpa-an/"
fetch dojo_pyay.html "https://www.traveldojo.com/pyay/"
fetch dojo_taungoo.html "https://www.traveldojo.com/taungoo/"
fetch dojo_myeik.html "https://www.traveldojo.com/myeik/"
fetch dojo_bagan.html "https://www.traveldojo.com/bagan/"
fetch dojo_ye.html "https://www.traveldojo.com/ye/"
