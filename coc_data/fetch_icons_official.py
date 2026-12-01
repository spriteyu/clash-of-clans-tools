# -*- coding: utf-8 -*-
"""按官方条目名补齐图标"""
import json, os, subprocess, base64, re, time, io
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

CDN = 'https://assets.clashk.ing/'
M = json.load(open('coc_data/manifest.json', encoding='utf-8'))['assets']
D = json.load(open('coc_data/final_all.json', encoding='utf-8'))['items']
A = json.load(open('coc_data/assets_min.json', encoding='utf-8'))

def slugs(kind, prefix, pat):
    out = {}
    for x in M[kind]:
        p = x['path']
        if not p.startswith(prefix): continue
        m = re.match(pat, p)
        if m: out.setdefault(m.group(1), []).append(int(m.group(2)) if m.lastindex and m.lastindex >= 2 else 0)
    return {k: sorted(v) for k, v in out.items()}

BLD = slugs('buildings', 'buildings/home-village/', r'buildings/home-village/(.+?)/level_(\d+)\.webp$')
TRAP = slugs('traps', 'traps/home-village/', r'traps/home-village/(.+?)/level_(\d+)\.webp$')
TROOP = {p.split('/')[1] for p in (x['path'] for x in M['troops']) if p.startswith('troops/') and p.count('/') == 2}
HERO = {p.split('/')[1] for p in (x['path'] for x in M['heroes']) if p.startswith('heroes/') and p.count('/') == 2}
PET = {p.split('/')[1] for p in (x['path'] for x in M['pets']) if p.startswith('pets/') and p.count('/') == 2}
SPELL = {os.path.basename(x['path'])[:-5] for x in M['spells']}
EQUIP = {os.path.basename(x['path'])[:-5] for x in M['equipment']}

def slug(n):
    return n.lower().replace('.', '').replace(' ', '_')

def get(url):
    for _ in range(3):
        r = subprocess.run(['curl', '-sS', '-L', '-m', '25', '-x', 'http://127.0.0.1:7897',
                            '-o', '_i.bin', '-w', '%{http_code}', url], capture_output=True, text=True)
        if r.stdout.strip() == '200' and os.path.exists('_i.bin') and os.path.getsize('_i.bin') > 100:
            return open('_i.bin', 'rb').read()
        time.sleep(0.3)
    return None

def shrink(raw):
    try:
        im = Image.open(io.BytesIO(raw)).convert('RGBA')
        if max(im.size) > 96:
            s = 96 / max(im.size)
            im = im.resize((max(1, int(im.size[0] * s)), max(1, int(im.size[1] * s))), Image.LANCZOS)
        b = io.BytesIO(); im.save(b, 'WEBP', quality=72, method=6)
        return b.getvalue()
    except Exception:
        return raw

tasks = []
need = {}
for it in D:
    s = slug(it['en'])
    cat = it['cat']
    if cat in ('防御', '资源', '军队', '大本营', '其他'):
        if s in BLD:
            need[it['en']] = {str(l): 'buildings/home-village/%s/level_%d.webp' % (s, l) for l in BLD[s]}
    elif cat == '陷阱':
        if s in TRAP:
            need[it['en']] = {str(l): 'traps/home-village/%s/level_%d.webp' % (s, l) for l in TRAP[s]}
    elif cat == '英雄':
        if s in HERO: need[it['en']] = {'0': 'heroes/%s/icon.webp' % s}
    elif cat == '宠物':
        if s in PET: need[it['en']] = {'0': 'pets/%s/icon.webp' % s}
    elif cat in ('兵种', '暗黑兵种', '攻城器械', '小队兵种'):
        if s in TROOP: need[it['en']] = {'0': 'troops/%s/icon.webp' % s}
    elif cat in ('法术', '暗黑法术'):
        cand = s if s in SPELL else s + '_spell'
        if cand in SPELL: need[it['en']] = {'0': 'spells/%s.webp' % cand}
    elif cat == '英雄装备':
        if s in EQUIP: need[it['en']] = {'0': 'equipment/%s.webp' % s}

for en, mp in need.items():
    for lv, path in mp.items():
        tasks.append((en, lv, path))
print('待下载', len(tasks))

def work(t):
    en, lv, path = t
    b = get(CDN + path)
    return en, lv, b

icon_cache = {}
try:
    icon_cache = json.load(open('coc_data/icons_store.json', encoding='utf-8'))
    print('缓存图标', len(icon_cache))
except Exception:
    pass
tasks = [t for t in tasks if t[0] not in icon_cache]
print('缓存后待下载', len(tasks))

done = 0
with ThreadPoolExecutor(max_workers=10) as ex:
    for en, lv, b in ex.map(work, tasks):
        done += 1
        if not b:
            print('  FAIL', en, lv); continue
        icon_cache.setdefault(en, {})[lv] = {'m': 'image/webp', 'b': base64.b64encode(shrink(b)).decode()}

# 合并进 items
for it in D:
    if it['en'] in icon_cache:
        it['icons'] = icon_cache[it['en']]

json.dump(icon_cache, open('coc_data/icons_store.json', 'w'), ensure_ascii=False, separators=(',', ':'))
FULL = json.load(open('coc_data/final_all.json', encoding='utf-8'))
FULL['items'] = D
json.dump(FULL, open('coc_data/final_all.json', 'w'), ensure_ascii=False)
missing = [it['cn'] for it in D if not it['icons']]
print('仍缺图标', len(missing), missing)
if os.path.exists('_i.bin'): os.remove('_i.bin')
