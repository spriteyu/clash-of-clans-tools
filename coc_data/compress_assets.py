# -*- coding: utf-8 -*-
"""压缩图标：统一缩到 <=96px，webp q=72"""
import json, base64, io, sys
from PIL import Image

P = 'coc_data/assets_all.json'
d = json.load(open(P, encoding='utf-8'))
MAX = 96
Q = 72
total_in = total_out = 0

def shrink(b64):
    global total_in, total_out
    raw = base64.b64decode(b64['b'])
    total_in += len(raw)
    try:
        im = Image.open(io.BytesIO(raw))
        im.load()
    except Exception:
        total_out += len(raw)
        return b64
    im = im.convert('RGBA')
    w, h = im.size
    if max(w, h) > MAX:
        s = MAX / max(w, h)
        im = im.resize((max(1, int(w * s)), max(1, int(h * s))), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, 'WEBP', quality=Q, method=6)
    out = buf.getvalue()
    total_out += len(out)
    return {'m': 'image/webp', 'b': base64.b64encode(out).decode()}

for k, v in d['items'].items():
    for lv in list(v):
        v[lv] = shrink(v[lv])
for k in list(d['res']):
    d['res'][k] = shrink(d['res'][k])

json.dump(d, open('coc_data/assets_min.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('原始 %.2f MB -> 压缩 %.2f MB' % (total_in / 1048576, total_out / 1048576))
print('b64 后大小 %.2f MB' % (sum(len(x['b']) for v in d['items'].values() for x in v.values()) / 1048576))
