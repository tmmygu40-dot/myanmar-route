p='/workspace/myanmar-route/merge_research.py'
s=open(p).read()
old='            if not hits:\n                raise SystemExit("訂正の対象が見つかりません: " + spec)'
new='''            if not hits:
                # 同じ調査で新しく足した路線への訂正なら、その路線に付ける
                for r in d["routes"]:
                    if r in existing_routes:
                        continue
                    for op in r["options"]:
                        if matches(r, op, spec):
                            hits.append((r, op))
            if not hits:
                raise SystemExit("訂正の対象が見つかりません: " + spec)'''
assert old in s, 'old1'
s=s.replace(old,new,1)
old2='    if problems:\n        d["common_problems"] = problems'
new2='''    if problems:
        d["common_problems"] = problems

    # 既存の路線に「よくある困りごと」（tips）を付ける
    TIPS = os.path.join(BASE, "data", "research", "round3", "tips_round3.json")
    if os.path.exists(TIPS):
        tips = load(TIPS).get("existing_route_tips", {})
        for key, items in tips.items():
            a, b = [x.strip() for x in key.split("->")]
            hit = [r for r in d["routes"] if {r["from"], r["to"]} == {a, b}]
            if not hit:
                raise SystemExit("困りごとの対象の路線が見つかりません: " + key)
            for r in hit:
                cur = r.setdefault("tips", [])
                for t in items:
                    if t not in cur:
                        cur.append(t)'''
assert old2 in s, 'old2'
s=s.replace(old2,new2,1)
open(p,'w').write(s)
print('ok')
