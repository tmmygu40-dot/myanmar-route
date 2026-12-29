s=open('build_research.py').read()
marker='# --- T-2: 緯度経度の補完'
if 't2_extra.py' not in s:
    s=s.replace(marker, 'exec(open("t2_extra.py").read())\n'+marker, 1)
    open('build_research.py','w').write(s)
print('ok')
