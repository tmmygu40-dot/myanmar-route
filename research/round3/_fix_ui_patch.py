p='/workspace/myanmar-route-research3/_patch_ui.py'
s=open(p).read()
s=s.replace("assert s.count(old2)==1", "assert s.count(old2)==2", 1)
open(p,'w').write(s)
print('ok')
