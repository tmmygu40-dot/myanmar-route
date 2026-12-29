import os, re
d="/workspace/myanmar-route-research/sources/wv"
out=open("/workspace/myanmar-route-research/sources/_getin_all.txt","w")
for f in sorted(os.listdir(d)):
    t=open(os.path.join(d,f)).read()
    lines=t.split("\n")
    # capture sections whose heading contains Get in / Get around / By
    keep=False; buf=[]
    for ln in lines:
        m=re.match(r"^(=+)\s*(.*?)\s*\1$", ln)
        if m:
            h=m.group(2)
            if h in ("Get in","Get around") or keep and len(m.group(1))>2 and h.startswith("By"):
                keep=True
            elif len(m.group(1))<=2:
                keep = h in ("Get in","Get around")
            buf.append(ln); continue
        buf.append(ln)
    # simpler: print from '== Get in ==' until '== See ==' or '== Do =='
    s=t
    i=s.find("== Get in ==")
    if i<0: i=s.find("Get in")
    ends=[s.find(x, i+5) for x in ["== See ==","== Do ==","== Buy ==","== Eat ==","== Sleep =="] if s.find(x,i+5)>0]
    j=min(ends) if ends else len(s)
    seg=s[i:j] if i>=0 else "(no get in)"
    out.write("\n\n########## "+f+"\n"+"\n".join(lines[:5])+"\n"+seg)
out.close()
