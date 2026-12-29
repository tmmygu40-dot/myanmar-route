import json, sys, urllib.request, urllib.parse, time, os
UA="MyanmarRouteResearch/1.0 (research for a free travel guide; contact via github tmmygu40-dot)"
for t in sys.argv[1:]:
    url="https://en.wikivoyage.org/w/api.php?action=parse&prop=wikitext&format=json&redirects=1&page="+urllib.parse.quote(t)
    try:
        req=urllib.request.Request(url,headers={"User-Agent":UA})
        d=json.load(urllib.request.urlopen(req,timeout=30))
        if 'parse' not in d: print('MISS',t); continue
        wt=d['parse']['wikitext']['*']
        fn='sources/wv/'+t.replace(' ','_').replace('/','_')+'.txt'
        open(fn,'w').write(wt)
        print('OK',t,len(wt))
    except Exception as e: print('ERR',t,e)
    time.sleep(0.5)
