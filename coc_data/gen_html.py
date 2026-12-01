import json, html
D=json.load(open('final.json'))
detail=D['detail']; wall=D['wall']; wc={int(k):v for k,v in D['wallcount'].items()}

def f(m):
    if not m: return '—'
    m=int(round(m)); d,rem=divmod(m,1440); h,mm=divmod(rem,60)
    s=''
    if d: s+=f'{d}天'
    if h: s+=f'{h}小时'
    if mm and not d: s+=f'{mm}分'
    return s or '0分'
def w(x):
    if x is None: return '—'
    x=float(x)
    if x==0: return '0'
    if x>=1e8:
        return f'{x/1e8:.2f}'.rstrip('0').rstrip('.')+'亿'
    v=x/1e4
    if v>=100: return f'{v:,.0f}万'
    if v>=1:  return f'{v:.1f}'.rstrip('0').rstrip('.')+'万'
    return f'{v:.2f}'.rstrip('0').rstrip('.')+'万'
ORDER=['防御','陷阱','资源','军队','英雄','兵种','法术','大本营']
CAT={'防御':'防御建筑','陷阱':'陷阱','资源':'资源建筑','军队':'军事建筑','英雄':'英雄','兵种':'兵种','法术':'法术','大本营':'大本营'}
SRC=['加农炮','箭塔','迫击炮','防空火箭','法师塔','空气炮','隐形特斯拉','炸弹塔','X连弩','地狱之塔','天鹰火炮',
 '炸弹','弹簧陷阱','空中炸弹','巨型炸弹','搜空地雷','骷髅陷阱','飓风陷阱',
 '金矿','圣水收集器','金币库','圣水库','暗黑重油钻井','暗黑重油储存罐',
 '兵营','暗黑兵营','军营','实验室','法术工厂','暗黑法术工厂','部落城堡',
 '野蛮人之王','弓箭女皇','大守护者',
 '野蛮人','弓箭手','巨人','哥布林','炸弹人','气球','法师','天使','飞龙','皮卡超人','飞龙宝宝','矿工','雷电飞龙','亡灵','野猪骑士','女武神','戈仑石人','女巫','熔岩猎犬','巨石投手','冰人',
 '闪电法术','治疗法术','狂暴法术','跳跃法术','冰冻法术','克隆法术','毒药法术','地震法术','急速法术','骷髅法术','蝙蝠法术','大本营']
IDX={k:i for i,k in enumerate(SRC)}
detail.sort(key=lambda d:(IDX.get(d['cn'],99), d['lv']))

def agg(th,cats,res):
    return sum((x['cost'] or 0) for x in detail if x['th']==th and x['cat'] in cats and x['res']==res)
def tim(th,cats):
    return sum((x['time'] or 0) for x in detail if x['th']==th and x['cat'] in cats)
BC=('防御','陷阱','资源','军队','大本营'); TC=('兵种','法术')
S=[]
for th in (8,9,10,11):
    g=agg(th,BC,'金币'); e=agg(th,BC,'圣水')+agg(th,TC,'圣水')+agg(th,'英雄','圣水')
    o=agg(th,('英雄','兵种','法术'),'暗重油')
    gc=sum((x['cost'] or 0)*(x['count'] or 1) for x in detail if x['th']==th and x['cat'] in BC and x['res']=='金币')
    ec=sum((x['cost'] or 0)*(x['count'] or 1) for x in detail if x['th']==th and x['cat'] in BC and x['res']=='圣水')
    wl=[w for w in wall if w['th']==th]
    wg=sum((w['gold'] or 0) for w in wl)*wc.get(th,0)
    S.append(dict(th=th,g=g,e=e,o=o,d=tim(th,BC)/1440,lab=tim(th,TC)/1440,hero=tim(th,('英雄',))/1440,gc=gc,ec=ec,wg=wg,wn=wc.get(th,0)))
def chip(r):
    cls={'金币':'g','圣水':'e','暗重油':'d','宝石':'x'}.get(r,'x')
    return f'<span class="chip {cls}">{r}</span>'

rows=[]
for i,d in enumerate(detail):
    cnt=d['count'] or 1
    rows.append(f'<tr data-i="{i}" data-cat="{d["cat"]}" data-th="{d["th"]}" data-res="{d["res"]}"'
      f' data-cost="{d["cost"] or 0}" data-time="{d["time"] or 0}" data-k="{html.escape(d["cn"]+d["en"])}">'
      f'<td class="c-name">{d["cn"]}</td><td class="c-en">{d["en"]}</td>'
      f'<td class="c"><b>{d["lv"]}</b></td><td class="c">TH{d["th"]}</td>'
      f'<td class="c">{chip(d["res"])}</td><td class="r">{w(d["cost"])}</td>'
      f'<td class="r">{f(d["time"])}</td><td class="c dim">{cnt}</td>'
      f'<td class="r dim">{w((d["cost"] or 0)*cnt) if d["cost"] else "—"}</td></tr>')

wrows=[]
wlist=[x for x in wall if x['th'] in (8,9,10,11)]
for j,wl in enumerate(wlist):
    cnt=wc.get(wl['th'],0)
    wrows.append(f'<tr data-i="{len(detail)+j}" data-cat="wall" data-th="{wl["th"]}" data-res="金币"'
      f' data-cost="{wl["gold"] or 0}" data-time="0" data-k="城墙 wall {wl["lv"]}">'
      f'<td class="c-name">城墙</td><td class="c-en">Wall</td>'
      f'<td class="c"><b>Lv{wl["lv"]}</b></td><td class="c">TH{wl["th"]}</td><td class="c">{chip("金币")}</td>'
      f'<td class="r">{w(wl["gold"])}</td><td class="r">—</td><td class="c dim">{cnt}</td>'
      f'<td class="r dim">{w((wl["gold"] or 0)*cnt)}</td></tr>')

scards=''.join(f'''<div class="card"><div class="card-h">TH{th}</div>
<div class="kv"><span>金币（单份）</span><b>{w(round(s['g']))}</b></div>
<div class="kv"><span>圣水（含科技）</span><b>{w(round(s['e']))}</b></div>
<div class="kv"><span>暗黑重油</span><b>{w(round(s['o']))}</b></div>
<div class="kv"><span>建筑/实验室/英雄</span><b>{s['d']:.0f} / {s['lab']:.0f} / {s['hero']:.0f} 天</b></div>
<div class="kv"><span>金币（含数量）</span><b>{w(round(s['gc']))}</b></div>
<div class="kv"><span>满墙金币</span><b>{w(round(s['wg']))}</b></div></div>''' for th,s in ((s['th'],s) for s in S))

sumrows=''.join(f'''<tr><td class="c"><b>TH{s['th']}</b></td><td class="r">{w(round(s['g']))}</td><td class="r">{w(round(s['e']))}</td>
<td class="r">{w(round(s['o']))}</td><td class="r">{s['d']:.0f} 天</td><td class="r">{s['lab']:.0f} 天</td><td class="r">{s['hero']:.0f} 天</td>
<td class="r">{w(round(s['gc']))}</td><td class="r">{w(round(s['ec']))}</td><td class="r">{w(round(s['wg']))}</td><td class="c">{s['wn']}</td></tr>''' for s in S)
T=lambda k: sum(s[k] for s in S)
sumrows+=f'''<tr class="tot"><td class="c"><b>合计</b></td><td class="r">{w(round(T('g')))}</td><td class="r">{w(round(T('e')))}</td>
<td class="r">{w(round(T('o')))}</td><td class="r">{T('d'):.0f} 天</td><td class="r">{T('lab'):.0f} 天</td><td class="r">{T('hero'):.0f} 天</td>
<td class="r">{w(round(T('gc')))}</td><td class="r">{w(round(T('ec')))}</td><td class="r">{w(round(T('wg')))}</td><td class="c">—</td></tr>'''

tabs=[('all','全部')]+[(c,CAT[c]) for c in ORDER if any(d['cat']==c for d in detail)]+[('wall','城墙')]
tabs_html=''.join('<button class="tab%s" data-t="%s">%s</button>' % (' on' if k=='all' else '', k, v) for k,v in tabs)

th_seg=''.join('<button class="sg%s" data-v="%s">%s</button>' % (' on' if v=='all' else '', v, lbl)
               for v,lbl in (('all','全部'),('8','TH8'),('9','TH9'),('10','TH10'),('11','TH11')))
res_seg=''.join('<button class="sg%s" data-v="%s">%s</button>' % (' on' if v=='all' else '', v, lbl)
                for v,lbl in (('all','全部'),('金币','金币'),('圣水','圣水'),('暗重油','暗黑重油')))

CSS = '''<style>
:root{--bg:#f6f7f9;--card:#fff;--line:#e6e8ec;--txt:#1c2430;--dim:#7b8794;--acc:#2f5597;}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--txt);font:14px/1.6 "PingFang SC","Microsoft YaHei",system-ui,-apple-system,sans-serif}
.wrap{max-width:1180px;margin:0 auto;padding:28px 20px 60px}
h1{font-size:24px;margin:0 0 6px;letter-spacing:.5px}
.sub{color:var(--dim);font-size:13px;margin-bottom:18px}
.note{background:#fff;border:1px solid var(--line);border-left:3px solid var(--acc);border-radius:8px;padding:12px 14px;font-size:13px;color:#44505f;margin-bottom:20px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:12px;margin-bottom:22px}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px 14px}
.card-h{font-weight:700;color:var(--acc);font-size:15px;margin-bottom:8px;padding-bottom:6px;border-bottom:1px dashed var(--line)}
.kv{display:flex;justify-content:space-between;font-size:12.5px;padding:2px 0;color:var(--dim)}
.kv b{color:var(--txt);font-weight:600;font-variant-numeric:tabular-nums}
h2{font-size:16px;margin:26px 0 10px}
.tblwrap{background:#fff;border:1px solid var(--line);border-radius:10px;overflow:auto}
table{width:100%;border-collapse:collapse;font-size:13px}
thead th{position:sticky;top:0;background:#eef1f7;color:#2f3a4a;font-weight:600;font-size:12.5px;text-align:left;padding:9px 10px;border-bottom:1px solid var(--line);white-space:nowrap;z-index:2}
tbody td{padding:7px 10px;border-bottom:1px solid #f0f2f5;white-space:nowrap}
tbody tr:hover{background:#f8fafd}
.r{text-align:right;font-variant-numeric:tabular-nums}
.c{text-align:center}
.c-en{color:var(--dim);font-size:12px}
.c-name{font-weight:600}
.dim{color:var(--dim)}
.chip{display:inline-block;padding:1px 7px;border-radius:10px;font-size:11.5px;line-height:1.5}
.chip.g{background:#fdf3dc;color:#8a6100}
.chip.e{background:#f7e6f7;color:#8e2a8e}
.chip.d{background:#e9edf3;color:#33415a}
.chip.x{background:#eee;color:#555}
.fbar{background:#fff;border:1px solid var(--line);border-radius:10px;padding:10px 12px;margin:14px 0 10px;display:flex;flex-direction:column;gap:9px}
.frow{display:flex;gap:6px;flex-wrap:wrap;align-items:center}
.flabel{font-size:12px;color:var(--dim);margin-right:1px}
.seg{display:inline-flex;background:#eef1f6;border-radius:8px;padding:2px;gap:2px}
.sg{border:0;background:transparent;color:#4a5866;font-size:12.5px;padding:4px 10px;border-radius:6px;cursor:pointer;white-space:nowrap;font-family:inherit}
.sg:hover{color:var(--acc)}
.sg.on{background:#fff;color:var(--acc);font-weight:600;box-shadow:0 1px 2px rgba(0,0,0,.1)}
.tab{border:1px solid var(--line);background:#fff;color:#41505f;padding:6px 13px;border-radius:20px;cursor:pointer;font-size:13px;font-family:inherit}
.tab:hover{border-color:#c3ccda}
.tab.on{background:var(--acc);border-color:var(--acc);color:#fff;font-weight:600}
select#sort{border:1px solid var(--line);border-radius:8px;padding:6px 8px;font-size:12.5px;background:#fff;color:#41505f;outline:none;font-family:inherit}
input[type=search]{border:1px solid var(--line);border-radius:20px;padding:6px 14px;font-size:13px;outline:none;width:230px;margin-left:auto;font-family:inherit}
input[type=search]:focus{border-color:var(--acc)}
.cnt{font-size:12px;color:var(--dim);white-space:nowrap;font-variant-numeric:tabular-nums}
tr.tot td{background:#f2f5fb;font-weight:700}
.unit{font-size:12px;font-weight:400;color:var(--dim);margin-left:8px}
.foot{color:var(--dim);font-size:12px;margin-top:18px;line-height:1.8}
code{background:#eef1f5;padding:1px 5px;border-radius:4px;font-size:12px}
@media (max-width:640px){input[type=search]{width:100%;margin-left:0}}
</style>'''

SCRIPT = '''<script>
const tb=document.querySelector('#main tbody');
const rows=[...tb.querySelectorAll('tr')];
const q=document.getElementById('q');
const sortSel=document.getElementById('sort');
const cntEl=document.getElementById('cnt');
let cat='all', th='all', res='all';

function apply(){
  const s=q.value.trim().toLowerCase();
  let n=0;
  rows.forEach(r=>{
    const ok=(cat==='all'||r.dataset.cat===cat)
      &&(th==='all'||r.dataset.th===th)
      &&(res==='all'||r.dataset.res===res)
      &&(!s||r.dataset.k.toLowerCase().includes(s));
    r.style.display=ok?'':'none';
    if(ok)n++;
  });
  cntEl.textContent='显示 '+n+' / '+rows.length+' 条';
}
document.querySelectorAll('.tab').forEach(t=>{
  t.onclick=()=>{
    document.querySelectorAll('.tab').forEach(x=>x.classList.remove('on'));
    t.classList.add('on');
    cat=t.dataset.t;
    apply();
  };
});
document.querySelectorAll('.seg').forEach(seg=>{
  seg.querySelectorAll('.sg').forEach(b=>{
    b.onclick=()=>{
      seg.querySelectorAll('.sg').forEach(x=>x.classList.remove('on'));
      b.classList.add('on');
      if(seg.dataset.seg==='th'){th=b.dataset.v;}else{res=b.dataset.v;}
      apply();
    };
  });
});
const keys={
  default:r=>+r.dataset.i,
  costDesc:r=>-(+r.dataset.cost),
  costAsc:r=>+(+r.dataset.cost),
  timeDesc:r=>-(+r.dataset.time),
  timeAsc:r=>+(+r.dataset.time)
};
sortSel.onchange=()=>{
  const k=keys[sortSel.value]||keys.default;
  rows.sort((a,b)=>k(a)-k(b));
  rows.forEach(r=>tb.appendChild(r));
  apply();
};
q.oninput=apply;
apply();
</script>'''

BODY = f'''<div class="wrap">
<h1>部落冲突 · TH8 初期 → TH11 全满 · 升级数据表</h1>
<div class="sub">国际服 · 2026 年 12 月版本 · 数据源：Clash of Clans 官方社区 Wiki 同步游戏数据，已与 Clash.Ninja 统计交叉校验</div>

<div class="note"><b>怎么用：</b>下面按「防御 / 陷阱 / 资源 / 军事 / 英雄 / 兵种 / 法术 / 城墙」分了标签页，每行是<b>一个等级</b>的单次费用与时间。
筛选栏可以再叠加「大本营」「资源类型」，还能按费用或时间排序——例如选「兵种 + TH9 + 圣水 + 费用从高到低」，就是 9 本该先升哪几个兵。
「该本可建数量」用于估算满本总花费（费用小计 = 单次费用 × 数量）。建筑时间按<b>1 个工人</b>计，实验室、英雄各自独立并行。</div>

<div class="cards">{scards}</div>

<h2>各阶段资源与时间合计<span class="unit">金额单位：万</span></h2>
<div class="tblwrap"><table><thead><tr>
<th>阶段</th><th class="r">金币<br><span style="font-weight:400;color:#7b8794">单份</span></th><th class="r">圣水<br><span style="font-weight:400;color:#7b8794">含科技</span></th><th class="r">暗黑重油</th>
<th class="r">建筑时间</th><th class="r">实验室时间</th><th class="r">英雄时间</th><th class="r">金币<br><span style="font-weight:400;color:#7b8794">含数量</span></th><th class="r">圣水<br><span style="font-weight:400;color:#7b8794">含数量</span></th><th class="r">满墙金币</th><th class="c">墙数</th>
</tr></thead><tbody>{sumrows}</tbody></table></div>

<h2>逐等级明细<span class="unit">金额单位：万</span></h2>
<div class="fbar">
  <div class="frow">{tabs_html}</div>
  <div class="frow">
    <span class="flabel">大本营</span>
    <div class="seg" data-seg="th">{th_seg}</div>
    <span class="flabel">资源</span>
    <div class="seg" data-seg="res">{res_seg}</div>
    <select id="sort">
      <option value="default">默认顺序</option>
      <option value="costDesc">费用：高 → 低</option>
      <option value="costAsc">费用：低 → 高</option>
      <option value="timeDesc">时间：长 → 短</option>
      <option value="timeAsc">时间：短 → 长</option>
    </select>
    <input type="search" id="q" placeholder="搜索：飞龙 / 加农炮 / 闪电法术…">
    <span class="cnt" id="cnt"></span>
  </div>
</div>
<div class="tblwrap"><table id="main"><thead><tr>
<th>名称</th><th>英文</th><th class="c">等级</th><th class="c">需大本</th><th class="c">资源</th><th class="r">单次费用(万)</th><th class="r">升级时间</th><th class="c">可建数量</th><th class="r">费用小计(万)</th>
</tr></thead><tbody>{''.join(rows)}{''.join(wrows)}</tbody></table></div>

<div class="foot">
• 数据为 2026 年 12 月国际服版本；Supercell 会不定期下调低本费用与时间，若与游戏内不一致请以游戏内为准。<br>
• 兵种/法术的解锁门槛为实验室等级，表中“需大本”已按 <code>实验室等级 → 所需大本营</code> 折算。<br>
• 城墙 9 级起可用圣水代替金币；满墙金币按 TH8/9/10/11 = 225 / 250 / 275 / 300 块的官方上限估算。<br>
• 金额单位统一为「万」（如 1327 表示 1327 万）；不足 1 万的显示两位小数，超过 1 亿自动换算为「亿」。<br>
• 筛选栏的分类、大本营、资源三个条件是「同时满足」关系；排序对已筛选出的结果生效，切回「默认顺序」恢复原始排列。<br>
• 不含黄金令牌、建筑药水、建筑大师小屋等加速效果。
</div>
</div>'''

HTML = ('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>部落冲突 TH8–TH11 升级数据表（2026）</title>'
        + CSS + '</head><body>' + BODY + SCRIPT + '</body></html>')

open('D:/WorkBuddy/2026-12-01-14-29-52/部落冲突_TH8-TH11_升级数据表.html','w',encoding='utf-8').write(HTML)
print('ok', len(HTML))
