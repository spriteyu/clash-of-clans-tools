# -*- coding: utf-8 -*-
"""汇总 -> page_data.json（合并逐级属性）"""
import json, base64, io, os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda f: os.path.join(HERE, f)

D = json.load(open(P('final_all.json'), encoding='utf-8'))
A = json.load(open(P('assets_min.json'), encoding='utf-8'))
ST = json.load(open(P('stats.json'), encoding='utf-8'))
logo = json.load(open(P('logo.json'), encoding='utf-8'))

im = Image.open(io.BytesIO(base64.b64decode(logo['b']))).convert('RGBA')
s = 480 / im.size[0]
im = im.resize((480, int(im.size[1] * s)), Image.LANCZOS)
buf = io.BytesIO(); im.save(buf, 'WEBP', quality=85, method=6)
LOGO = {'m': 'image/webp', 'b': base64.b64encode(buf.getvalue()).decode()}

items = []
missing = []
for it in D['items']:
    st = ST.get(it['en']) or {}
    lvstat = st.get('lv') or {}
    levels = []
    for L in it['levels']:
        rec = dict(L)
        extra = lvstat.get(str(L['lv']))
        if extra:
            rec.update(extra)
        levels.append(rec)
    if not lvstat:
        missing.append(it['en'])
    items.append({
        'cn': it['cn'], 'en': it['en'], 'cat': it['cat'], 'id': it.get('id'),
        'levels': levels,
        'count': it.get('count', {}),
        'icons': it.get('icons', {}),
        's': st.get('s', {}),
    })

out = {
    'meta': {'th_min': 8, 'th_max': 19, 'built': '2026-12-01'},
    'items': items,
    'wallcount': D['wallcount'],
    'logo': LOGO,
    'res': A['res'],
}
json.dump(out, open(P('page_data.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
print('条目', len(items), '大小 %.2f MB' % (len(open(P('page_data.json'), 'rb').read()) / 1048576))
print('无属性条目', len(missing), missing[:12])
for th in (8, 12, 19):
    n = sum(1 for it in items for L in it['levels'] if L['th'] == th)
    print('TH%d 升级项 %d' % (th, n))
