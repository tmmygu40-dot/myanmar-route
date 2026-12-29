#!/bin/bash
cd /workspace/myanmar-route-research16/sources
for s in ygn-pyay ygn-mlm ygn-bgn ygn-mdy; do
  curl -sS -L -m 40 -A 'Mozilla/5.0' -o "mr_${s}_grid.html" -w "$s %{http_code} %{size_download}\n" "https://www.railways.gov.mm/train-schedule?section=${s}&view=grid&lang=en"
done
