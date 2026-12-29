p='/workspace/myanmar-route/merge_research.py'
L=open(p).read().split('\n')
i=next(i for i,l in enumerate(L) if l.strip()=='r["options"] = out_opts')
ind=L[i][:len(L[i])-len(L[i].lstrip())]
L[i+1:i+1]=[ind+'if r0.get("tips"):', ind+'    r["tips"] = copy.deepcopy(r0["tips"])']
j=next(j for j,l in enumerate(L) if l.strip()=='if same is not None:')
ind2=L[j][:len(L[j])-len(L[j].lstrip())]
L[j:j]=[ind2+'if same is not None and r.get("tips"):',
        ind2+'    cur = same.setdefault("tips", [])',
        ind2+'    for t in r["tips"]:',
        ind2+'        if t not in cur:',
        ind2+'            cur.append(t)']
open(p,'w').write('\n'.join(L))
print('ok')
