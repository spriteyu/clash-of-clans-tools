# -*- coding: utf-8 -*-
"""把一份真实村庄导出洗成"示例档案"：等级统一压到 TH7 满级、清掉进行中的升级、替换标签。
用法：python tracker/make_demo.py <源导出.json> <输出.json> [目标TH, 默认7]
"""
import json, re, sys, time

BASE = 'D:/WorkBuddy/2026-12-01-14-29-52/'
src, dst = sys.argv[1], sys.argv[2]
TH = int(sys.argv[3]) if len(sys.argv) > 3 else 7

items = json.load(open(BASE + 'coc_data/items.json', encoding='utf-8'))
byen = {it['en']: it for it in items}

IDMAP = {}
for line in open(BASE + 'tracker/gen_ninja.py', encoding='utf-8'):
    pass
srctext = open(BASE + 'tracker/gen_ninja.py', encoding='utf-8').read()
blk = re.search(r'IDMAP=\{(.*?)\n\}', srctext, re.S).group(1)
IDMAP = dict(re.findall(r"(\d+)\s*:\s*'([^']+)'", blk))


def cap(en, lvl):
    it = byen.get(en)
    if not it:
        return None
    ok = [L['lv'] for L in it['levels'] if L.get('th') and L['th'] <= TH]
    if not ok:
        return None
    return min(lvl, max(ok)) if lvl else max(ok)


v = json.load(open(src, encoding='utf-8'))
out = {'tag': '#DEMO0000', 'timestamp': int(time.time())}
for key in ('buildings', 'traps', 'units', 'spells', 'heroes', 'siege_machines',
            'pets', 'equipment', 'buildings2', 'traps2', 'units2', 'heroes2'):
    rows = []
    for e in v.get(key, []):
        en = IDMAP.get(str(e['data']))
        if not en:
            continue
        nv = cap(en, e.get('lvl', 1))
        if nv is None:
            continue
        r = {'data': e['data'], 'lvl': nv}
        if e.get('cnt'):
            r['cnt'] = e['cnt']
        rows.append(r)
    out[key] = rows
for key in ('decos', 'obstacles', 'skins', 'sceneries', 'emotes', 'boosts',
            'decos2', 'obstacles2', 'skins2', 'building_variants', 'building_variants2'):
    out[key] = []

json.dump(out, open(dst, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('demo written:', dst, 'TH', TH, 'items', {k: len(v) for k, v in out.items() if isinstance(v, list) and v})
