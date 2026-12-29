#!/bin/bash
cd /workspace/myanmar-route-research23/sources
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
get() { code=$(curl -sL -A "$UA" --max-time 22 -o "$1" -w "%{http_code} %{size_download}" "$2"); echo "$1 $code"; sleep 1; }
get mm_ye_dawei.html "https://operator-shopfront-prod.herokuapp.com/operator/mandalarminn?nationality=local&sourceId=221&destinationId=199&departureDate=2026-12-30&numberOfTravellers=1"
get mm_myeik_bok.html "https://operator-shopfront-prod.herokuapp.com/operator/mandalarminn?nationality=local&sourceId=205&destinationId=289&departureDate=2026-12-30&numberOfTravellers=1"
get mm_dawei_kaw.html "https://operator-shopfront-prod.herokuapp.com/operator/mandalarminn?nationality=local&sourceId=199&destinationId=288&departureDate=2026-12-30&numberOfTravellers=1"
get mm_magway_bagan.html "https://operator-shopfront-prod.herokuapp.com/operator/mandalarminn?nationality=local&sourceId=209&destinationId=201&departureDate=2026-12-30&numberOfTravellers=1"
get mm_popa.html "https://operator-shopfront-prod.herokuapp.com/operator/mandalarminn?nationality=local&sourceId=215&destinationId=351&departureDate=2026-12-30&numberOfTravellers=1"
get mm_taungoo_meik.html "https://operator-shopfront-prod.herokuapp.com/operator/mandalarminn?nationality=local&sourceId=2831&destinationId=207&departureDate=2026-12-30&numberOfTravellers=1"
