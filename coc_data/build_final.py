# -*- coding: utf-8 -*-
"""汇总 -> page_data.json"""
import json, base64, io
from PIL import Image

D = json.load(open('coc_data/final_all.json', encoding='utf-8'))
A = json.load(open('coc_data/assets_min.json', encoding='utf-8'))
logo = json.load(open('coc_data/logo.json', encoding='utf-8'))

im = Image.open(io.BytesIO(base64.b64decode(logo['b']))).convert('RGBA')
s = 480 / im.size[0]
im = im.resize((480, int(im.size[1] * s)), Image.LANCZOS)
buf = io.BytesIO(); im.save(buf, 'WEBP', quality=85, method=6)
LOGO = {'m': 'image/webp', 'b': base64.b64encode(buf.getvalue()).decode()}

items = []
for it in D['items']:
    items.append({
        'cn': it['cn'], 'en': it['en'], 'cat': it['cat'],
        'levels': it['levels'],
        'count': it.get('count', {}),
        'icons': it.get('icons', {}),
    })

out = {
    'meta': {'th_min': 8, 'th_max': 19, 'built': '2026-12-01'},
    'items': items,
    'wallcount': D['wallcount'],
    'logo': LOGO,
    'res': A['res'],
}
json.dump(out, open('coc_data/page_data.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('条目', len(items), '大小 %.2f MB' % (len(open('coc_data/page_data.json', 'rb').read()) / 1048576))
for th in (8, 12, 19):
    n = sum(1 for it in items for L in it['levels'] if L['th'] == th)
    print('TH%d 升级项 %d' % (th, n))
