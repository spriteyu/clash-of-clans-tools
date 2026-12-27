# -*- coding: utf-8 -*-
"""构建建筑大师基地（夜世界）数据集：BH1–BH10，含中文名、分类、数量、逐级属性与图标。

数据源：ClashKing 静态数据（sd_buildings / sd_traps / sd_troops / sd_heroes 中 village=builderBase）
图标：manifest.json 中 buildings/builder-base、traps/builder-base、troops、heroes、resources。
输出：coc_data/bb_data.json；图标缓存 coc_data/bb_icons_store.json（断点续传）。
"""
import json, os, re, io, time, base64, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda f: os.path.join(HERE, f)

M = json.load(open(P('manifest.json'), encoding='utf-8'))['assets']

MIRRORS = [
    'https://raw.githubusercontent.com/ClashKingInc/ClashKingAssets/main/assets/',
    'https://assets.clashk.ing/',
]

CN = {
    'Builder Hall': '建筑大师大本营', "O.T.T.O's Outpost": '奥托哨所', 'B.O.B Control': '小博控制室',
    "B.O.T.O’s Shack": 'B.O.T.O 的小屋',
    'Elixir Collector': '圣水收集器', 'Elixir Storage': '圣水瓶', 'Gold Mine': '金矿', 'Gold Storage': '储金罐',
    'Clock Tower': '时光钟楼', 'Gem Mine': '宝石矿井', 'Builder Barracks': '建筑大师训练营',
    'Star Laboratory': '星空实验室', 'Army Camp': '兵营', 'Guard Post': '守卫岗哨',
    'Reinforcement Camp': '预备营', 'Healing Hut': '治疗小屋',
    'Cannon': '加农炮', 'Double Cannon': '双管加农炮', 'Archer Tower': '箭塔', 'Hidden Tesla': '隐形特斯拉',
    'Multi Mortar': '多管迫击炮', 'Firecrackers': '防空火炮', 'Air Bombs': '空中炸弹发射器', 'Crusher': '撼地巨石',
    'Roaster': '熔岩火炮', 'Giant Cannon': '巨型加农炮', 'Mega Tesla': '超级特斯拉电磁塔',
    'Lava Launcher': '熔岩发射器', 'X-Bow': 'X连弩',
    'Push Trap': '弹射陷阱', 'Mine': '地雷', 'Spring Trap': '隐形弹簧', 'Mega Mine': '巨型地雷',
    'Raged Barbarian': '狂暴野蛮人', 'Sneaky Archer': '隐秘弓箭手', 'Beta Minion': '变异亡灵',
    'Boxer Giant': '巨人拳击手', 'Bomber': '炸弹兵', 'Power P.E.K.K.A': '威能皮卡',
    'Cannon Cart': '加农炮战车', 'Drop Ship': '骷髅气球', 'Baby Dragon': '飞龙宝宝',
    'Night Witch': '暗夜女巫', 'Hog Glider': '飞猪骑士', 'Electrofire Wizard': '电火法师',
    'Battle Machine': '战争机器', 'Battle Copter': '战斗直升机',
    'Wall': '城墙',
}

RES = {'Builder Gold': '金币', 'Builder Elixir': '圣水', 'Gems': '宝石'}
NUM = {
    'hitpoints': 'hp', 'dps': 'dps', 'damage': 'dmg', 'duration': 'dur', 'radius': 'rad',
    'heal_on_activation': 'heal', 'heal': 'heal', 'shield_hitpoints': 'shield', 'deployment_time': 'deploy',
}
STATIC = ['housing_space', 'movement_speed', 'attack_speed', 'attack_range', 'is_flying',
          'is_air_targeting', 'is_ground_targeting', 'width', 'type', 'production_building']


def load(f):
    return json.load(open(P('sd_%s.json' % f), encoding='utf-8'))['items']


B = load('buildings'); TR = load('traps'); U = load('troops'); H = load('heroes')


def norm(n):
    return n.replace('’', "'")


def slug_b(n):
    s = n.lower().replace('.', '').replace('’', '').replace("'", '').replace(' ', '_')
    if n == "O.T.T.O's Outpost":
        s = "otto's_outpost"
    return s


def levels_map(kind, prefix):
    out = {}
    for x in M[kind]:
        m = re.match(re.escape(prefix) + r'/(.+?)/level_(\d+)\.webp$', x['path'])
        if m:
            out.setdefault(m.group(1), []).append(int(m.group(2)))
    return out


BLD_IC = levels_map('buildings', 'buildings/builder-base')
TRAP_IC = levels_map('traps', 'traps/builder-base')
TROOP_IC = {x['path'].split('/')[1] for x in M['troops'] if x['path'].startswith('troops/') and x['path'].count('/') == 2}
HERO_IC = {x['path'].split('/')[1] for x in M['heroes'] if x['path'].startswith('heroes/') and x['path'].count('/') == 2}

# ---------- 解锁数量：从建筑大师大本营 unlocks 累计 ----------
BHB = next(b for b in B if b['name'] == 'Builder Hall')
UNLOCK = {}
for L in BHB['levels']:
    bh = L['level']
    for u in (L.get('unlocks') or []):
        key = norm(u['name'])
        UNLOCK.setdefault(key, {})[bh] = u.get('quantity', 1)
UNLOCK_FIRST = {k: min(v) for k, v in UNLOCK.items()}


def count_map(name):
    d = UNLOCK.get(norm(name)) or {}
    out = {}
    for bh in range(1, 11):
        q = sum(v for t, v in d.items() if t <= bh)
        if q > 0:
            out[str(bh)] = q
    return out


# ---------- 图标需求 ----------
def icon_plan():
    need = {}   # en -> {lv(str): path}
    for b in B:
        if b.get('village') != 'builderBase':
            continue
        s = slug_b(b['name'])
        if s in BLD_IC:
            need[b['name']] = {str(l): 'buildings/builder-base/%s/level_%d.webp' % (s, l) for l in sorted(BLD_IC[s])}
    for b in TR:
        if b.get('village') != 'builderBase':
            continue
        s = slug_b(b['name'])
        if s in TRAP_IC:
            need[b['name']] = {str(l): 'traps/builder-base/%s/level_%d.webp' % (s, l) for l in sorted(TRAP_IC[s])}
    for b in U:
        if b.get('village') != 'builderBase':
            continue
        s = slug_b(b['name'])
        if s in TROOP_IC:
            need[b['name']] = {'0': 'troops/%s/icon.webp' % s}
    for b in H:
        if b.get('village') != 'builderBase':
            continue
        s = slug_b(b['name'])
        if s in HERO_IC:
            need[b['name']] = {'0': 'heroes/%s/icon.webp' % s}
    return need


def valid_image(raw):
    try:
        im = Image.open(io.BytesIO(raw)); im.verify(); return True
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


CACHE = P('bb_icons_store.json')
try:
    CACHE_D = json.load(open(CACHE, encoding='utf-8'))
except Exception:
    CACHE_D = {}

need = icon_plan()
miss_slugs = []
for b in B + TR + U + H:
    if b.get('village') != 'builderBase':
        continue
    if b['name'] not in need:
        miss_slugs.append(b['name'])
print('夜世界条目', len(need), '缺图标规划:', miss_slugs, flush=True)

tasks = []
for en, mp in need.items():
    have = CACHE_D.get(en) or {}
    for lv, path in mp.items():
        if not (have.get(lv) or {}).get('b'):
            tasks.append((en, lv, path))
# 资源图标
RES_NEED = {'gold': 'resources/builder_gold.webp', 'elixir': 'resources/builder_elixir.webp'}
for k, path in RES_NEED.items():
    if not (CACHE_D.get('__res__', {}).get(k) or {}).get('b'):
        tasks.append(('__res__', k, path))
print('规划图片', sum(len(v) for v in need.values()) + 2, '待下载', len(tasks), flush=True)

if tasks:
    def work(t):
        en, lv, path = t
        raw = get(path)
        if not raw:
            return en, lv, None
        return en, lv, {'m': 'image/webp', 'b': base64.b64encode(shrink(raw)).decode()}

    done = 0
    with ThreadPoolExecutor(max_workers=12) as ex:
        for fut in as_completed([ex.submit(work, t) for t in tasks]):
            en, lv, rec = fut.result()
            if rec is None:
                continue
            CACHE_D.setdefault(en, {})[lv] = rec
            done += 1
            if done % 30 == 0:
                print('  已下载', done, '/', len(tasks), flush=True)
                json.dump(CACHE_D, open(CACHE, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    json.dump(CACHE_D, open(CACHE, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

miss = [(en, lv) for en, mp in need.items() for lv in mp if not (CACHE_D.get(en, {}).get(lv) or {}).get('b')]
if miss:
    print('缺图', len(miss), miss[:10])
    raise SystemExit(1)


# ---------- 组装条目 ----------
def get_last_attr(levels, key):
    for L in reversed(levels):
        if L.get(key) is not None:
            return L[key]
    return None


# 源数据勘误（'en', 输出等级）→ 覆盖字段（时间单位为分钟）
# - 狂暴野蛮人：ClashKing level 1 upgrade_time 为 0，Wiki「Raged Barbarian」Lv2 研究 30s。
# - 战争机器：Wiki Lv1 建造 900,000 圣水 / 12h（ClashKing 只存升级费用，缺初始建造费）。
# - 战斗直升机：Wiki Lv15 建造 2,500,000（立即建成）；ClashKing 的等级从 1 编起，实际从 Lv15 起。
FIX = {
    ('Raged Barbarian', 2): {'time': 0.5},
    ('Battle Machine', 1): {'cost': 900000, 'time': 720},
    ('Battle Copter', 15): {'cost': 2500000, 'time': None},
}
# 夜世界兵种 / 英雄：ClashKing 的等级从 1 编起，但游戏里的等级编号是从解锁时的等级开始
# （如 Beta Minion 实际是 3–20 级、战斗直升机 15–35 级；依据 Fandom Wiki 各兵种等级表）。
# 这里给出“游戏等级 = 源等级 + 偏移”。
LV_OFF = {
    'Beta Minion': 2, 'Boxer Giant': 2, 'Bomber': 4, 'Power P.E.K.K.A': 12,
    'Cannon Cart': 6, 'Drop Ship': 10, 'Baby Dragon': 4, 'Night Witch': 8,
    'Hog Glider': 14, 'Electrofire Wizard': 16, 'Battle Copter': 14,
}


def add_item(name, cat, lv_raw, res_default, cost_key, time_key, is_bh=False, keep_lv1=False, shift=False):
    """shift=True 用于夜世界兵种 / 英雄：ClashKing 里 upgrade_cost / upgrade_time 是
    “从本级升到下一级”的花费与用时（最后一级为 0），要错位一格记到下一级身上。
    建筑 / 陷阱的 build_cost / build_time 本身就是“升到本级”，不错位。"""
    recs = []
    off = LV_OFF.get(name, 0)
    for i, L in enumerate(lv_raw):
        lv = L['level'] + off
        if shift:
            src = lv_raw[i - 1] if i >= 1 else None
            c = src.get(cost_key) if src else None
            t = src.get(time_key) if src else None
        else:
            c = L.get(cost_key)
            t = L.get(time_key)
        cost = c if (isinstance(c, (int, float)) and c > 0) else None
        tm = (t / 60) if (isinstance(t, (int, float)) and t > 0) else None
        if i == 0 and cost is None and tm is None and not keep_lv1:
            continue                      # 初始等级（免费）不当作升级项
        th = L.get('required_townhall')
        if is_bh:
            th = L['level'] - 1
        elif th is None:
            th = UNLOCK_FIRST.get(norm(name))
        elif th <= 1 and UNLOCK_FIRST.get(norm(name), th) > 1:
            th = UNLOCK_FIRST[norm(name)]
        if th is None:
            continue
        rec = {'lv': lv, 'th': th, 'cost': cost, 'time': tm, 'res': res_default}
        rec.update(FIX.get((name, lv), {}))
        for k, short in NUM.items():
            v = L.get(k)
            if v is None:
                continue
            if v == 0 and short in ('dps', 'dmg', 'heal', 'dur', 'rad', 'shield'):
                continue
            if isinstance(v, dict):
                continue
            rec[short] = v
        recs.append(rec)
    if not recs:
        print('  跳过（无升级项）', name)
        return
    s = {}
    for k in STATIC:
        v = None
        for L in reversed(lv_raw):
            if L.get(k) not in (None, '', False):
                v = L.get(k)
                break
        if v is None:
            v = next((x.get(k) for x in (lv_raw[0],) if x.get(k) not in (None, '', False)), None)
        # 少数静态字段在条目顶层
        if v is None and not isinstance(lv_raw, dict):
            pass
        if v is None:
            v = ITEM_CUR.get(k)
        if v is None or v == '':
            continue
        if k == 'housing_space' and v == 0:
            continue
        if k in ('is_flying', 'is_air_targeting', 'is_ground_targeting') and v is False:
            continue
        s[k] = v
    icons = {lv: rec for lv, rec in (CACHE_D.get(name) or {}).items() if lv != '__res__'}
    items.append({'en': name, 'cn': CN.get(name, name), 'cat': cat, 'id': None,
                  'levels': recs, 'count': {}, 'icons': icons, 's': s})


items = []
ITEM_CUR = {}
for b in B:
    if b.get('village') != 'builderBase':
        continue
    ITEM_CUR = b
    t = b.get('type')
    nm = b['name']
    if nm in ('Battle Machine', 'Battle Copter'):
        continue                          # 英雄单独在 heroes 里处理
    if nm in ('Builder Hall', "O.T.T.O's Outpost"):
        cat = '大本营'
    elif nm in ('B.O.B Control', "B.O.T.O’s Shack"):
        cat = '其他'
    elif t == 'Defense':
        cat = '防御'
    elif t == 'Wall':
        cat = '城墙'
    elif t == 'Resource':
        cat = '资源'
    elif t == 'Army':
        cat = '军队'
    else:
        cat = '其他'
    add_item(nm, cat, b['levels'], RES.get(b.get('upgrade_resource'), '金币'),
             'build_cost', 'build_time', is_bh=(nm == 'Builder Hall'), keep_lv1=(nm == 'Army Camp'))

for b in TR:
    if b.get('village') != 'builderBase':
        continue
    ITEM_CUR = b
    add_item(b['name'], '陷阱', b['levels'], RES.get(b.get('upgrade_resource'), '金币'), 'build_cost', 'build_time')

for b in U:
    if b.get('village') != 'builderBase':
        continue
    ITEM_CUR = b
    add_item(b['name'], '兵种', b['levels'], '圣水', 'upgrade_cost', 'upgrade_time', keep_lv1=True, shift=True)

for b in H:
    if b.get('village') != 'builderBase':
        continue
    ITEM_CUR = b
    add_item(b['name'], '英雄', b['levels'], '圣水', 'upgrade_cost', 'upgrade_time', keep_lv1=True, shift=True)
ITEM_CUR = {}

# 数量、id
ID2 = {b['name']: b.get('_id') for b in B + TR + U + H if b.get('village') == 'builderBase'}
idmap = {str(v): k for k, v in ID2.items() if v}
for it in items:
    it['id'] = ID2.get(it['en'])
    if it['cat'] in ('大本营', '防御', '陷阱', '资源', '军队', '城墙', '其他'):
        if it['en'] == 'Builder Hall':
            it['count'] = {str(b): 1 for b in range(1,11)}
        elif it['en'] == "O.T.T.O's Outpost":
            it['count'] = {str(b): 1 for b in range(6,11)}
        else:
            it['count'] = count_map(it['en'])
    else:
        it['count'] = {}

res = {}
for k in ('gold', 'elixir'):
    if (CACHE_D.get('__res__', {}).get(k) or {}).get('b'):
        res[k] = CACHE_D['__res__'][k]

out = {
    'meta': {'bh_min': 1, 'bh_max': 10, 'built': '2026-12-01'},
    'items': items,
    'idmap': idmap,
    'res': res,
}
json.dump(out, open(P('bb_data.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

from collections import Counter
print('夜世界条目', len(items), dict(Counter(it['cat'] for it in items)))
print('等级数', sum(len(it['levels']) for it in items), '图片数', sum(len(it['icons']) for it in items) + len(res))
print('idmap', len(idmap), 'Army Camp id', ID2.get('Army Camp'))
print('缺中文', [it['en'] for it in items if it['cn'] == it['en']])
print('缺图标', [it['en'] for it in items if not it['icons']])
print('大小 %.2f MB' % (os.path.getsize(P('bb_data.json')) / 1048576))
for it in items:
    if it['en'] in ('Builder Hall', 'Cannon', 'Raged Barbarian', 'Battle Machine', "O.T.T.O's Outpost", 'B.O.B Control', 'Reinforcement Camp'):
        print(' ', it['cn'], it['cat'], 'count', it['count'], 'lv', len(it['levels']),
              it['levels'][0], it['levels'][-1])
