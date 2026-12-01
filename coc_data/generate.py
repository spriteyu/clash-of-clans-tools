exec(open('xlsxw.py').read())
import json
D=json.load(open('final.json'))
detail=D['detail']; wall=D['wall']; wc={int(k):v for k,v in D['wallcount'].items()}

def fmt(m):
    if not m: return '—'
    m=int(round(m)); d,rem=divmod(m,1440); hh,mm=divmod(rem,60)
    s=''
    if d: s+=f'{d}天'
    if hh: s+=f'{hh}小时'
    if mm and not d: s+=f'{mm}分'
    return s or '0分'

ORDER=['防御','陷阱','资源','军队','英雄','兵种','法术','大本营']
CATNAME={'防御':'防御建筑','陷阱':'陷阱','资源':'资源建筑','军队':'军事建筑','英雄':'英雄','兵种':'兵种','法术':'法术','大本营':'大本营'}

by_cat={}
for d in detail: by_cat.setdefault(d['cat'],[]).append(d)

def sortkey(d):
    import re
    order={v:i for i,v in enumerate(['加农炮','箭塔','迫击炮','防空火箭','法师塔','空气炮','隐形特斯拉','炸弹塔','X连弩','地狱之塔','天鹰火炮',
      '炸弹','弹簧陷阱','空中炸弹','巨型炸弹','搜空地雷','骷髅陷阱','飓风陷阱',
      '金矿','圣水收集器','金币库','圣水库','暗黑重油钻井','暗黑重油储存罐',
      '兵营','暗黑兵营','军营','实验室','法术工厂','暗黑法术工厂','部落城堡',
      '野蛮人之王','弓箭女皇','大守护者',
      '野蛮人','弓箭手','巨人','哥布林','炸弹人','气球','法师','天使','飞龙','皮卡超人','飞龙宝宝','矿工','雷电飞龙','亡灵','野猪骑士','女武神','戈仑石人','女巫','熔岩猎犬','巨石投手','冰人',
      '闪电法术','治疗法术','狂暴法术','跳跃法术','冰冻法术','克隆法术','毒药法术','地震法术','急速法术','骷髅法术','蝙蝠法术','大本营'])}
    return (order.get(d['cn'],99), d['lv'])

HDR=['名称','英文名','等级','需要大本营','资源','单次费用(万)','升级时间','时间(小时)','该本可建数量','费用小计(万)','时间小计(小时)']

sheets=[]
info=Sheet('说明',[16,104]); info.freeze=0
info.add([('部落冲突（国际服）TH8 初期 → TH11 全满 升级数据表',2)])
info.add([('',2)])
rows=[
 ('数据版本','2026 年 12 月，国际服现行版本（含 2025–2026 各次平衡性/费用调整）'),
 ('覆盖范围','8 级大本营初期（7 本科技、防御全满后升 8 本）一直到 11 级大本营全部科技、建筑、防御、英雄、城墙升满'),
 ('数据来源','Clash of Clans 官方社区 Wiki（clashofclans.fandom.com）同步游戏数据；与 Clash.Ninja 独立统计交叉校验（TH8 实验室总时长 16.0 天、双王暗重油 191.5K 完全一致）'),
 ('费用口径','表中“单次费用”= 升到该等级的费用，不是累计值；资源分金币 / 圣水 / 暗黑重油'),
 ('单位','所有费用统一以“万”为单位（1327 即 1327 万）；不足 1 万的保留两位小数，如 0.25 表示 2500'),
 ('时间口径','表中时间为“1 个建筑工人 / 1 条实验室队列 / 1 个英雄”的升级时间，不含黄金令牌、建筑药水、建筑大师小屋加速'),
 ('多建筑','防御、陷阱、资源、军事建筑存在多个同类建筑（例如 TH11 有 7 座加农炮），满本合计请乘以“该本可建数量”，见「按本汇总」的“含数量”列'),
 ('兵种/法术','兵种与法术的解锁门槛是实验室等级，本表已按“实验室等级 → 所需大本营”折算成大本营等级；实验室与暗黑法术工厂的等级上限决定科技上限'),
 ('英雄','野蛮人之王、弓箭女皇消耗暗黑重油；大守护者消耗圣水。英雄在英雄殿堂升级，不占建筑工人'),
 ('城墙','城墙无建造时间，只消耗资源；9 级墙起可用圣水替代金币'),
 ('变动提示','Supercell 会不定期下调低本费用与时间（尤其是每年大版本）。若与游戏内数值有出入，以游戏内显示为准'),
]
for a,b in rows:
    info.add([(a,6),(b,4)])
info.add([('',0)])
info.add([('工作表说明',6)])
for a,b in [('按本汇总','每个大本营阶段的资源 / 时间合计，含“单份”与“按建筑数量”两套口径'),
            ('防御建筑 / 陷阱 / 资源建筑 / 军事建筑','逐等级列出每个建筑在该阶段要升的等级、费用、时间、该本可建数量'),
            ('英雄 / 兵种 / 法术','逐等级列出科技升级费用与实验室时间'),
            ('城墙','每个墙等级的单价，以及满墙所需数量与总金币')]:
    info.add([(a,6),(b,4)])
sheets.append(info)

# summary
s=Sheet('按本汇总',[10,16,16,16,16,14,14,16,16,16,10])
s.add([('阶段',1),('金币(万·单份)',1),('圣水(万·含科技)',1),('暗黑重油(万)',1),('建造时间(天)',1),('实验室时间(天)',1),('英雄时间(天)',1),('金币(万·含建筑数量)',1),('圣水(万·含建筑数量)',1),('满墙金币(万)',1),('满墙数量',1)])
tot=[0]*11
def agg(th,cats,res):
    return sum(x['cost'] or 0 for x in detail if x['th']==th and x['cat'] in cats and x['res']==res)
def tim(th,cats):
    return sum(x['time'] or 0 for x in detail if x['th']==th and x['cat'] in cats)
for th in (8,9,10,11):
    cats=('防御','陷阱','资源','军队','大本营')
    tech=('兵种','法术')
    g=sum((x['cost'] or 0) for x in detail if x['th']==th and x['cat'] in cats and x['res']=='金币')
    e=sum((x['cost'] or 0) for x in detail if x['th']==th and x['cat'] in cats and x['res']=='圣水') \
      +sum((x['cost'] or 0) for x in detail if x['th']==th and x['cat'] in tech and x['res']=='圣水') \
      +sum((x['cost'] or 0) for x in detail if x['th']==th and x['cat']=='英雄' and x['res']=='圣水')
    o=sum((x['cost'] or 0) for x in detail if x['th']==th and x['res']=='暗重油')
    days=tim(th,cats)/1440; lab=tim(th,tech)/1440; hero=tim(th,('英雄',))/1440
    gc=sum((x['cost'] or 0)*(x['count'] or 1) for x in detail if x['th']==th and x['cat'] in cats and x['res']=='金币')
    ec=sum((x['cost'] or 0)*(x['count'] or 1) for x in detail if x['th']==th and x['cat'] in cats and x['res']=='圣水')
    wl=[w for w in wall if w['th']==th]
    wunit=sum((w['gold'] or 0) for w in wl)
    wgold=wunit*wc.get(th,0)
    vals=[f'TH{th}',g,e,o,round(days,1),round(lab,1),round(hero,1),gc,ec,wgold,wc.get(th,0)]
    s.add([(vals[0],5),(round(vals[1]/10000,2),9),(round(vals[2]/10000,2),9),(round(vals[3]/10000,2),9),(vals[4],8),(vals[5],8),(vals[6],8),(round(vals[7]/10000,2),9),(round(vals[8]/10000,2),9),(round(vals[9]/10000,2),9),(vals[10],5)])
    for i in range(1,10): tot[i]+= vals[i] if isinstance(vals[i],(int,float)) else 0
s.add([('合计',5),(round(tot[1]/10000,2),11),(round(tot[2]/10000,2),11),(round(tot[3]/10000,2),11),(round(tot[4],1),7),(round(tot[5],1),7),(round(tot[6],1),7),(round(tot[7]/10000,2),11),(round(tot[8]/10000,2),11),(round(tot[9]/10000,2),11),(tot[10],5)])
s.add([])
s.add([('说明：',6)])
s.add([('1. “单份”指每个建筑只升 1 座的花费；实际满本要把同类建筑都升满，“含建筑数量”已按该本可建造数量折算（兵营按 4 座、暗黑兵营按 2 座计）。',4)])
s.add([('2. 建造时间合计是“1 个工人”的等效天数；有 N 个工人时实际约除以 N（工人之间可并行）。',4)])
s.add([('3. 实验室时间与英雄时间各自独立并行，三者取最大值才是“真正卡住你的那条线”。',4)])
s.add([('4. 城墙不计时间，只烧金币；上表“满墙金币”按 225/250/275/300 块的官方上限估算。',4)])
s.add([('5. 暗黑重油合计见各分表（英雄 + 暗黑兵种 + 暗黑法术）。',4)])
sheets.append(s)

for cat in ORDER:
    if cat not in by_cat: continue
    rows=sorted(by_cat[cat],key=sortkey)
    ws=Sheet(CATNAME[cat],[16,18,6,10,8,14,14,10,12,14,12] if cat not in ('兵种','法术','英雄','大本营') else [16,20,6,10,8,14,14,10,10,14,12])
    ws.add([(h,1) for h in HDR])
    last=None
    for d in rows:
        cnt = d['count'] if d['count'] else 1
        cells=[(d['cn'],4),(d['en'],4),(d['lv'],5),(f"TH{d['th']}",5),(d['res'],5),
               (round(d['cost']/10000,2) if d['cost'] else '—',9 if d['cost'] else 5),
               (fmt(d['time']),5),(d['time'] if d['time'] else None,8),
               (cnt,5),
               (round((d['cost'] or 0)*cnt/10000,2) if d['cost'] else '—',9 if d['cost'] else 5),
               ((d['time'] or 0)*cnt if d['time'] else None,8)]
        ws.add(cells)
    n=len(rows)+1
    ws.filter=f'A1:K{n}'
    sheets.append(ws)

# wall sheet
ws=Sheet('城墙',[10,16,16,16,12,18])
ws.add([('墙等级',1),('金币单价(万)',1),('圣水单价(万)',1),('需要大本营',1),('满墙数量',1),('该等级满墙总价(万)',1)])
for w in wall:
    if w['th'] not in (8,9,10,11): continue
    cnt=wc.get(w['th'],0)
    ws.add([(f"Lv{w['lv']}",5),(round((w['gold'] or 0)/10000,2),9),(round(w['elix']/10000,2) if w['elix'] else '—',9 if w['elix'] else 5),
            (f"TH{w['th']}",5),(cnt,5),(round((w['gold'] or 0)*cnt/10000,2),9)])
ws.filter='A1:F5'
sheets.append(ws)

write_xlsx('D:/WorkBuddy/2026-12-01-14-29-52/部落冲突_TH8-TH11_升级数据表.xlsx',sheets)
print('done', [s.name for s in sheets])
