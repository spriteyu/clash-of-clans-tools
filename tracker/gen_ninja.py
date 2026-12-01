import json, io, sys

BASE='D:/WorkBuddy/2026-12-01-14-29-52/'
items=json.load(open(BASE+'coc_data/items.json',encoding='utf-8'))
fin=json.load(open(BASE+'coc_data/final.json',encoding='utf-8'))

RES={'金币':0,'圣水':1,'暗重油':2}
CATS=['防御','陷阱','资源','军队','英雄','兵种','法术']

D=[]
for it in items:
    lv=[]
    for L in it['levels']:
        if not L.get('th'): continue
        lv.append([L['lv'], L['th'], L['cost'] or 0, L['time'] or 0, RES.get(L.get('res') or it.get('res'),0)])
    if not lv: continue
    D.append({'n':it['cn'],'e':it['en'],'c':it['cat'],'l':lv})

W=[]
for w in fin['wall']:
    if not w.get('th'): continue
    W.append([w['lv'], w['th'], w['gold'] or 0, w['elix'] or 0])

IDMAP={
1000001:'Town Hall',1000002:'Elixir Collector',1000003:'Elixir Storage',1000004:'Gold Mine',
1000005:'Gold Storage',1000006:'Barracks',1000007:'Laboratory',1000008:'Cannon',
1000009:'Archer Tower',1000010:'Wall',1000011:'Wizard Tower',1000012:'Air Defense',
1000013:'Mortar',1000014:'Clan Castle',1000019:'Hidden Tesla',1000020:'Spell Factory',
1000021:'X-Bow',1000023:'Dark Elixir Drill',1000024:'Dark Elixir Storage',1000026:'Dark Barracks',
1000027:'Inferno Tower',1000028:'Air Sweeper',1000029:'Dark Spell Factory',1000031:'Eagle Artillery',
1000032:'Bomb Tower',1000000:'Army Camp',
12000000:'Bomb',12000001:'Spring Trap',12000002:'Giant Bomb',12000005:'Air Bomb',
12000006:'Seeking Air Mine',12000008:'Skeleton Trap',12000016:'Tornado Trap',
28000000:'Barbarian King',28000001:'Archer Queen',28000002:'Grand Warden',28000006:'Minion Prince',
4000000:'Barbarian',4000001:'Archer',4000002:'Goblin',4000003:'Giant',4000004:'Wall Breaker',
4000005:'Balloon',4000006:'Wizard',4000007:'Healer',4000008:'Dragon',4000009:'P.E.K.K.A',
4000010:'Minion',4000011:'Hog Rider',4000012:'Valkyrie',4000013:'Golem',4000015:'Witch',
4000017:'Lava Hound',4000022:'Bowler',4000023:'Baby Dragon',4000024:'Miner',4000058:'Ice Golem',
4000059:'Electro Dragon',
26000000:'Lightning Spell',26000001:'Healing Spell',26000002:'Rage Spell',26000003:'Jump Spell',
26000005:'Freeze Spell',26000009:'Poison Spell',26000010:'Earthquake Spell',26000011:'Haste Spell',
26000016:'Clone Spell',26000017:'Skeleton Spell',26000028:'Bat Spell',
}
IDMAP={str(k):v for k,v in IDMAP.items()}

import sys
VFILE=sys.argv[1] if len(sys.argv)>1 else BASE+'tracker/village.json'
OUTFILE=sys.argv[2] if len(sys.argv)>2 else BASE+'部落冲突_我的村庄进度.html'
village=json.load(open(VFILE,encoding='utf-8'))
print('village:', VFILE, 'tag', village.get('tag'))

icons=json.load(open(BASE+'tracker/icons.json',encoding='utf-8'))
ICO={k:'data:%s;base64,%s'%(v['m'],v['b']) for k,v in icons.items()}
print('icons loaded', len(ICO))

DATA=json.dumps({'items':D,'walls':W,'map':IDMAP,'ico':ICO},ensure_ascii=False,separators=(',',':'))
VILL=json.dumps(village,ensure_ascii=False,separators=(',',':'))

CSS='''<style>
:root{--bg:#eef2f8;--card:#fff;--line:#d7e0ec;--txt:#16233a;--dim:#6b7c93;--acc:#1f5aa8;--blue:#2d6cb5;
--gold:#c8890a;--elx:#a02c9c;--dark:#41506b;--ok:#1f8a4c;--warn:#c1440e;}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--txt);font:14px/1.6 "PingFang SC","Microsoft YaHei",system-ui,sans-serif}
.wrap{max-width:1120px;margin:0 auto;padding:20px 16px 70px}

.top{display:flex;gap:14px;align-items:center;flex-wrap:wrap;background:linear-gradient(135deg,#1f5aa8,#2d7fd1);color:#fff;border-radius:12px;padding:16px 20px;margin-bottom:14px}
.thbadge{background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.3);border-radius:10px;padding:8px 16px;text-align:center;min-width:92px}
.thbadge b{display:block;font-size:26px;line-height:1.1}
.thbadge span{font-size:11px;opacity:.85;letter-spacing:1px}
.thico{width:40px;height:40px;object-fit:contain;display:block;margin:0 auto 3px;filter:drop-shadow(0 2px 3px rgba(0,0,0,.25))}
.pinfo{flex:1;min-width:180px}
.pinfo h1{margin:0;font-size:19px;font-weight:700}
.pinfo .tag{font-size:12.5px;opacity:.9;font-family:ui-monospace,Menlo,monospace}
.btn{border:0;border-radius:8px;padding:9px 16px;font-size:13px;cursor:pointer;font-family:inherit;font-weight:600}
.btn.ghost{background:rgba(255,255,255,.18);color:#fff;border:1px solid rgba(255,255,255,.35)}
.btn.ghost:hover{background:rgba(255,255,255,.28)}
.btn.pri{background:var(--acc);color:#fff}

.bars{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:10px;margin-bottom:14px}
.bcard{background:#fff;border:1px solid var(--line);border-radius:10px;padding:10px 12px}
.bcard .lb{display:flex;justify-content:space-between;font-size:12.5px;color:var(--dim);margin-bottom:6px}
.bcard .lb b{color:var(--txt);font-variant-numeric:tabular-nums}
.track{height:7px;background:#e8eef6;border-radius:4px;overflow:hidden}
.fill{height:100%;background:linear-gradient(90deg,#2d7fd1,#1f8a4c);border-radius:4px;transition:width .4s}
.fill.done{background:#1f8a4c}

.rem{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin-bottom:18px}
.rcard{background:#fff;border:1px solid var(--line);border-radius:10px;padding:12px 14px}
.rcard .t{font-size:12px;color:var(--dim);display:flex;align-items:center;gap:6px}
.rcard .v{font-size:20px;font-weight:700;margin-top:3px;font-variant-numeric:tabular-nums}
.dot{width:8px;height:8px;border-radius:50%;display:inline-block}
.dot.ok{background:#1f8a4c}
.dot.g{background:var(--gold)}.dot.e{background:var(--elx)}.dot.d{background:var(--dark)}.dot.t{background:var(--acc)}

.tk{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:10px;margin:0 0 18px}
.tk-i{background:#fff;border:1px solid var(--line);border-radius:10px;padding:11px 13px}
.tk-i s{display:block;text-decoration:none;font-size:11.5px;color:var(--dim)}
.tk-i b{display:block;font-size:17px;font-weight:700;margin:2px 0 1px;font-variant-numeric:tabular-nums}
.tk-i i{font-style:normal;font-size:11px;color:var(--dim)}
.tk-i.bot{background:#eaf3ea;border-color:#bcdcc0}
.tk-i.bot b{color:#1f8a4c}
.sec{margin:22px 0 8px;font-size:15px;font-weight:700;display:flex;align-items:center;gap:8px}
.sec .pill{font-size:11.5px;font-weight:600;color:var(--dim);background:#fff;border:1px solid var(--line);border-radius:20px;padding:1px 9px}

.tbl{background:#fff;border:1px solid var(--line);border-radius:10px;overflow:hidden}
table{width:100%;border-collapse:collapse;font-size:13px}
thead th{background:#e4ecf7;color:#1e3a63;font-weight:600;font-size:12px;text-align:left;padding:9px 10px;border-bottom:1px solid var(--line);white-space:nowrap}
tbody td{padding:8px 10px;border-bottom:1px solid #eef2f8;vertical-align:middle}
tbody tr:last-child td{border-bottom:0}
tbody tr.sub td{background:#f2f6fc;font-weight:600;font-size:12.5px;color:#243b5c}
tr.done{opacity:.5}
tbody tr.done .nm{text-decoration:line-through}
.nm{font-weight:600}
.nmrow{display:flex;align-items:center;gap:9px}
.nmtxt{min-width:0;display:flex;align-items:baseline;gap:2px;flex-wrap:wrap}
.ico{width:30px;height:30px;object-fit:contain;flex:0 0 auto;filter:drop-shadow(0 1px 2px rgba(20,40,70,.2))}
.ico.fb{display:flex;align-items:center;justify-content:center;border-radius:7px;background:#e4ecf7;color:#5a7290;font-weight:700;font-size:13px}
.sec .ico{width:26px;height:26px}
.bcard .lb .ico{width:19px;height:19px;vertical-align:-4px;margin-right:5px}
.up{display:inline-block;margin-left:5px;font-size:11px;background:#fff4d6;color:#8a6100;border-radius:8px;padding:0 6px}
.en{color:var(--dim);font-size:11.5px;margin-left:6px;font-weight:400}
.cur{font-family:ui-monospace,Menlo,monospace;font-size:12px;color:var(--dim)}
.nums{font-variant-numeric:tabular-nums;text-align:right;white-space:nowrap}
.r{text-align:right}
.c{text-align:center}
.mini{font-size:11px;color:var(--dim);font-weight:400}
.chip{display:inline-block;padding:1px 7px;border-radius:9px;font-size:11px;line-height:1.6}
.chip.g{background:#fdf1d6;color:#8a5c00}
.chip.e{background:#f7e3f6;color:#8a2586}
.chip.d{background:#e6ebf2;color:#33415a}
.exp{background:#f7f9fc;border-top:1px dashed var(--line)}
.exp td{padding:0 !important;border:0 !important}
.lvlist{display:flex;flex-wrap:wrap;gap:6px;padding:10px 12px}
.lvitem{background:#fff;border:1px solid var(--line);border-radius:7px;padding:4px 9px;font-size:12px;font-variant-numeric:tabular-nums;color:#3a4a63}
.lvitem b{color:var(--acc)}

.empty{text-align:center;color:var(--ok);padding:16px;font-weight:600}

.hint{background:#fff8e6;border:1px solid #f0dcae;border-left:3px solid var(--gold);border-radius:8px;padding:10px 13px;font-size:12.5px;color:#6b5620;margin:14px 0;line-height:1.75}
.hint b{color:#5a4410}

.imp{position:fixed;inset:0;background:rgba(12,24,40,.6);display:none;align-items:center;justify-content:center;padding:20px;z-index:99}
.imp.on{display:flex}
.impbox{background:#fff;border-radius:12px;padding:18px;width:100%;max-width:620px}
.impbox h3{margin:0 0 6px;font-size:16px}
.impbox p{margin:0 0 10px;font-size:12.5px;color:var(--dim);line-height:1.7}
.impbox textarea{width:100%;height:180px;border:1px solid var(--line);border-radius:8px;padding:10px;font:12px/1.5 ui-monospace,Menlo,monospace;resize:vertical;outline:none}
.impbox textarea:focus{border-color:var(--acc)}
.impbox .acts{display:flex;gap:8px;justify-content:flex-end;margin-top:12px}
.err{color:var(--warn);font-size:12.5px;margin-top:8px;display:none}
.foot{color:var(--dim);font-size:12px;margin-top:24px;line-height:1.85}
@media(max-width:700px){.hide-s{display:none}tbody td{padding:7px 7px}thead th{padding:8px 7px}}
</style>'''

SCRIPT=r'''<script>
const DB=JSON.parse(document.getElementById('db').textContent);
const ITEMS=DB.items, WALLS=DB.walls, MAP=DB.map;
const IDX={}; ITEMS.forEach((it,i)=>{IDX[it.e]=i;});
const RESN=DB.resnames||['金币','圣水','暗重油'];
const ICO=DB.ico||{};
const REP={'防御':'Cannon','陷阱':'Bomb','资源':'Gold Mine','军队':'Army Camp','英雄':'Barbarian King','兵种':'Barbarian','法术':'Lightning Spell','城墙':'Wall'};

function icoTag(name){
  const u=ICO[name];
  if(u) return '<img class="ico" src="'+u+'" alt="">';
  const ch=(name||'?').replace(/[^A-Za-z]/g,'').charAt(0)||'?';
  return '<span class="ico fb">'+ch+'</span>';
}

function fmtCost(v){
  if(!v) return '—';
  if(v>=1e8) return (v/1e8).toFixed(2).replace(/\.?0+$/,'')+'亿';
  const w=v/1e4;
  if(w>=100) return Math.round(w).toLocaleString()+'万';
  if(w>=1) return w.toFixed(1).replace(/\.0$/,'')+'万';
  return w.toFixed(2).replace(/\.?0+$/,'')+'万';
}
function fmtTime(m){
  if(!m) return '—';
  const d=Math.floor(m/1440), h=Math.round((m%1440)/60);
  if(d&&h) return d+'天'+h+'小时';
  if(d) return d+'天';
  if(h) return h+'小时';
  return Math.round(m)+'分钟';
}

function parse(v){
  const th=(v.buildings||[]).find(b=>b.data===1000001);
  const TH=th?th.lvl:0;
  const agg={}, upg={};
  ['buildings','traps','units','spells','heroes'].forEach(sec=>{
    (v[sec]||[]).forEach(b=>{
      const en=MAP[b.data]; if(!en) return;
      const d=agg[en]||(agg[en]={});
      let lvl=b.lvl;
      if(b.timer){ lvl=b.lvl+1; upg[en]=(upg[en]||0)+(b.cnt||1); }
      d[lvl]=(d[lvl]||0)+(b.cnt||1);
    });
  });
  return {TH,agg,upg,tag:v.tag,ts:v.timestamp};
}

function capOf(levels,TH){
  let c=0; levels.forEach(L=>{ if(L[1]<=TH&&L[0]>c) c=L[0]; });
  return c;
}

function build(V){
  const {TH,agg,upg,tag,ts}=parse(V);
  const rows=[], bycat={};
  let tot={g:0,e:0,d:0,t:0};
  const catStat={};

  ITEMS.forEach(it=>{
    const dist=agg[it.e]; if(!dist) return;
    const cap=capOf(it.l,TH); if(!cap) return;
    const lvm={}; it.l.forEach(L=>{lvm[L[0]]=L;});
    let n=0,g=0,e=0,d=0,t=0,steps=0,maxsteps=0,sumcur=0,count=0;
    const detail=[];
    Object.keys(dist).map(Number).sort((a,b)=>a-b).forEach(cur=>{
      const cnt=dist[cur]; count+=cnt; sumcur+=cur*cnt;
      maxsteps+=cap*cnt;
      for(let lv=cur+1;lv<=cap;lv++){
        const L=lvm[lv]; if(!L) continue;
        const c=L[2]*cnt, tm=L[3]*cnt;
        if(L[4]===0) g+=c; else if(L[4]===1) e+=c; else d+=c;
        t+=tm; n+=cnt; steps+=cnt;
        detail.push({lv,cost:L[2],time:L[3],res:L[4],cnt});
      }
    });
    if(n===0&&count===0) return;
    const pct=maxsteps?Math.round(sumcur/maxsteps*100):100;
    const row={name:it.n,en:it.e,cat:it.c,cap,dist,count,pct,n,g,e,d,t,detail,upg:upg[it.e]||0};
    rows.push(row);
    (bycat[it.c]=bycat[it.c]||[]).push(row);
    if(!catStat[it.c]) catStat[it.c]={cur:0,max:0,t:0};
    catStat[it.c].cur+=sumcur; catStat[it.c].max+=maxsteps; catStat[it.c].t+=t;
    tot.g+=g; tot.e+=e; tot.d+=d; tot.t+=t;
  });

  // walls
  const wb=(V.buildings||[]).filter(b=>b.data===1000010);
  let wallRow=null;
  if(wb.length){
    const wcap=Math.max(...WALLS.filter(w=>w[1]<=TH).map(w=>w[0]),0);
    let wg=0,we=0,wn=0,wcnt=0,sumcur=0,maxsteps=0;
    wb.forEach(b=>{
      const cnt=b.cnt||1; wcnt+=cnt; sumcur+=b.lvl*cnt; maxsteps+=wcap*cnt;
      for(let lv=b.lvl+1;lv<=wcap;lv++){
        const W=WALLS.find(w=>w[0]===lv); if(!W) continue;
        wg+=W[2]*cnt; if(W[3]) we+=W[3]*cnt;
        wn+=cnt;
      }
    });
    if(wcnt){
      wallRow={name:'城墙',en:'Wall',cat:'城墙',cap:wcap,count:wcnt,
        pct:maxsteps?Math.round(sumcur/maxsteps*100):100,
        n:wn,g:wg,e:0,d:0,t:0,detail:[],dist:Object.fromEntries(wb.map(b=>[b.lvl,b.cnt||1]))};
      tot.g+=wg; catStat['城墙']={cur:sumcur,max:maxsteps,t:0};
    }
  }
  const bh=(V.buildings||[]).find(b=>b.data===1000015);
  return {TH,tag,ts,rows,bycat,wallRow,tot,catStat,builders:bh?(bh.cnt||1):4};
}

let cur=null;

function render(){
  const S=build(window.__village);
  window.__S=S;
  document.getElementById('pTagname').textContent='TH'+S.TH;
  const thi=document.getElementById('pTHico'); if(thi&&ICO['Town Hall']) thi.src=ICO['Town Hall'];
  document.getElementById('pTag').textContent=S.tag||'';
  document.getElementById('pTime').textContent=S.ts?new Date(S.ts*1000).toLocaleString('zh-CN'):'—';

  const order=['防御','陷阱','资源','军队','英雄','兵种','法术','城墙'];
  const label={'防御':'防御建筑','陷阱':'陷阱','资源':'资源建筑','军队':'军事建筑','英雄':'英雄','兵种':'兵种','法术':'法术','城墙':'城墙'};

  let bars='',tc=0,tm=0;
  order.forEach(c=>{
    const st=S.catStat[c]; if(!st||!st.max) return;
    tc+=st.cur; tm+=st.max;
    const p=Math.round(st.cur/st.max*100);
    bars+='<div class="bcard"><div class="lb"><span>'+icoTag(REP[c])+label[c]+'</span><b>'+p+'%</b></div><div class="track"><div class="fill'+(p>=100?' done':'')+'" style="width:'+p+'%"></div></div></div>';
  });
  document.getElementById('bars').innerHTML=bars;

  const allpct=tm?Math.round(tc/tm*100):100;
  document.getElementById('rem').innerHTML=
   '<div class="rcard"><div class="t"><span class="dot g"></span>剩余金币</div><div class="v">'+fmtCost(S.tot.g)+'</div></div>'+
   '<div class="rcard"><div class="t"><span class="dot e"></span>剩余圣水</div><div class="v">'+fmtCost(S.tot.e)+'</div></div>'+
   '<div class="rcard"><div class="t"><span class="dot d"></span>剩余暗黑</div><div class="v">'+fmtCost(S.tot.d)+'</div></div>'+
   '<div class="rcard"><div class="t"><span class="dot ok"></span>距满本约</div><div class="v" id="vFin">—</div></div>';

  const g=c=>S.catStat[c]?S.catStat[c].t:0;
  const bt=g('防御')+g('陷阱')+g('资源')+g('军队');
  const lt=g('兵种')+g('法术');
  let ht=0,hname='';
  S.rows.forEach(r=>{ if(r.cat==='英雄'&&r.t>ht){ ht=r.t; hname=r.name; } });
  const BW=Math.max(1,S.builders||4);
  const bd=bt/BW;
  const fin=Math.max(bd,lt,ht);
  const bn=fin===bd?'建筑工人':(fin===lt?'实验室':'英雄');
  document.getElementById('time3').innerHTML=
   '<div class="tk">'+
   '<div class="tk-i"><s>建筑工人 ×'+BW+'</s><b>'+fmtTime(bd)+'</b><i>总工时 '+fmtTime(bt)+'</i></div>'+
   '<div class="tk-i"><s>实验室</s><b>'+fmtTime(lt)+'</b><i>单队列串行</i></div>'+
   '<div class="tk-i"><s>英雄（并行）</s><b>'+fmtTime(ht)+'</b><i>最长：'+(hname||'—')+'</i></div>'+
   '<div class="tk-i bot"><s>实际完工约</s><b>'+fmtTime(fin)+'</b><i>瓶颈：'+bn+'</i></div></div>';
  const vf=document.getElementById('vFin'); if(vf) vf.textContent=fmtTime(fin);

  function section(c,list){
    const st=S.catStat[c];
    const pct=st&&st.max?Math.round(st.cur/st.max*100):100;
    const left=list.filter(r=>r.n>0).length;
    let h='<div class="sec">'+icoTag(REP[c])+label[c]+'<span class="pill">'+pct+'%　剩余 '+left+' 项</span></div>'+
      '<div class="tbl"><table><thead><tr><th>名称</th><th class="c">当前</th><th class="c hide-s">上限</th><th class="c">还差</th>'+
      '<th class="r">金币</th><th class="r">圣水</th><th class="r">暗黑</th><th class="r">时间</th></tr></thead><tbody>';
    list.forEach(r=>{
      const ks=Object.keys(r.dist).map(Number).sort((a,b)=>a-b);
      const dstr=ks.map(l=>l+(r.dist[l]>1?'×'+r.dist[l]:'')).join(' / ');
      let det='';
      if(r.detail.length){
        det='<tr class="exp"><td colspan="8"><div class="lvlist">'+
          r.detail.map(d=>'<span class="lvitem">Lv'+d.lv+(d.cnt>1?'×'+d.cnt:'')+' · <b>'+fmtCost(d.cost)+'</b> · '+fmtTime(d.time)+'</span>').join('')+
          '</div></td></tr>';
      }
      h+='<tr class="'+(r.n===0?'done':'')+'">'+
        '<td><div class="nmrow">'+icoTag(r.en)+'<div class="nmtxt"><span class="nm">'+r.name+'</span><span class="en hide-s">'+r.en+'</span>'+
        (r.upg?'<span class="up" title="正在升级，费用已支付，不计入剩余">⏳'+r.upg+'</span>':'')+'</div></div></td>'+
        '<td class="c cur">'+dstr+'</td><td class="c cur hide-s">'+r.cap+'</td>'+
        '<td class="c">'+(r.n===0?'<span style="color:#1f8a4c">已满</span>':r.n+' 级')+'</td>'+
        '<td class="r nums">'+(r.g?fmtCost(r.g):'—')+'</td>'+
        '<td class="r nums">'+(r.e?fmtCost(r.e):'—')+'</td>'+
        '<td class="r nums">'+(r.d?fmtCost(r.d):'—')+'</td>'+
        '<td class="r nums">'+(r.t?fmtTime(r.t):'—')+'</td></tr>'+det;
    });
    let sg=0,se=0,sd=0,stt=0;
    list.forEach(r=>{ sg+=r.g; se+=r.e; sd+=r.d; stt+=r.t; });
    if(sg||se||sd||stt){
      h+='<tr class="sub"><td colspan="4">小计 '+left+' 项待升</td>'+
        '<td class="r nums">'+(sg?fmtCost(sg):'—')+'</td>'+
        '<td class="r nums">'+(se?fmtCost(se):'—')+'</td>'+
        '<td class="r nums">'+(sd?fmtCost(sd):'—')+'</td>'+
        '<td class="r nums">'+(stt?fmtTime(stt):'—')+'</td></tr>';
    }
    return h+'</tbody></table></div>';
  }

  let html='';
  order.forEach(c=>{
    if(c==='城墙'){ if(S.wallRow) html+=section('城墙',[S.wallRow]); return; }
    const list=S.bycat[c]; if(!list||!list.length) return;
    const rest=list.filter(r=>r.n>0).sort((a,b)=>b.t-a.t);
    const done=list.filter(r=>r.n===0);
    html+=section(c,rest.concat(done));
  });
  if(!html) html='<div class="tbl"><div class="empty">这个阶段已经全满了</div></div>';
  document.getElementById('main').innerHTML=html;

  const trs=document.querySelectorAll('#main tbody tr');
  trs.forEach(tr=>{
    tr.style.cursor='pointer';
    tr.onclick=()=>{
      const ex=tr.nextElementSibling;
      if(ex&&ex.classList.contains('exp')){ ex.style.display=ex.style.display==='none'?'':'none'; }
    };
  });
}

function openImp(){
  document.getElementById('imp').classList.add('on');
  document.getElementById('ta').value='';
  document.getElementById('err').style.display='none';
}
function closeImp(){ document.getElementById('imp').classList.remove('on'); }
function doImport(){
  const ta=document.getElementById('ta'), err=document.getElementById('err');
  try{
    const v=JSON.parse(ta.value.trim());
    if(!v.buildings) throw new Error('不是村庄导出数据');
    window.__village=v;
    try{ localStorage.setItem('coc_village',JSON.stringify(v)); }catch(e){}
    render(); closeImp();
  }catch(e){
    err.textContent='解析失败：'+e.message;
    err.style.display='block';
  }
}

window.__village=JSON.parse(document.getElementById('village').textContent);
try{
  const s=localStorage.getItem('coc_village');
  if(s){ const v=JSON.parse(s); if(v&&v.buildings) window.__village=v; }
}catch(e){}
render();
</script>'''

BODY=f'''<div class="wrap">
<div class="top">
  <div class="thbadge"><img id="pTHico" class="thico" alt=""><b id="pTagname">—</b><span>大本营</span></div>
  <div class="pinfo"><h1>村庄进度</h1><div class="tag" id="pTag">—</div></div>
  <button class="btn ghost" onclick="openImp()">重新导入导出数据</button>
</div>

<div class="bars" id="bars"></div>
<div class="rem" id="rem"></div>
<div id="time3"></div>

<div class="hint">
<b>数据来源：</b>你从游戏里「设置 → 更多设置 → 数据导出」复制的那段 JSON，只存在本机浏览器，不会上传任何地方。
这页面的所有计算都在本地完成。底部 <code>导出时间</code> 是快照时间，升级完成后重新导出一份再导进来即可更新。<br>
<b>带 ⏳ 标记的</b>是导出时正在升级的建筑/英雄，费用已经付过，按升级完成后的等级计入，不算进剩余。
</div>

<div id="main"></div>

<div class="foot">
• 剩余时间按「1 个建筑工人 / 1 条实验室队列」叠加，实际有 4~5 个工人时会快很多倍，实验室和英雄各自独立并行。<br>
• 升级费用与时间来自 Clash of Clans 官方社区 Wiki 同步的游戏数据（2026 年 12 月版本）；等级上限按「该等级所需大本营 ≤ 你的大本营」判定。<br>
• 已与 clash.ninja 交叉校验：野蛮人之王 10→20 级 127.5K 暗黑重油 / 9天22小时、弓箭女皇剩余 41K，与对方显示完全一致。<br>
• 装备、城墙充能、守卫、宠物不在计算范围内。快照时间：<span id="pTime">—</span><br>
• 建筑/兵种/法术图标取自社区素材库（ClashKing Assets）与 Clash of Clans Wiki，仅用于识别，版权归 Supercell 所有。
</div>
</div>

<div class="imp" id="imp">
  <div class="impbox">
    <h3>粘贴村庄导出数据</h3>
    <p>游戏里：设置 → 更多设置 → 拉到底 → Data Export → Copy，然后粘到这里。<br>
    这段文本只包含你村庄的等级信息，不含账号密码。</p>
    <textarea id="ta" placeholder='{{"tag":"#XXXXXXX","buildings":[...]}}'></textarea>
    <div class="err" id="err"></div>
    <div class="acts">
      <button class="btn" style="background:#eef2f8;color:#3a4a63" onclick="closeImp()">取消</button>
      <button class="btn pri" onclick="doImport()">导入并计算</button>
    </div>
  </div>
</div>'''

HTML=('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">'
 '<meta name="viewport" content="width=device-width,initial-scale=1">'
 '<title>部落冲突 · 村庄升级进度</title>' + CSS + '</head><body>'
 + BODY
 + '<script type="application/json" id="db">' + DATA.replace('</','<\\/') + '</script>'
 + '<script type="application/json" id="village">' + VILL.replace('</','<\\/') + '</script>'
 + SCRIPT + '</body></html>')

out=OUTFILE
open(out,'w',encoding='utf-8').write(HTML)
print('written', out, len(HTML), 'bytes')
