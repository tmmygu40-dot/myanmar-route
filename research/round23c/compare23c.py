import json, copy, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, "/workspace/myanmar-route-research23c")
from apply_round23c import PAIRS, NOTE

before = json.loads(Path("/tmp/routes-before-23c.json").read_text())
after = json.loads(Path("/workspace/myanmar-route/data/routes.json").read_text())
clean = copy.deepcopy(after)
found = 0
for r in clean["routes"]:
    n = [t for t in r.get("tips", []) if t.get("text_ja") == NOTE]
    if (r["from"], r["to"]) in PAIRS:
        assert len(n) == 1, r
        r["tips"] = [t for t in r["tips"] if t.get("text_ja") != NOTE]
        found += 1
    else:
        assert not n, r
assert found == 22
if before != clean:
    for i, (a, b) in enumerate(zip(before["routes"], clean["routes"])):
        if a != b:
            print("diff route", a["from"], a["to"])
            for k in set(a) | set(b):
                if a.get(k) != b.get(k):
                    print(" key", k)
    print("other keys", [k for k in set(before) | set(after) if k != "routes" and before.get(k) != after.get(k)])
    raise SystemExit("unexpected differences")
opts = [o for r in after["routes"] for o in r["options"]]
print("only added 22 notes")
print(len(after["places"]), len(after["routes"]), len(opts), dict(Counter(o.get("verification_status") for o in opts)))
print("missing tag", sum(any("2025年以降の情報が見つからない" in t.get("text_ja","") for t in r.get("tips",[])) for r in after["routes"]))
