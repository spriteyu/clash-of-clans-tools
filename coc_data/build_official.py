# -*- coding: utf-8 -*-
"""用 ClashKing 官方静态数据重建全量数据（TH8-TH19）"""
import json, re, os

def load(f):
    return json.load(open('coc_data/sd_%s.json' % f, encoding='utf-8'))['items']

B, T, H, P, S, TR, E = (load(x) for x in ('buildings', 'troops', 'heroes', 'pets', 'spells', 'traps', 'equipment'))
APLAN = json.load(open('coc_data/assets_plan.json', encoding='utf-8'))['plan']
AMIN = json.load(open('coc_data/assets_min.json', encoding='utf-8'))

RES = {'Gold': '金币', 'Elixir': '圣水', 'DarkElixir': '暗重油', 'Dark Elixir': '暗重油'}
RESN = {'gold': '金币', 'elixir': '圣水', 'dark_elixir': '暗重油'}

# ---------- 各 TH 数量：从大本营 unlocks 累计 ----------
THB = next(b for b in B if b['name'] == 'Town Hall')
UNLOCK = {}
for L in THB['levels']:
    th = L['level']          # 大本营等级号本身（其 required_townhall = 上一本）
    for u in (L.get('unlocks') or []):
        UNLOCK.setdefault(u['name'], {})[th] = u.get('quantity', 1)

def count_at(name, th):
    d = UNLOCK.get(name) or {}
    return sum(q for t, q in d.items() if t is not None and t <= th) or None

# 建筑等级 -> 所需大本营（用于补法术的解锁大本营：ClashKing 法术逐级 required_townhall
# 只对应 required_lab_level，没算解锁法术所需的法术工厂 / 暗黑法术工厂等级）
def building_th(name, lv):
    for b in B:
        if b.get('name') == name and str(b.get('village', 'home')) == 'home':
            for L in b['levels']:
                if L['level'] == lv:
                    return L.get('required_townhall')
    return None

# ---------- 中文名 ----------
CN = {
 # 建筑
 'Town Hall':'大本营','Cannon':'加农炮','Archer Tower':'箭塔','Mortar':'迫击炮','Air Defense':'防空火箭',
 'Wizard Tower':'法师塔','Air Sweeper':'空气炮','Hidden Tesla':'隐形特斯拉','Bomb Tower':'炸弹塔',
 'X-Bow':'X连弩','Inferno Tower':'地狱之塔','Eagle Artillery':'天鹰火炮','Scattershot':'投石炮',
 'Spell Tower':'法术塔','Monolith':'巨石碑','Multi-Archer Tower':'多重箭塔','Ricochet Cannon':'弹射加农炮',
 'Multi-Gear Tower':'多重齿轮塔','Firespitter':'烈焰喷射器','Revenge Tower':'复仇之塔',
 'Super Wizard Tower':'超级法师塔','Spiky Tower':'尖刺塔','Firecracker Tower':'爆竹塔',
 'Gold Mine':'金矿','Elixir Collector':'圣水收集器','Gold Storage':'金币库','Elixir Storage':'圣水库',
 'Dark Elixir Drill':'暗黑重油钻井','Dark Elixir Storage':'暗黑重油储存罐','Clan Castle':'部落城堡',
 'Barracks':'兵营','Dark Barracks':'暗黑兵营','Squad Barracks':'小队兵营','Army Camp':'训练营',
 'Laboratory':'实验室','Spell Factory':'法术工厂','Dark Spell Factory':'暗黑法术工厂','Hero Hall':'英雄大厅',
 'Workshop':'攻城机器工坊','Pet House':'宠物屋','Blacksmith':'铁匠铺',"Builder's Hut":'建筑工人小屋',
 'Crafting Station':'制作台','Guardian Shrine':'守护者神龛','Helper Hut':'助手小屋','Wall':'城墙',
 # 陷阱
 'Bomb':'炸弹','Spring Trap':'弹簧陷阱','Air Bomb':'空中炸弹','Giant Bomb':'巨型炸弹',
 'Seeking Air Mine':'搜空地雷','Skeleton Trap':'骷髅陷阱','Tornado Trap':'飓风陷阱','Giga Bomb':'超级炸弹',
 # 英雄
 'Barbarian King':'野蛮人之王','Archer Queen':'弓箭女皇','Grand Warden':'大守护者',
 'Royal Champion':'皇家冠军','Minion Prince':'亡灵王子','Dragon Duke':'龙公爵',
 # 宠物
 'L.A.S.S.I':'莱西','Electro Owl':'电猫头鹰','Mighty Yak':'蛮力牦牛','Unicorn':'独角兽','Frosty':'冰霜',
 'Diggy':'迪吉','Poison Lizard':'毒蜥蜴','Phoenix':'凤凰','Spirit Fox':'灵狐','Angry Jelly':'愤怒果冻',
 'Sneezy':'喷嚏','Greedy Raven':'贪婪乌鸦',
 # 兵种
 'Barbarian':'野蛮人','Archer':'弓箭手','Goblin':'哥布林','Giant':'巨人','Wall Breaker':'炸弹人',
 'Balloon':'气球','Wizard':'法师','Healer':'治疗天使','Dragon':'飞龙','P.E.K.K.A':'皮卡超人',
 'Baby Dragon':'飞龙宝宝','Miner':'掘地矿工','Yeti':'雪怪','Dragon Rider':'飞龙骑士',
 'Electro Dragon':'雷电飞龙','Electro Titan':'电火泰坦','Root Rider':'根蔓骑士','Thrower':'投掷手',
 'Meteor Golem':'陨石石人','Minion':'亡灵','Hog Rider':'野猪骑士','Valkyrie':'女武神','Golem':'戈仑石人',
 'Witch':'女巫','Lava Hound':'熔岩猎犬','Bowler':'滚木巨石手','Ice Golem':'冰人','Headhunter':'猎头者',
 'Apprentice Warden':'学徒守护者','Druid':'德鲁伊','Furnace':'熔炉','Ruin Witch':'毁灭女巫',
 # 攻城器械
 'Wall Wrecker':'破墙战车','Battle Blimp':'战斗飞艇','Stone Slammer':'巨石冲撞机','Siege Barracks':'攻城兵营',
 'Log Launcher':'滚木发射器','Flame Flinger':'烈焰投掷器','Battle Drill':'战斗钻地机',
 'Troop Launcher':'部队发射器','Sky Wagon':'天空货车',
 # 小队
 'Barch Squad':'弓蛮小队','Giant Wizard Squad':'巨法小队','Wall Breaker Squad':'炸弹小队',
 'Minion Squad':'亡灵小队','Balloon Squad':'气球小队','Golem Witch Squad':'石子女巫小队',
 'Hog Rider Squad':'野猪小队','Miner Squad':'矿工小队','Healer Squad':'天使小队',
 'P.E.K.K.A Titan Squad':'皮卡泰坦小队','Dragons Squad':'飞龙小队','Baby Dragon Squad':'幼龙小队',
 # 法术
 'Lightning Spell':'闪电法术','Healing Spell':'治疗法术','Rage Spell':'狂暴法术','Jump Spell':'跳跃法术',
 'Freeze Spell':'冰冻法术','Clone Spell':'克隆法术','Invisibility Spell':'隐形法术','Recall Spell':'召回法术',
 'Revive Spell':'复活法术','Overgrowth Spell':'疯长法术','Ice Block Spell':'冰块法术',
 'Poison Spell':'毒药法术','Earthquake Spell':'地震法术','Haste Spell':'急速法术',
 'Skeleton Spell':'骷髅法术','Bat Spell':'蝙蝠法术',
 'Totem Spell':'图腾法术','Angry Spell':'愤怒法术','Heroic Spell':'英勇法术',
 # 英雄装备
 'Action Figure':'动作人偶','Archer Puppet':'弓箭手木偶','Barbarian Puppet':'野蛮人木偶',
 'Dark Crown':'暗黑王冠','Dark Orb':'暗黑宝珠','Earthquake Boots':'地震战靴','Electro Boots':'电击战靴',
 'Electro Fangs':'电光獠牙','Eternal Tome':'永恒典籍','Fire Heart':'火焰之心','Fireball':'火球',
 'Flame Blower':'烈焰吹管','Frost Flake':'霜花','Frozen Arrow':'冰封之箭','Giant Arrow':'巨箭',
 'Giant Gauntlet':'巨人拳套','Haste Vial':'急速药瓶','Healer Puppet':'天使木偶','Healing Tome':'治疗典籍',
 'Henchmen Puppet':'喽啰木偶','Heroic Torch':'英雄火炬','Hog Rider Puppet':'野猪木偶',
 'Invisibility Vial':'隐形药瓶','Lavaloon Puppet':'熔岩气球木偶','Life Gem':'生命宝石',
 'Magic Mirror':'魔法镜像','Metal Pants':'金属护腿','Meteor Staff':'陨石法杖','Monolith Arrow':'巨石之箭',
 'Noble Iron':'高贵之铁','Portal Pendant':'传送吊坠','Rage Gem':'狂暴宝石','Rage Vial':'狂暴药瓶',
 'Revenge Deck':'复仇牌组','Rocket Backpack':'火箭背包','Rocket Spear':'火箭长矛','Royal Gem':'皇家宝石',
 'Seeking Shield':'追踪盾','Snake Bracelet':'蛇之手镯','Spiky Ball':'尖刺球','Stick Horse':'木马',
 'Stun Blaster':'眩晕冲击','Vampstache':'吸血胡须',
}


# ---------- 图标索引 ----------
SLUG2EN = {}
for en, v in APLAN.items():
    if v.get('slug'): SLUG2EN.setdefault(v['slug'], en)

def slugify(n):
    s = n.lower().replace("'", '').replace('.', '').replace(' ', '_')
    return s

def icons_for(name):
    s = slugify(name)
    for cand in (s, s.replace('_', '-'), s.replace('_', '')):
        if cand in SLUG2EN:
            en = SLUG2EN[cand]
            return AMIN['items'].get(en, {})
    return {}

# ---------- 组装 ----------
items = []
# 源数据勘误（'en', 等级）→ 覆盖字段
# 野蛮人：ClashKing 的 level 1 upgrade_time 为 0（应为 30 分钟，错位后落在 2 级上）。
# 依据 Fandom Wiki「Barbarian」：Lv2 研究 10,000 圣水 / 30m。
FIX = {('Barbarian', 2): {'time': 30}}
def add(name, cat, levels, res_default, lvkey_cost, lvkey_time, tdiv=60, _id=None, th_floor=None, upgrade=False):
    """upgrade=True 用于兵种/法术/英雄/宠物/英雄装备：ClashKing 里这些条目的
    upgrade_cost / upgrade_time 表示“从本级升到下一级”的花费与用时（最后一级为 0），
    所以要错位一格：记录到下一级身上，并把源数据里花费为 0 的最后一级保留下来。
    建筑 / 陷阱的 build_cost / build_time 本身就是“升到本级”，不需要错位。
    th（required_townhall）始终是“本级所需大本营”，不错位。"""
    lv = []
    for i, L in enumerate(levels):
        if upgrade:
            src = levels[i - 1] if i >= 1 else None
            c = src.get(lvkey_cost) if src else None
            t = src.get(lvkey_time) if src else None
        else:
            c = L.get(lvkey_cost)
            t = L.get(lvkey_time)
        ore = None
        if isinstance(c, dict):
            ore = {k: v for k, v in c.items() if v}
            c = sum(v for v in c.values() if v)
        th = L.get('required_townhall')
        if th is None:
            d = UNLOCK.get(name) or {}
            th = min(d) if d else None
        if th_floor: th = max(th or 0, th_floor)
        # 城墙 Lv1 免费放置（build_cost=0, build_time=0），必须保留以支持「从未建造 Lv0 → LvN」计算
        if not c and not t and not upgrade and name != 'Wall': continue
        rec = {'lv': L['level'], 'th': th, 'cost': c or None,
               'time': (t / tdiv) if t else None, 'res': res_default}
        alt = L.get('alt_upgrade_resource')
        if alt: rec['altRes'] = RES.get(alt, alt)
        if ore: rec['ore'] = ore
        rec.update(FIX.get((name, L['level']), {}))
        lv.append(rec)
    if not lv: return
    # 超级兵种 / 节日限定法术等没有研究费用和时间的条目：不是可升级项，跳过
    if upgrade and not any(r['cost'] or r['time'] for r in lv): return
    items.append({'en': name, 'cn': CN.get(name, name), 'cat': cat, 'levels': lv,
                  'id': _id, 'icons': icons_for(name)})

for b in B:
    if str(b.get('village')) != 'home': continue
    t = b['type']
    if t == 'Town Hall': cat = '大本营'
    elif t == 'Wall': cat = '城墙'
    elif t == 'Defense': cat = '防御'
    elif t == 'Resource': cat = '资源'
    elif t == 'Army': cat = '军队'
    else: cat = '其他'
    if b['name'] in ("B.O.B's Hut",): continue
    add(b['name'], cat, b['levels'], RES.get(b.get('upgrade_resource'), '金币'), 'build_cost', 'build_time', _id=b.get('_id'))

for b in TR:
    if str(b.get('village')) != 'home': continue
    add(b['name'], '陷阱', b['levels'], '金币', 'build_cost', 'build_time', _id=b.get('_id'))

for b in H:
    if str(b.get('village')) != 'home': continue
    add(b['name'], '英雄', b['levels'], '暗重油' if 'Dark' in str(b.get('upgrade_resource')) else '圣水',
        'upgrade_cost', 'upgrade_time', _id=b.get('_id'), upgrade=True)

for b in P:
    add(b['name'], '宠物', b['levels'], '暗重油', 'upgrade_cost', 'upgrade_time', _id=b.get('_id'), upgrade=True)

for b in S:
    dk = 'Dark' in str(b.get('upgrade_resource'))
    floor = building_th(b.get('production_building'), b.get('production_building_level'))
    add(b['name'], '暗黑法术' if dk else '法术', b['levels'], '暗重油' if dk else '圣水',
        'upgrade_cost', 'upgrade_time', _id=b.get('_id'), th_floor=floor, upgrade=True)

for b in T:
    if str(b.get('village')) != 'home': continue
    pb = b.get('production_building')
    dark = 'Dark' in str(b.get('upgrade_resource'))
    if pb == 'Workshop': cat = '攻城器械'
    elif pb == 'Squad Barracks': continue
    elif dark: cat = '暗黑兵种'
    else: cat = '兵种'
    add(b['name'], cat, b['levels'], '暗重油' if dark else '圣水', 'upgrade_cost', 'upgrade_time', _id=b.get('_id'), upgrade=True)

for b in E:
    add(b['name'], '英雄装备', b['levels'], '矿石', 'upgrade_cost', 'upgrade_time', _id=b.get('_id'), upgrade=True)

# 源数据尚未收录的等级：2026-12-08 更新新增 11 级铁匠铺（Fandom Wiki：31,000,000 圣水 / 15d 12h / TH18）
EXTRA = {
    'Blacksmith': [{'lv': 11, 'th': 18, 'cost': 31000000, 'time': 15.5 * 1440, 'res': '圣水'}],
}
for it in items:
    for rec in EXTRA.get(it['en'], []):
        if not any(r['lv'] == rec['lv'] for r in it['levels']):
            it['levels'].append(rec)
            it['levels'].sort(key=lambda r: r['lv'])

# ---------- 城墙图标 ----------
for it in items:
    if it['en'] == 'Wall':
        it['icons'] = AMIN['items'].get('__wall__', {})

# ---------- 数量 ----------
for it in items:
    if it['en'] == 'Town Hall':
        it['count'] = {str(th): 1 for th in range(8, 20)}
    elif it['cat'] in ('大本营', '防御', '陷阱', '资源', '军队', '城墙', '其他'):
        it['count'] = {str(th): count_at(it['en'], th) for th in range(8, 20)}
    else:
        it['count'] = {}

# ---------- 城墙 ----------
WALL = None
for it in items:
    if it['en'] == 'Wall':
        WALL = it
        break

# 城墙数量以 Wiki {NumberAvailable} 模板为准（官方 unlocks 缺 TH8 的一次 +25，且不含基础值）
wc = {2:25,3:50,4:75,5:100,6:125,7:175,8:225,9:250,10:275,11:300,12:300,13:300,
      14:325,15:325,16:325,17:325,18:325,19:350}
for it in items:
    if it['en'] == 'Wall':
        it['count'] = {str(t): v for t, v in wc.items()}

json.dump({'items': items, 'wallcount': wc}, open('coc_data/final_all.json', 'w'), ensure_ascii=False)
print('条目', len(items))
from collections import Counter
print(Counter(it['cat'] for it in items))
print('城墙数', wc)
bad = [(it['cn'], it['en']) for it in items if it['cn'] == it['en']]
print('缺中文', len(bad), bad[:20])
noic = [it['cn'] for it in items if not it['icons']]
print('缺图标', len(noic), noic[:15])
