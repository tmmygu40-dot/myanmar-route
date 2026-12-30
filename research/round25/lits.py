import re,sys
s=open(sys.argv[1]).read()
lits=[]
pat = re.compile(r'"((?:[^"\\\\]|\\\\.)*)"|\'((?:[^\'\\\\]|\\\\.)*)\'')
for m in pat.finditer(s):
    t=m.group(1) if m.group(1) is not None else m.group(2)
    if re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', t) and t not in lits: lits.append(t)
print(len(lits))
for t in lits: print(repr(t)[:200])
