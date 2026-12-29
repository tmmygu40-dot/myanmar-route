import re, html
from pathlib import Path

def text(p):
    raw=Path(p).read_text(errors="ignore")
    t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw, flags=re.I)
    t=html.unescape(re.sub(r"<[^>]+>"," ",t))
    return re.sub(r"\s+"," ",t)

p="/workspace/myanmar-route-research16/sources/mr_ygn-mdy_grid.html"
t=text(p)
print("len", len(t))
for k in ["တောင်ငူ","သာစည်","မိတ္ထီလာ","နေပြည်တော်","ပဲခူး","Updated"]:
    i=t.find(k)
    print(k, i, t[max(0,i-30):i+80] if i>=0 else "")

# station names list
# print a chunk around Taungoo
i=t.find("တောင်ငူ")
print("\nAROUND", t[max(0,i-200):i+400])
