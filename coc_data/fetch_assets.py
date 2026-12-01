# -*- coding: utf-8 -*-
"""按 manifest 抓取每个条目的全部图片（建筑逐级外观 + 兵种/法术/宠物图标 + 资源图标）"""
import json, os, subprocess, base64, re, time
from concurrent.futures import ThreadPoolExecutor

CDN = 'https://assets.clashk.ing/'
M = json.load(open('coc_data/manifest.json', encoding='utf-8'))['assets']
D = json.load(open('coc_data/final_all.json', encoding='utf-8'))['items']

def slugs(kind, prefix):
    out = {}
    for x in M[kind]:
        p = x['path']
        if not p.startswith(prefix): continue
        m = re.match(re.escape(prefix) + r'(.+?)/level_(\d+)\.webp$', p)
        if m: out.setdefault(m.group(1), set()).add(int(m.group(2)))
    return {k: sorted(v) for k, v in out.items()}

BLD = slugs('buildings', 'buildings/home-village/')
TRAP = slugs('traps', 'traps/home-village/')
TROOP = {p.split('/')[1] for p in (x['path'] for x in M['troops']) if p.startswith('troops/') and p.count('/') == 2}
HERO = {p.split('/')[1] for p in (x['path'] for x in M['heroes']) if p.startswith('heroes/') and p.count('/') == 2}
PET = {p.split('/')[1] for p in (x['path'] for x in M['pets']) if p.startswith('pets/') and p.count('/') == 2}
SPELL = {os.path.basename(x['path'])[:-5] for x in M['spells']}

def base_slug(en):
    s = en.split('/')[0]
    s = s.lower()
    s = s.replace("'", '').replace('.', '')
    return s

def cands(en):
    b = base_slug(en)
    c = [b.replace(' ', '_'), b.replace(' ', '-'), b, b.replace(' ', '')]
    return [x for x in dict.fromkeys(c) if x]

def pick(en, pool):
    for c in cands(en):
        if c in pool: return c
    return None

TRAIL = [8, 7, 9, 6, 10, 12, 5, 4, 3, 2, 1, 11, 13, 14, 15, 16, 17, 18, 19, 20, 21]

def get(url):
    for _ in range(4):
        r = subprocess.run(['curl', '-sS', '-L', '-m', '30', '-x', 'http://127.0.0.1:7897',
                            '-o', '_t.bin', '-w', '%{http_code}', url], capture_output=True, text=True)
        if r.stdout.strip() == '200' and os.path.exists('_t.bin') and os.path.getsize('_t.bin') > 100:
            return open('_t.bin', 'rb').read()
        time.sleep(0.4)
    return None

def sniff(b):
    if b[:4] == b'RIFF': return 'image/webp'
    if b[:8] == b'\x89PNG\r\n\x1a\n': return 'image/png'
    if b[:3] == b'GIF': return 'image/gif'
    return 'image/png'

def b64(b):
    return {'m': sniff(b), 'b': base64.b64encode(b).decode()}

# 规划下载任务
plan = {}   # key -> dict
tasks = []  # (key, level, path)

for it in D:
    en, cat = it['en'], it['cat']
    key = en
    plan[key] = {'cat': cat, 'lv': {}}
    if cat in ('防御', '陷阱', '资源', '军队', '大本营'):
        pool = TRAP if cat == '陷阱' else BLD
        sl = pick(en, pool)
        if sl:
            plan[key]['slug'] = sl
            for lv in pool[sl]:
                tasks.append((key, lv, ('buildings/home-village/' if cat != '陷阱' else 'traps/home-village/') + sl + '/level_%d.webp' % lv))
        else:
            plan[key]['slug'] = None
    elif cat == '英雄':
        sl = pick(en, HERO)
        plan[key]['slug'] = sl
        if sl: tasks.append((key, 0, 'heroes/%s/icon.webp' % sl))
    elif cat == '宠物':
        sl = pick(en, PET)
        plan[key]['slug'] = sl
        if sl: tasks.append((key, 0, 'pets/%s/icon.webp' % sl))
    elif cat == '攻城器械':
        sl = pick(en, TROOP)
        plan[key]['slug'] = sl
        if sl: tasks.append((key, 0, 'troops/%s/icon.webp' % sl))
    elif cat in ('法术', '暗黑法术'):
        b = base_slug(en)
        s2 = b.replace(' ', '_')
        plan[key]['slug'] = s2
        if s2 not in SPELL:
            s2 = s2 + '_spell'
        if s2 in SPELL: tasks.append((key, 0, 'spells/%s.webp' % s2))
        else: plan[key]['slug'] = None
    else:  # 兵种/暗黑兵种
        sl = pick(en, TROOP)
        plan[key]['slug'] = sl
        if sl: tasks.append((key, 0, 'troops/%s/icon.webp' % sl))

# 资源图标
RES = {}
for r in ['gold', 'elixir', 'dark_elixir', 'gems', 'shiny_ore', 'glowy_ore', 'starry_ore']:
    tasks.append(('__res__' + r, 0, 'resources/%s.webp' % r))

print('匹配情况：')
miss = [(k, v['cat']) for k, v in plan.items() if v['slug'] is None]
print('  未匹配', len(miss), miss)
print('  下载任务', len(tasks))

def work(t):
    key, lv, path = t
    b = get(CDN + path)
    return key, lv, path, b

res = {}
done = 0
with ThreadPoolExecutor(max_workers=10) as ex:
    for key, lv, path, b in ex.map(work, tasks):
        done += 1
        if not b:
            print('  FAIL', path); continue
        res[(key, lv)] = b

ICON = {}
for (key, lv), b in res.items():
    if key.startswith('__res__'):
        ICON[key] = b; continue
    plan[key]['lv'][str(lv)] = b

json.dump({'plan': {k: {'cat': v['cat'], 'slug': v['slug'], 'levels': sorted(int(x) for x in v['lv'])} for k, v in plan.items()},
           'res': sorted(k for k in ICON)},
          open('coc_data/assets_plan.json', 'w'), ensure_ascii=False)

# 打包
out = {'items': {}, 'res': {}}
for key, v in plan.items():
    if not v['lv']: continue
    out['items'][key] = {str(lv): b64(b) for lv, b in sorted(v['lv'].items())}
for k, b in ICON.items():
    out['res'][k.replace('__res__', '')] = b64(b)

json.dump(out, open('coc_data/assets_all.json', 'w'), ensure_ascii=False, separators=(',', ':'))
tot = sum(len(x['b']) for v in out['items'].values() for x in v.values()) + sum(len(x['b']) for x in out['res'].values())
print('图标条目', len(out['items']), '资源图标', len(out['res']))
print('base64 总大小 %.2f MB' % (tot / 1048576))
if os.path.exists('_t.bin'): os.remove('_t.bin')
