import json, sys, urllib.request, urllib.parse, time, os, re
UA="MyanmarRouteResearch/1.0 (research for a free travel guide)"
def get(url):
    req=urllib.request.Request(url,headers={"User-Agent":UA})
    return json.load(urllib.request.urlopen(req,timeout=30))
mode=sys.argv[1]
for t in sys.argv[2:]:
    if mode=='wv':
        url="https://en.wikivoyage.org/w/api.php?action=parse&prop=wikitext&format=json&redirects=1&page="+urllib.parse.quote(t)
        fn='sources/wv/'+t.replace(' ','_').replace('/','_')+'.txt'
    else:
        lang=mode
        url=f"https://{lang}.wikipedia.org/w/api.php?action=query&prop=extracts&explaintext=1&format=json&redirects=1&titles="+urllib.parse.quote(t)
        fn=f'sources/wiki/{lang}_'+t.replace(' ','_').replace('/','_')+'.txt'
    try:
        d=get(url)
        if mode=='wv':
            if 'parse' not in d: print('MISS',t); time.sleep(0.4); continue
            wt=d['parse']['wikitext']['*']
        else:
            pages=d['query']['pages']
            p=next(iter(pages.values()))
            if 'missing' in p or 'extract' not in p: print('MISS',t); time.sleep(0.4); continue
            wt=p['extract']
        open(fn,'w').write(wt)
        print('OK',t,len(wt))
    except Exception as e:
        print('ERR',t,e)
    time.sleep(0.4)
