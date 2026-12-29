p='/workspace/myanmar-route/merge_research.py'
L=open(p).read().split('\n')
assert L[165].strip() == 'if qual == "渡し船":', L[165]
L[166]='                return any("渡し船" in m or "フェリー" in m for m in modes(op)) or "渡し船" in (op.get("title") or "")'
L[167]='            if qual.endswith("乗り換え"):'
open(p,'w').write('\n'.join(L))
print('fixed')
