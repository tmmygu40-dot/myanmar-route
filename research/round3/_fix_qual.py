p='/workspace/myanmar-route/merge_research.py'
s=open(p).read()
old='            if qual == "渡し船":'
new='''            if qual == "環状線":
                return any("環状線" in m for m in modes(op)) or "環状線" in (op.get("title") or "")
            if qual == "渡し船":'''
assert s.count(old)==1
s=s.replace(old,new,1)
open(p,'w').write(s)
print('ok')
