import re,sys,glob,os
os.makedirs('sources/getin',exist_ok=True)
for f in sorted(glob.glob('sources/wv/*.txt')):
    t=open(f).read()
    out=[]
    for m in re.finditer(r'^==\s*(Get in|Get around|By bus|By train|By boat|By ferry|By taxi|By minivan|By car|By plane|By motorbike|By bicycle)\s*==\s*$', t, re.M):
        lvl=2
        start=m.end()
        nxt=re.search(r'^==[^=]', t[start:], re.M)
        end=start+nxt.start() if nxt else len(t)
        out.append('### '+m.group(1)+'\n'+t[start:end].strip())
    # also subsections under Get in
    name=os.path.basename(f)
    open('sources/getin/'+name,'w').write('\n\n'.join(out))
    print(name, sum(len(x) for x in out))
