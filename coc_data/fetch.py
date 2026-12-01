import json, urllib.parse, urllib.request, os, time

BASE="https://clashofclans.fandom.com/api.php"
ua={'User-Agent':'Mozilla/5.0 (compatible; research/1.0)'}

def api(params):
    params['format']='json'; params['formatversion']='2'
    url=BASE+'?'+urllib.parse.urlencode(params)
    req=urllib.request.Request(url, headers=ua)
    for _ in range(3):
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.loads(r.read().decode('utf-8'))
        except Exception as e:
            time.sleep(1.5)
    return None

names=json.load(open('names.json'))
out={}
CH=45
for i in range(0,len(names),CH):
    chunk=names[i:i+CH]
    d=api({'action':'query','prop':'revisions','rvslots':'main','rvprop':'content','titles':'|'.join(chunk)})
    if not d: continue
    for p in d['query'].get('pages',[]):
        if 'missing' in p: 
            out[p['title']]=None; continue
        out[p['title']]=p['revisions'][0]['slots']['main']['content']
json.dump(out, open('raw_main.json','w'), ensure_ascii=False)
print(len(out), sum(1 for v in out.values() if v))
