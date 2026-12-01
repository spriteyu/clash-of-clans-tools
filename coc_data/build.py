exec(open('core.py').read())
import json

r=table_for('Laboratory')
h,hr,rows=r
th_i=idx_of=lambda h,*k: None
LAB2TH={}
for row in rows:
    l=num(row[0]); t=num(row[len(row)-1])
    if l and t: LAB2TH[l]=t
print('LAB2TH',LAB2TH)

ITEMS = [
 ('加农炮','Cannon','防御','Cannon/Home Village','金币'),
 ('箭塔','Archer Tower','防御','Archer Tower/Home Village','金币'),
 ('迫击炮','Mortar','防御','Mortar','金币'),
 ('防空火箭','Air Defense','防御','Air Defense/Home Village','金币'),
 ('法师塔','Wizard Tower','防御','Wizard Tower','金币'),
 ('空气炮','Air Sweeper','防御','Air Sweeper','金币'),
 ('隐形特斯拉','Hidden Tesla','防御','Hidden Tesla/Home Village','金币'),
 ('炸弹塔','Bomb Tower','防御','Bomb Tower/Home Village','金币'),
 ('X连弩','X-Bow','防御','X-Bow/Home Village','金币'),
 ('地狱之塔','Inferno Tower','防御','Inferno Tower/Home Village','金币'),
 ('天鹰火炮','Eagle Artillery','防御','Eagle Artillery','金币'),
 ('炸弹','Bomb','陷阱','Bomb','金币'),
 ('弹簧陷阱','Spring Trap','陷阱','Spring Trap/Home Village','金币'),
 ('空中炸弹','Air Bomb','陷阱','Air Bomb','金币'),
 ('巨型炸弹','Giant Bomb','陷阱','Giant Bomb','金币'),
 ('搜空地雷','Seeking Air Mine','陷阱','Seeking Air Mine','金币'),
 ('骷髅陷阱','Skeleton Trap','陷阱','Skeleton Trap','金币'),
 ('飓风陷阱','Tornado Trap','陷阱','Tornado Trap','金币'),
 ('金矿','Gold Mine','资源','Gold Mine/Home Village','圣水'),
 ('圣水收集器','Elixir Collector','资源','Elixir Collector/Home Village','圣水'),
 ('金币库','Gold Storage','资源','Gold Storage/Home Village','圣水'),
 ('圣水库','Elixir Storage','资源','Elixir Storage/Home Village','圣水'),
 ('暗黑重油钻井','Dark Elixir Drill','资源','Dark Elixir Drill','圣水'),
 ('暗黑重油储存罐','Dark Elixir Storage','资源','Dark Elixir Storage','圣水'),
 ('兵营','Barracks','军队','Barracks','圣水'),
 ('暗黑兵营','Dark Barracks','军队','Dark Barracks','圣水'),
 ('训练营','Army Camp','军队','Army Camp/Home Village','圣水'),
 ('实验室','Laboratory','军队','Laboratory','圣水'),
 ('法术工厂','Spell Factory','军队','Spell Factory','圣水'),
 ('暗黑法术工厂','Dark Spell Factory','军队','Dark Spell Factory','圣水'),
 ('部落城堡','Clan Castle','军队','Clan Castle','金币'),
 ('大本营','Town Hall','大本营','Town Hall','金币'),
 ('野蛮人之王','Barbarian King','英雄','Barbarian King','暗重油'),
 ('弓箭女皇','Archer Queen','英雄','Archer Queen','暗重油'),
 ('大守护者','Grand Warden','英雄','Grand Warden','圣水'),
 ('野蛮人','Barbarian','兵种','Barbarian/Home Village','圣水'),
 ('弓箭手','Archer','兵种','Archer','圣水'),
 ('巨人','Giant','兵种','Giant','圣水'),
 ('哥布林','Goblin','兵种','Goblin','圣水'),
 ('炸弹人','Wall Breaker','兵种','Wall Breaker','圣水'),
 ('气球','Balloon','兵种','Balloon','圣水'),
 ('法师','Wizard','兵种','Wizard','圣水'),
 ('治疗天使','Healer','兵种','Healer','圣水'),
 ('飞龙','Dragon','兵种','Dragon','圣水'),
 ('皮卡超人','P.E.K.K.A','兵种','P.E.K.K.A','圣水'),
 ('飞龙宝宝','Baby Dragon','兵种','Baby Dragon/Home Village','圣水'),
 ('掘地矿工','Miner','兵种','Miner','圣水'),
 ('雷电飞龙','Electro Dragon','兵种','Electro Dragon','圣水'),
 ('亡灵','Minion','兵种','Minion','暗重油'),
 ('野猪骑士','Hog Rider','兵种','Hog Rider','暗重油'),
 ('女武神','Valkyrie','兵种','Valkyrie','暗重油'),
 ('戈仑石人','Golem','兵种','Golem','暗重油'),
 ('女巫','Witch','兵种','Witch','暗重油'),
 ('熔岩猎犬','Lava Hound','兵种','Lava Hound','暗重油'),
 ('滚木巨石手','Bowler','兵种','Bowler','暗重油'),
 ('冰人','Ice Golem','兵种','Ice Golem','暗重油'),
 ('闪电法术','Lightning Spell','法术','Lightning Spell/Home Village','圣水'),
 ('治疗法术','Healing Spell','法术','Healing Spell/Home Village','圣水'),
 ('狂暴法术','Rage Spell','法术','Rage Spell/Home Village','圣水'),
 ('跳跃法术','Jump Spell','法术','Jump Spell/Home Village','圣水'),
 ('冰冻法术','Freeze Spell','法术','Freeze Spell','圣水'),
 ('克隆法术','Clone Spell','法术','Clone Spell','圣水'),
 ('毒药法术','Poison Spell','法术','Poison Spell','暗重油'),
 ('地震法术','Earthquake Spell','法术','Earthquake Spell','暗重油'),
 ('急速法术','Haste Spell','法术','Haste Spell','暗重油'),
 ('骷髅法术','Skeleton Spell','法术','Skeleton Spell','暗重油'),
 ('蝙蝠法术','Bat Spell','法术','Bat Spell','暗重油'),
]

def resolve_cols(h, kind):
    if kind=='building':
        ci=pick_col(h,['Build Cost','Cost'],('boost','gear up'))
        ti=pick_col(h,['Build Time','Time'],('freeze','to fill'))
    elif kind=='troop':
        ci=pick_col(h,['Research Cost','Cost'],('boost',))
        ti=pick_col(h,['Research Time','Time'],('freeze','to fill'))
    else:
        ci=pick_col(h,['Upgrade Cost','Build Cost','Cost'],('boost','gear up'))
        ti=pick_col(h,['Upgrade Time','Build Time','Time'],('freeze','to fill'))
    return ci,ti

out=[]
for cn,en,cat,pg,defres in ITEMS:
    r=table_for(pg)
    if not r: print('MISS',en); continue
    h,hr,rows=r
    kind='hero' if cat=='英雄' else ('troop' if cat in ('兵种','法术') else 'building')
    ci,ti=resolve_cols(h,kind)
    thi=pick_col(h,['Town Hall Level Required','Town Hall Required'])
    labi=pick_col(h,['Laboratory Level Required','Laboratory'])
    # shift detection
    best=(0,-9e9)
    for sh in (-2,-1,0,1,2):
        sc=0
        for row in rows:
            if ti+sh < len(row) and mins(row[ti+sh]) is not None:
                c=num(row[ci+sh]) if 0<=ci+sh<len(row) else None
                if c is not None and c>=100: sc+=1
        sc2=sc-0.4*abs(sh)
        if sc2>best[1]+1e-9 or (abs(sc2-best[1])<1e-9 and abs(sh)<abs(best[0])):
            best=(sh,sc2); score=sc
    sh=best[0]
    levels=[]
    for row in rows:
        lv=num(row[0])
        if lv is None: continue
        def g(i):
            j=i+sh
            return row[j] if 0<=j<len(row) else ''
        cost=num(g(ci)); tm=mins(g(ti))
        if thi is not None: th=num(g(thi))
        elif pg=='Town Hall': th=lv
        elif labi is not None:
            lab=num(g(labi)); th=LAB2TH.get(lab) if lab else None
        else: th=None
        levels.append({'lv':lv,'cost':cost,'time':tm,'th':th,'res':defres,'reshdr':res_of(hr,ci,defres)})
    out.append({'cn':cn,'en':en,'cat':cat,'page':pg,'levels':levels,
                'shift':sh,'tscore':score,'nrows':len(rows)})
json.dump(out,open('items.json','w'),ensure_ascii=False,indent=1)
print('items',len(out))
for it in out:
    if it['tscore']<len(it['levels'])*0.6:
        print('LOWPARSE',it['en'],it['tscore'],len(it['levels']),it['shift'])
