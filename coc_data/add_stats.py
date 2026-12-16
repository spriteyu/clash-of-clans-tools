# -*- coding: utf-8 -*-
"""从 ClashKing 静态数据提取逐级属性（生命/秒伤/伤害/持续时间…）写入 stats.json"""
import json, os

SRC_DIR = os.path.dirname(os.path.abspath(__file__))
def P(f): return os.path.join(SRC_DIR, f)

FILES = ['buildings', 'troops', 'heroes', 'pets', 'spells', 'traps', 'equipment']

# 逐级数值字段 -> 短键
NUM = {
    'hitpoints': 'hp',
    'dps': 'dps',
    'damage': 'dmg',
    'duration': 'dur',
    'radius': 'rad',
    'heal_on_activation': 'heal',
    'heal': 'heal',
    'shield_hitpoints': 'shield',
    'deployment_time': 'deploy',
}

# 条目级静态属性（不随等级变）
STATIC = ['housing_space', 'movement_speed', 'attack_speed', 'attack_range',
          'is_flying', 'is_air_targeting', 'is_ground_targeting', 'warden_weight',
          'width', 'type', 'rarity', 'hero', 'production_building', 'superchargeable']

out = {}
for f in FILES:
    data = json.load(open(P(f'sd_{f}.json'), encoding='utf-8'))['items']
    for it in data:
        if str(it.get('village', 'home')).lower() not in ('home', 'none', ''):
            continue
        name = it.get('name')
        if not name:
            continue
        rec = out.setdefault(name, {'s': {}, 'lv': {}})
        for k in STATIC:
            v = it.get(k)
            if v is None or v == '':
                continue
            if k == 'housing_space' and v == 0:
                continue
            if k in ('is_flying', 'is_air_targeting', 'is_ground_targeting') and v is False:
                continue
            rec['s'][k] = v
        for L in it.get('levels') or []:
            n = L.get('level')
            if not n:
                continue
            vals = {}
            for k, short in NUM.items():
                v = L.get(k)
                if v is None:
                    continue
                if v == 0 and short in ('dps', 'dmg', 'heal', 'dur', 'rad', 'shield'):
                    continue
                vals[short] = v
            if vals:
                rec['lv'][str(n)] = vals

json.dump(out, open(P('stats.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
n_s = sum(1 for v in out.values() if v['s'])
n_l = sum(len(v['lv']) for v in out.values())
print('条目', len(out), '含静态属性', n_s, '含逐级属性', n_l)
