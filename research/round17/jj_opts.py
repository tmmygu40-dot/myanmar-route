import re
from pathlib import Path
t=Path('/workspace/myanmar-route-research16/sources/jj_home.html').read_text(errors='ignore')
opts=[]
for x in re.findall(r'<option[^>]*>([^<]*)</option>', t):
    x=' '.join(x.split())
    if x and x not in opts:
        opts.append(x)
print('jj', len(opts))
print(' | '.join(opts))
