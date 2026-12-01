exec(open('core.py').read())
import json

items=json.load(open('items.json'))
rawj=raw

COUNTS={}
def counts(page):
    t=raw.get(page) or ''
    m=re.search(r'\{\{NumberAvailable(.*?)\}\}', t, re.S)
    if not m: return {}
    d={}
    for k,v in re.findall(r'TH(\d+)\s*=\s*([^|}]+)', m.group(1)):
        d[int(k)]=v.strip()
    return d

def count_at(page,th):
    d=counts(page)
    if not d: return None
    ks=[k for k in d if k<=th]
    if not ks: return None
    v=d[max(ks)]
    return num(v)

OVERRIDE_COUNT={'兵营':{8:3,9:4,10:4,11:4},'暗黑兵营':{8:1,9:2,10:2,11:2}}

# multi-building extra copies: TH adds new buildings of that type, which also need full upgrade chain.
# We present per-building totals; counts used for 满本估算.

WALL=[]
r=table_for('Wall/Home Village')
h,hr,rows=r
for row in rows:
    lv=num(row[0])
    if lv is None: continue
    WALL.append({'lv':lv,'gold':num(row[2]),'elix':num(row[4]),'th':num(row[7])})
WALL_COUNT={8:225,9:250,10:275,11:300}

def fmt(t):
    if t is None: return '—'
    t=int(round(t))
    d,rem=divmod(t,1440); hh,mm=divmod(rem,60)
    parts=[]
    if d: parts.append(f'{d}天')
    if hh: parts.append(f'{hh}小时')
    if mm and not d: parts.append(f'{mm}分')
    if not parts: parts.append(f'{mm}分')
    return ''.join(parts)

detail=[]
for it in items:
    if it['cn']=='大本营': it['cat']='大本营'
    for L in it['levels']:
        if L['th'] not in (8,9,10,11): continue
        cnt=OVERRIDE_COUNT.get(it['cn'],{}).get(L['th']) if it['cn'] in OVERRIDE_COUNT else count_at(it['page'],L['th'])
        detail.append({'cat':it['cat'],'cn':it['cn'],'en':it['en'],'lv':L['lv'],'th':L['th'],
                       'res':L['res'],'cost':L['cost'],'time':L['time'],'count':cnt})

# fix categories
for d in detail:
    if d['cn']=='大本营': d['cat']='大本营'
json.dump({'detail':detail,'wall':WALL,'wallcount':WALL_COUNT}, open('final.json','w'), ensure_ascii=False)

# summary per TH
def sumwhere(th, cats=None, res=None):
    c=0.0; t=0.0; n=0
    for d in detail:
        if d['th']!=th: continue
        if cats and d['cat'] not in cats: continue
        if res and d['res']!=res: continue
        if d['cost']: c+=d['cost']
        if d['time']: t+=d['time']
        n+=1
    return c,t,n

print('--- 单建筑/单条 合计（不乘数量）')
for th in (8,9,10,11):
    for label,cats in [('建筑防御陷阱',('防御','陷阱')),('资源军队建筑',('资源','军队')),('兵种法术',('兵种','法术')),('英雄',('英雄',)),('大本营',('大本营',))]:
        cg,tg,_=sumwhere(th,cats,'金币'); ce,_,_=sumwhere(th,cats,'圣水'); cd,_,_=sumwhere(th,cats,'暗重油')
        print(f"TH{th} {label:8s} 金{cg/1e6:8.2f}M 水{ce/1e6:8.2f}M 油{cd/1e3:8.1f}K 时{tg/1440:6.1f}天")
