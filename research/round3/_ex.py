import re
out=[]
def show(f, keys, w=900):
    t=open(f).read()
    for k in keys:
        m=re.search(k, t, re.I)
        if m:
            out.append(("[%s :: %s] " % (f,k)) + t[max(0,m.start()-200):m.start()+w].replace(chr(10)," "))
        else: out.append("[none] "+f+" "+k)
show("tf_mandalay.md", ["four main bus stations"], 1400)
show("tf_mawlamyine.md", ["three bus stations", "Thaton"], 900)
show("tf_dawei__dawei_southern_burma_myanmar.md", ["only one road"], 1500)
show("tf_bagan__bagan_central_burma_myanmar.md", ["Pakokku"], 900)
for f in ["td_pakokku.md","jarnia_transport.md","asahi_pakokku.md"]:
    show(f, ["Monywa", "shared taxi"], 700)
open("/workspace/myanmar-route-research3/_ex.txt","w").write((chr(10)*2).join(out))
