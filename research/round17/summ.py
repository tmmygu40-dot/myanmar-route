import re, html
from pathlib import Path
for name in ['scan_Seikphyu.html','scan_Swar.html','scan_Myo_Hla.html','scan_Kaytumadi.html','scan_Kume.html','scan_Myitnge.html','scan_Malun.html','scan_Migyaungye.html','scan_Letpanhla.html','scan_Sin_Hpyu_Kyun.html','try_Yedashe.html']:
    p=Path('/workspace/myanmar-route-research17/sources')/name
    if not p.exists():
        print('missing', name); continue
    t=p.read_text(errors='ignore')
    text=html.unescape(re.sub(r'<script[\s\S]*?</script>',' ', t))
    text=re.sub(r'<[^>]+>','\n', text)
    lines=[re.sub(r'\s+',' ',x).strip() for x in text.splitlines() if re.sub(r'\s+',' ',x).strip() and x.strip()!='-->']
    ops=[]
    if 'Bus Operator' in lines:
        i=lines.index('Bus Operator')
        for l in lines[i+1:]:
            if re.fullmatch(r'\d{1,2}:\d{2} [AP]M', l):
                break
            if l!='All Operators':
                ops.append(l)
    routes=sorted(set(x.strip() for x in re.findall(r'Yangon-[A-Za-z0-9()\- /]+', t)))
    fares=sorted(set(re.findall(r'>\s*([0-9]{1,3},[0-9]{3})\s*<', t)))
    durs=sorted(set(x.strip() for x in re.findall(r'Estimated Duration\s*:\s*([^<]+)', t)))
    print('==', name, 'ops', ops)
    print(' fares', fares, 'durs', durs)
    print(' routes', routes[:3])
