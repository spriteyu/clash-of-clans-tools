# -*- coding: utf-8 -*-
"""按官方条目名抓取每个等级 / 图标，写入 icons_store.json，并合并进 final_all.json。

修复：旧版用 ThreadPoolExecutor 并发调用 curl，多个线程共用同一个临时文件 _i.bin，
会互相覆盖，导致大量图片错位、重复甚至损坏。现在每个请求在内存中读取，
并且支持断点续传（已下载的条目不会重复请求，失败的下次重跑会补上）。
"""
import json, os, sys, time, base64, re, io, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed
from PIL import Image

# 优先走 ClashKing 官方资源仓库的 raw 地址（同一个 CDN 源文件，但国内访问稳定、快得多），
# 失败再回退到原来的 assets.clashk.ing。
MIRRORS = [
    'https://raw.githubusercontent.com/ClashKingInc/ClashKingAssets/main/assets/',
    'https://assets.clashk.ing/',
]
HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda f: os.path.join(HERE, f)
M = json.load(open(P('manifest.json'), encoding='utf-8'))['assets']
D = json.load(open(P('final_all.json'), encoding='utf-8'))['items']


def slugs(kind, prefix, pat):
    out = {}
    for x in M[kind]:
        p = x['path']
        if not p.startswith(prefix):
            continue
        m = re.match(pat, p)
        if m:
            out.setdefault(m.group(1), []).append(int(m.group(2)) if m.lastindex and m.lastindex >= 2 else 0)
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


def valid_image(raw):
    try:
        im = Image.open(io.BytesIO(raw))
        im.verify()
        return True
    except Exception:
        return False


def fetch_once(url):
    req = urllib.request.Request(url, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Accept': 'image/webp,image/png,image/*,*/*;q=0.8',
    })
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read()


def get(path):
    """内存中下载，带镜像回退与重试；绝不共用临时文件。"""
    last = ''
    for round_no in range(4):
        for base in MIRRORS:
            url = base + urllib.parse.quote(path, safe="/'()-_.")
            try:
                raw = fetch_once(url)
                if len(raw) > 100 and valid_image(raw):
                    return raw
                last = '%s: bad image %d bytes' % (url, len(raw))
            except Exception as e:
                last = '%s: %s: %s' % (url, type(e).__name__, e)
        time.sleep(0.3 + 0.4 * round_no)
    print('  FAIL', path, '|', last, flush=True)
    return None


def shrink(raw):
    try:
        im = Image.open(io.BytesIO(raw)).convert('RGBA')
        if max(im.size) > 96:
            s = 96 / max(im.size)
            im = im.resize((max(1, int(im.size[0] * s)), max(1, int(im.size[1] * s))), Image.LANCZOS)
        b = io.BytesIO()
        im.save(b, 'WEBP', quality=72, method=6)
        return b.getvalue()
    except Exception:
        return raw


# ---- 规划每个条目需要的图片 ----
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
        if s in HERO:
            need[it['en']] = {'0': 'heroes/%s/icon.webp' % s}
    elif cat == '宠物':
        if s in PET:
            need[it['en']] = {'0': 'pets/%s/icon.webp' % s}
    elif cat in ('兵种', '暗黑兵种', '攻城器械', '小队兵种'):
        if s in TROOP:
            need[it['en']] = {'0': 'troops/%s/icon.webp' % s}
    elif cat in ('法术', '暗黑法术'):
        cand = s if s in SPELL else s + '_spell'
        if cand in SPELL:
            need[it['en']] = {'0': 'spells/%s.webp' % cand}
    elif cat == '英雄装备':
        if s in EQUIP:
            need[it['en']] = {'0': 'equipment/%s.webp' % s}

# --fresh：丢弃旧缓存中规划到的条目（旧缓存已被并发覆盖污染），全部重下；
# 不在 need 里的键（例如城墙等特殊图标）保留。
CACHE = P('icons_store.json')
try:
    old = json.load(open(CACHE, encoding='utf-8'))
except Exception:
    old = {}

extra_store = {}
cache = {}
if old and '--fresh' not in sys.argv:
    cache = {k: v for k, v in old.items() if isinstance(v, dict)}
else:
    for k, v in old.items():
        if k not in need:
            extra_store[k] = v

tasks = []
for en, mp in need.items():
    have = cache.get(en) or {}
    for lv, path in mp.items():
        if lv in have and isinstance(have[lv], dict) and have[lv].get('b'):
            continue
        tasks.append((en, lv, path))
print('规划条目', len(need), '图片', sum(len(v) for v in need.values()), '待下载', len(tasks), flush=True)


def save_cache():
    out = {}
    for k, v in extra_store.items():
        out[k] = v
    for k, v in cache.items():
        if k in need:
            out[k] = {lv: v[lv] for lv in need[k] if lv in v and isinstance(v[lv], dict) and v[lv].get('b')}
    json.dump(out, open(CACHE + '.tmp', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    os.replace(CACHE + '.tmp', CACHE)


def work(t):
    en, lv, path = t
    raw = get(path)
    if not raw:
        return en, lv, None
    return en, lv, {'m': 'image/webp', 'b': base64.b64encode(shrink(raw)).decode()}


if tasks:
    done = 0
    with ThreadPoolExecutor(max_workers=16) as ex:
        futs = [ex.submit(work, t) for t in tasks]
        for fut in as_completed(futs):
            en, lv, rec = fut.result()
            if rec is None:
                continue
            cache.setdefault(en, {})[lv] = rec
            done += 1
            if done % 20 == 0:
                print('  已下载', done, '/', len(tasks), flush=True)
                save_cache()
    save_cache()

# 校验完整性
missing = []
for en, mp in need.items():
    for lv in mp:
        if not (cache.get(en, {}).get(lv) or {}).get('b'):
            missing.append((en, lv))
print('缓存完成，缺图', len(missing), missing[:10], flush=True)
if missing:
    print('有缺图，重跑本脚本会只补缺失项。')
    sys.exit(1)

# 合并进 final_all.json
for it in D:
    if it['en'] in cache and it['en'] in need:
        it['icons'] = {lv: cache[it['en']][lv] for lv in need[it['en']] if lv in cache[it['en']]}
FULL = json.load(open(P('final_all.json'), encoding='utf-8'))
FULL['items'] = D
json.dump(FULL, open(P('final_all.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print('已合并图标进 final_all.json；无图标条目', len([it['cn'] for it in D if not it['icons']]))
