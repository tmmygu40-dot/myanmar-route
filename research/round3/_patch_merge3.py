p='/workspace/myanmar-route/merge_research.py'
s=open(p).read()
old='    deferred_demu = []\n'
assert s.count(old)==1
s=s.replace(old, old+'    later_corrections = []\n',1)
old2='''            if not hits:
                raise SystemExit("訂正の対象が見つかりません: " + spec)
            applied += 1'''
new2='''            if not hits:
                later_corrections.append(c)
                continue
            applied += 1'''
assert old2 in s
s=s.replace(old2,new2,1)
old3='                d["routes"].append(r)\n'
assert s.count(old3)==1
new3=old3+'''
        # 新しく足した路線への訂正を付ける
        still = []
        for c in later_corrections:
            found = False
            for r in d["routes"]:
                if r in existing_routes:
                    continue
                for op in r["options"]:
                    if matches(r, op, c["route"]):
                        record(op, c)
                        applied += 1
                        found = True
            if not found:
                still.append(c)
        if still:
            raise SystemExit("訂正の対象が見つかりません: " + still[0]["route"])
'''
s=s.replace(old3,new3,1)
open(p,'w').write(s)
print('ok')
