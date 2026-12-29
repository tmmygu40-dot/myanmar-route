import re, html
from pathlib import Path
base=Path("/workspace/myanmar-route-research22/sources")
for name in ["shwe_home2.html","jj_home2.html","famous_home.html","mmbus_home.html"]:
    raw=(base/name).read_text(errors="ignore")
    # option tags
    opts=re.findall(r"<option[^>]*>(.*?)</option>", raw, flags=re.I|re.S)
    opts=[html.unescape(re.sub(r"<[^>]+>","",o)).strip() for o in opts]
    opts=[o for o in opts if o]
    print("\n====", name, "options", len(opts))
    print(", ".join(opts[:120]))
    # also look for city names in json
    cities=sorted(set(re.findall(r'"(?:cityName|name|city)"\s*:\s*"([^"]{2,40})"', raw)))
    print("json names", ", ".join(cities[:80]))
