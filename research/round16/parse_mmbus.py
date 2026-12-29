#!/usr/bin/env python3
import re, html, json
from pathlib import Path
src = Path("/workspace/myanmar-route-research16/sources")
rows = []
for p in sorted(src.glob("mmbus_*.html")):
    raw = p.read_text(errors="ignore")
    if "No trip is available" in raw and "Trips" not in raw:
        rows.append({"file": p.name, "trips": 0})
        continue
    text = html.unescape(re.sub(r"<script[\s\S]*?</script>", " ", raw))
    text = re.sub(r"<[^>]+>", "\n", text)
    lines = [re.sub(r"\s+", " ", x).strip() for x in text.splitlines()]
    lines = [x for x in lines if x and x != "-->"]
    trips = []
    i = 0
    while i < len(lines):
        if re.fullmatch(r"\d{1,2}:\d{2} [AP]M", lines[i]) and i+1 < len(lines) and lines[i+1] in ("Morning","Afternoon","Evening/Night","Night"):
            dep = lines[i]
            # operator is previous non-filter line sometimes before time, sometimes after route
            prev = lines[i-1] if i else ""
            block = []
            j = i+1
            while j < len(lines):
                if j > i+2 and re.fullmatch(r"\d{1,2}:\d{2} [AP]M", lines[j]) and j+1 < len(lines) and lines[j+1] in ("Morning","Afternoon","Evening/Night","Night"):
                    break
                block.append(lines[j])
                j += 1
            route = next((x for x in block if "-" in x and len(x) > 12 and "Estimated" not in x and "MMK" not in x), "")
            dur = next((x for x in block if x.startswith("Estimated Duration")), "")
            fare = ""
            if "MMK" in block:
                k = block.index("MMK")
                if k+1 < len(block):
                    fare = block[k+1]
            flags = [x for x in block if re.search(r"Foreigner|NRC|Letter", x)]
            ops = [x for x in block if x not in ("Photos","|") and not x.startswith("Standard") and "Bus" not in x and "Seat" not in x and "Choose" not in x and "Instant" not in x and "Select" not in x and "Fee" not in x and "seat" != x and not x.startswith("MMK") and not re.search(r"\d", x) and x not in ("Morning","Afternoon","Evening/Night","Night","Yangon") and "(Departs" not in x and "(Estimated" not in x and len(x) < 40]
            trips.append({"dep": dep, "prev": prev, "route": route, "dur": dur, "fare": fare, "flags": flags[:3], "ops": ops[:4]})
            i = j
            continue
        i += 1
    rows.append({"file": p.name, "trips": len(trips), "items": trips})
Path("/workspace/myanmar-route-research16/mmbus_parsed.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1))
for r in rows:
    print("==", r["file"], "trips", r["trips"])
    for it in r.get("items") or []:
        print(" ", it["dep"], "|", it["prev"], "|", it["fare"], "|", it["dur"], "|", it["route"][:110], "|", "; ".join(it["flags"])[:80])
