import urllib.request, urllib.parse, json, time, os, sys

P = 'http://127.0.0.1:7897'
op = urllib.request.build_opener(urllib.request.ProxyHandler({'http': P, 'https': P}))
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
API = 'https://clashofclans.fandom.com/api.php'

def get(params):
    params = dict(params); params['format'] = 'json'
    u = API + '?' + urllib.parse.urlencode(params)
    for attempt in range(4):
        try:
            r = urllib.request.Request(u, headers=UA)
            return json.load(op.open(r, timeout=60))
        except Exception as e:
            if attempt == 3: raise
            time.sleep(1.5)

def catmembers(cat, ns=0):
    out = []; cont = None
    while True:
        p = {'action': 'query', 'list': 'categorymembers', 'cmlimit': '500', 'cmtitle': 'Category:' + cat}
        if ns: p['cmnamespace'] = ns
        if cont: p['cmcontinue'] = cont
        d = get(p)
        out += [x['title'] for x in d.get('query', {}).get('categorymembers', [])]
        cont = d.get('continue', {}).get('cmcontinue')
        if not cont: break
    return out

CATS = sys.argv[1:] or ['Buildings', 'Troops', 'Spells', 'Heroes', 'Pets',
                        'Siege Machines', 'Traps', 'Resources', 'Army Buildings',
                        'Defensive Buildings', 'Equipment', 'Town Hall']
res = {}
for c in CATS:
    try:
        m = catmembers(c)
    except Exception as e:
        m = ['ERR:' + str(e)[:60]]
    res[c] = m
    print('%-22s %d' % (c, len(m)))
json.dump(res, open('coc_data/cats.json', 'w'), ensure_ascii=False, indent=1)
