p='/workspace/myanmar-route/merge_research.py'
lines=open(p).read().split('\n')
start=next(i for i,l in enumerate(lines) if l.startswith('    checked = rnew["meta"]'))
end=next(i for i,l in enumerate(lines) if 'd["meta"]["reportEmail"]' in l)
body=lines[start:end]
newbody=['    problems = []','    route_tips_extra = {}','    for rnew in rounds:']+['    '+l if l.strip() else l for l in body]
newbody+=[
'        for cp in rnew.get("common_problems", []):',
'            if cp not in problems:',
'                problems.append(cp)',
]
lines=lines[:start]+newbody+['    if problems:','        d["common_problems"] = problems']+lines[end:]
open(p,'w').write('\n'.join(lines))
print('patched')
