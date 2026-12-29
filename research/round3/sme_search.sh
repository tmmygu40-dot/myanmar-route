#!/bin/bash
# usage: sme_search.sh "FROM" "TO" "MM/DD/YYYY" outfile
cd /workspace/myanmar-route-research3/sources/web/sme
FROM="$1"; TO="$2"; D="$3"; OUT="$4"
if [ ! -s cj.txt ] || [ ! -s fresh.html ]; then
  curl -s -m 30 -c cj.txt -A "Mozilla/5.0" https://shwemandalarexpress.com.mm/ -o fresh.html
fi
TOK=$(grep -o -m1 'name="_token" value="[^"]*"' fresh.html | sed 's/.*value="//;s/"//')
curl -s -m 40 -b cj.txt -c cj.txt -A "Mozilla/5.0" -e https://shwemandalarexpress.com.mm/ -X POST https://shwemandalarexpress.com.mm/find-bus \
  --data-urlencode "_token=$TOK" --data-urlencode "tab_key=" --data-urlencode "busFrom=$FROM" --data-urlencode "busTo=$TO" \
  --data-urlencode "departureDate=$D" --data-urlencode "passenger=local" --data-urlencode "seat=1" -o "$OUT" -w "%{http_code} %{size_download}\n"
python3 - "$OUT" <<'EOF'
import re,html,sys
t=open(sys.argv[1],encoding='utf-8',errors='ignore').read()
s=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)
s=html.unescape(re.sub(r'<[^>]+>',' ',s))
s=re.sub(r'\s+',' ',s)
i=s.find('Welcome')
print(s[:200])
for k in ['Kyats','MMK','ks','Seat','Depart','No bus','not found','available']:
    j=s.find(k)
    if j>=0: print('['+k+']', s[max(0,j-700):j+900]); break
EOF
