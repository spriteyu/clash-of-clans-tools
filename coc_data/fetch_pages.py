import urllib.request, urllib.parse, json, time, sys

P = 'http://127.0.0.1:7897'
op = urllib.request.build_opener(urllib.request.ProxyHandler({'http': P, 'https': P}))
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
API = 'https://clashofclans.fandom.com/api.php'

def get(params):
    params = dict(params); params['format'] = 'json'
    data = urllib.parse.urlencode(params).encode()
    for a in range(5):
        try:
            r = urllib.request.Request(API, data=data, headers=UA)
            return json.load(op.open(r, timeout=90))
        except Exception as e:
            if a == 4:
                print('  ERR', e)
                return {}
            time.sleep(1.2 * (a + 1))

CATS = json.load(open('coc_data/cats.json', encoding='utf-8'))
SKIP = ('Builder Base', 'Clan Capital', '/Skins', 'Skin ', 'Strategy', 'Trivia',
        'Gallery', 'Unlocks', 'Upgrade Differences', 'Altar', 'Squad', 'Post',
        'Decorations', 'Obstacles', 'Houses', 'Building Strategy', 'Skin Sets')
EXACT_SKIP = {'Buildings', 'Troops', 'Spells', 'Heroes', 'Pets', 'Siege Machines',
              'Traps', 'Resources', 'Army', 'Army Buildings/Home Village',
              'Defensive Buildings/Home Village', 'Resource Buildings/Home Village',
              'Other Buildings/Home Village', 'Dark Elixir Troops', 'Elixir Troops',
              'Super Troops', 'Temporary Troops', 'Squads', 'Equipment', 'Gems', 'Ores',
              'Heroes', "Hero's Journey", 'Hero Banner', 'Hero Equipment', 'Dark Spells',
              'Elixir Spells', 'Troop Movement Speed', 'Cumulative Costs',
              'Cumulative Costs/Home Village', 'Clan House', 'Pet House', 'Wall'}

cands = []
for c, ms in CATS.items():
    for t in ms:
        if ':' in t or t.startswith('User:'): continue
        if t in EXACT_SKIP: continue
        if any(s in t for s in SKIP): continue
        cands.append(t)
cands = sorted(set(cands))
print('候选页面', len(cands))

out = {}
try:
    out = json.load(open('coc_data/pages_all.json', encoding='utf-8'))
except Exception:
    pass
todo = [t for t in cands if t not in out]
print('待抓', len(todo))

B = 40
for i in range(0, len(todo), B):
    batch = todo[i:i + B]
    d = get({'action': 'query', 'prop': 'revisions', 'rvprop': 'content',
             'rvslots': 'main', 'titles': '|'.join(batch), 'redirects': 1})
    pages = d.get('query', {}).get('pages', {})
    got = 0
    for pid, p in pages.items():
        t = p.get('title')
        if not t or 'missing' in p: continue
        try:
            out[t] = p['revisions'][0]['slots']['main']['*']
            got += 1
        except Exception:
            pass
    print('  %d/%d 抓取 %d 页' % (i // B + 1, (len(todo) + B - 1) // B, got), flush=True)
    if (i // B) % 5 == 0:
        json.dump(out, open('coc_data/pages_all.json', 'w'), ensure_ascii=False)

json.dump(out, open('coc_data/pages_all.json', 'w'), ensure_ascii=False)
print('总计', len(out), '页')
