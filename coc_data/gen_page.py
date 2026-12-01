# -*- coding: utf-8 -*-
"""生成 TH8-TH19 全量数据浏览页（单文件、含全部图标）"""
import json

D = json.load(open('coc_data/page_data.json', encoding='utf-8'))
DATA = json.dumps(D, ensure_ascii=False, separators=(',', ':'))

CSS = r"""
*{box-sizing:border-box;margin:0;padding:0}
:root{
--bg:#0d1117;--bg2:#131a24;--card:#1a2230;--card2:#212b3c;--line:#2b3648;
--txt:#e6edf7;--dim:#8c9ab0;--gold:#f5b942;--gold2:#ffd479;
--g:#ffd24d;--e:#e46be8;--d:#8b6ce0;--x:#4dc3ff;
--new:#3ecf8e;--up:#5b9cf8;
}
body{background:var(--bg);color:var(--txt);font:14px/1.5 -apple-system,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;
-webkit-font-smoothing:antialiased;padding-bottom:60px}
.wrap{max-width:1360px;margin:0 auto;padding:0 18px}

/* hero */
.hero{position:relative;overflow:hidden;border-bottom:1px solid var(--line);
background:radial-gradient(1200px 300px at 20% -40%,rgba(90,60,180,.55),transparent 70%),
radial-gradient(900px 260px at 85% -30%,rgba(20,120,200,.35),transparent 70%),
linear-gradient(180deg,#151d2a,#0d1117)}
.hero-in{display:flex;align-items:center;gap:22px;padding:26px 0 22px}
.hero img{width:190px;filter:drop-shadow(0 6px 18px rgba(0,0,0,.6))}
.hero h1{font-size:25px;letter-spacing:.5px}
.hero h1 b{color:var(--gold);}
.hero p{color:var(--dim);font-size:13px;margin-top:6px}
.hero .stat{display:flex;gap:20px;margin-top:12px;flex-wrap:wrap}
.hero .stat div{font-size:12px;color:var(--dim)}
.hero .stat b{display:block;font-size:17px;color:var(--txt);font-weight:600}

/* 控件 */
.ctrl{position:sticky;top:0;z-index:40;background:rgba(13,17,23,.94);backdrop-filter:blur(10px);
border-bottom:1px solid var(--line);padding:12px 0}
.row{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.row+.row{margin-top:9px}
.lab{font-size:12px;color:var(--dim);min-width:52px}
.th-b,.chip{cursor:pointer;border:1px solid var(--line);background:var(--card);color:var(--dim);
border-radius:8px;padding:5px 11px;font-size:13px;transition:.15s;white-space:nowrap}
.th-b:hover,.chip:hover{border-color:#3d4d66;color:var(--txt)}
.th-b.on{background:linear-gradient(180deg,#f5b942,#e0a12a);border-color:#f5b942;color:#241a00;font-weight:700;
box-shadow:0 0 14px rgba(245,185,66,.3)}
.th-b.lock{opacity:.35}
.chip.on{background:var(--card2);border-color:var(--gold);color:var(--gold2)}
input[type=search]{background:var(--card);border:1px solid var(--line);color:var(--txt);border-radius:8px;
padding:6px 12px;font-size:13px;width:210px;outline:none}
input[type=search]:focus{border-color:var(--gold)}

/* 汇总 */
.sum{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin:16px 0 6px}
.card{background:linear-gradient(180deg,var(--card),#161d29);border:1px solid var(--line);border-radius:12px;padding:12px 14px}
.card .k{font-size:12px;color:var(--dim);display:flex;align-items:center;gap:6px}
.card .v{font-size:20px;font-weight:700;margin-top:4px;letter-spacing:.3px}
.card .s{font-size:11px;color:var(--dim);margin-top:3px}
.i{width:13px;height:13px;object-fit:contain;vertical-align:-2px}

/* 表格 */
.sec{margin-top:22px}
.sec-h{display:flex;align-items:baseline;gap:10px;margin-bottom:8px;padding-left:2px}
.sec-h h2{font-size:15px;font-weight:600;color:var(--gold2)}
.sec-h span{font-size:12px;color:var(--dim)}
tbl{display:block}
table{width:100%;border-collapse:separate;border-spacing:0;background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden}
thead th{background:#1d2534;color:var(--dim);font-size:12px;font-weight:500;
text-align:right;padding:9px 10px;border-bottom:1px solid var(--line)}
thead th:first-child{text-align:left;padding-left:14px}
thead th.l{text-align:left}
tbody td{padding:8px 10px;border-bottom:1px solid #222b3a;text-align:right;font-variant-numeric:tabular-nums;font-size:13px}
tbody td:first-child{text-align:left;padding-left:14px}
tbody tr{cursor:pointer}
tbody tr:hover{background:#1e2735}
tbody tr:last-child td{border-bottom:none}
.nm{display:flex;align-items:center;gap:9px}
.nm img{width:32px;height:32px;object-fit:contain;flex:none;padding:2px;border-radius:8px;
background:linear-gradient(180deg,#2b3648,#1b2331);box-shadow:inset 0 0 0 1px #36435a55}
.nm .t{line-height:1.25}
.nm .t b{font-weight:600;font-size:13.5px}
.nm .t i{display:block;font-style:normal;font-size:11px;color:var(--dim)}
.bdg{display:inline-block;font-size:10px;padding:1px 6px;border-radius:5px;margin-left:6px;vertical-align:1px}
.bdg.new{background:rgba(62,207,142,.15);color:var(--new);border:1px solid rgba(62,207,142,.3)}
.bdg.up{background:rgba(91,156,248,.13);color:var(--up);border:1px solid rgba(91,156,248,.28)}
.cost{white-space:nowrap}
.lv{color:var(--dim);font-size:12px}
tr.sub td{background:#171f2b;font-weight:600;color:var(--gold2);cursor:default}
tr.sub:hover{background:#171f2b}
tr.detail td{background:#141b26;padding:0;cursor:default}
tr.detail:hover td{background:#141b26}
.det{padding:12px 14px 16px}
.det h4{font-size:12px;color:var(--dim);font-weight:500;margin-bottom:8px}
.strip{display:flex;gap:5px;overflow-x:auto;padding-bottom:8px;margin-bottom:10px}
.strip figure{flex:none;text-align:center}
.strip img{width:44px;height:44px;object-fit:contain;background:#0f151e;border-radius:7px;padding:2px;border:1px solid #24304085}
.strip figcaption{font-size:10px;color:var(--dim);margin-top:2px}
.mini{width:100%;border-collapse:collapse;border:1px solid var(--line);border-radius:8px;overflow:hidden}
.mini th{background:#1b2432;color:var(--dim);font-size:11px;padding:5px 8px;text-align:right;font-weight:500}
.mini th:first-child{text-align:left}
.mini td{padding:4px 8px;font-size:12px;border-top:1px solid #202939;text-align:right}
.mini td:first-child{text-align:left}
.mini tr.cur{background:rgba(245,185,66,.08)}
.mini tr.cur td{color:var(--gold2)}
.g-ico{width:15px;height:15px;object-fit:contain;vertical-align:-3px;margin-right:4px;
filter:drop-shadow(0 1px 2px rgba(0,0,0,.7))}
.empty{text-align:center;color:var(--dim);padding:50px 0;font-size:13px}
footer{margin-top:36px;padding-top:16px;border-top:1px solid var(--line);color:#5f6b7f;font-size:12px;line-height:1.9}
footer b{color:#8794a8}
.wall-bar{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:10px 0 0}
.wall-bar .chip{font-size:12px}
"""

HTML = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>部落冲突 TH8–TH19 全量升级数据</title>
<style>__CSS__</style>
</head>
<body>
<div class="hero"><div class="wrap hero-in">
  <img src="__LOGO__" alt="Clash of Clans">
  <div>
    <h1>部落冲突 <b>TH8 → TH19</b> 全量升级数据</h1>
    <p>国际服 · TH8 起全部可升级项目 · 逐级费用与用时 · 附各级真实游戏图片</p>
    <div class="stat" id="heroStat"></div>
  </div>
</div></div>

<div class="ctrl"><div class="wrap">
  <div class="row" id="thRow"><span class="lab">大本营</span></div>
  <div class="row" id="catRow"><span class="lab">分类</span></div>
  <div class="row"><span class="lab">资源</span><div class="row" id="resRow" style="margin:0"></div>
    <span style="flex:1"></span>
    <input type="search" id="q" placeholder="搜索名称…"></div>
</div></div>

<div class="wrap">
  <div class="sum" id="sum"></div>
  <div id="body"></div>
  <footer>
    <b>数值来源</b>：ClashKing 官方解析的客户端静态数据（assets.clashk.ing/static_data），包含每个等级的精确费用、用时与所需大本营等级；城墙数量取自 Clash of Clans 社区 Wiki 的 NumberAvailable 模板（与游戏内一致）。抓取时间 2026-12-01。<br>
    <b>图片</b>：建筑与陷阱的每一级外观、兵种/英雄/宠物/法术/装备图标、资源图标，均取自 ClashKing 公共资源库；游戏 Logo 取自官方社区 Wiki。<br>
    <b>计算口径</b>：每行代表「升到该等级」的一次升级；小计 = 单次花费 × 该大本营可建数量；数量按大本营解锁记录累加。<br>
    <b>说明</b>：英雄装备消耗矿石（闪耀/流光/星辉），不占用建筑工人与实验室，升级无等待时间。<br>
    <b>注意</b>：游戏内版本更新频繁，若与游戏实际不符，以游戏内为准。本页仅供规划参考，与 Supercell 无关。
  </footer>
</div>

<script>
const D = __DATA__;
const RES_ICON = {
  '金币': D.res.gold, '圣水': D.res.elixir, '暗重油': D.res.dark_elixir, '宝石': D.res.gems
};
const ORE_ICON = { 'shiny_ore': D.res.shiny_ore, 'glowy_ore': D.res.glowy_ore, 'starry_ore': D.res.starry_ore };
const ORE_CN = { shiny_ore:'闪耀', glowy_ore:'流光', starry_ore:'星辉' };
const OREURI = {};
for (const k in ORE_ICON) OREURI[k] = uri(ORE_ICON[k]);
function uri(o){ return o ? 'data:'+o.m+';base64,'+o.b : ''; }
const RESURI = {};
for (const k in RES_ICON) RESURI[k] = uri(RES_ICON[k]);

const CATS = ['大本营','防御','陷阱','资源','军队','英雄','宠物','兵种','暗黑兵种','攻城器械','法术','暗黑法术','英雄装备','城墙','其他'];
const CAT_CN = {};

function fmt(n){
  if (n==null) return '—';
  if (n>=1e8) return (n/1e8).toFixed(2).replace(/\.?0+$/,'')+' 亿';
  if (n>=1e4) return (n/1e4).toFixed(n>=1e6?0:1).replace(/\.0$/,'')+' 万';
  return n.toLocaleString();
}
function fmtNum(n){ return n==null?'—':n.toLocaleString(); }
function fmtT(m){
  if (m==null || m===0) return '—';
  m = Math.round(m);
  const d = Math.floor(m/1440), h = Math.floor((m%1440)/60), mi = m%60;
  let s = '';
  if (d) s += d+' 天 ';
  if (h) s += h+' 小时 ';
  if (mi && !d) s += mi+' 分';
  return s.trim() || '0 分';
}

let TH = 8, MODE = 'th', CAT = '全部', RESF = '全部', Q = '';

/* 图标选取 */
function pickIcon(it, lv){
  const keys = Object.keys(it.icons);
  if (!keys.length) return '';
  if (keys.length === 1) return uri(it.icons[keys[0]]);
  const nums = keys.map(Number).sort((a,b)=>a-b);
  let k = nums[0];
  for (const n of nums) if (n <= lv) k = n;
  return uri(it.icons[String(k)]);
}

/* 某条目在某 TH 下的行 */
function rowsOf(it, th, all){
  return it.levels.filter(L => all || L.th === th);
}
function countOf(it, th){
  const c = it.count && it.count[String(th)];
  return c || 1;
}

/* 渲染 TH 按钮 */
function renderTH(){
  const box = document.getElementById('thRow');
  let h = '<span class="lab">大本营</span>';
  for (let t=8;t<=19;t++) h += `<button class="th-b ${t===TH&&MODE==='th'?'on':''}" data-th="${t}">TH${t}</button>`;
  h += `<button class="th-b ${MODE==='all'?'on':''}" data-th="all" style="margin-left:10px">全部等级表</button>`;
  box.innerHTML = h;
  box.querySelectorAll('button').forEach(b=>b.onclick=()=>{
    if (b.dataset.th==='all'){ MODE='all'; } else { MODE='th'; TH=+b.dataset.th; }
    renderTH(); render();
  });
}
function renderCat(){
  const box = document.getElementById('catRow');
  let h = '<span class="lab">分类</span>';
  const all = ['全部', ...CATS];
  for (const c of all) h += `<button class="chip ${c===CAT?'on':''}" data-c="${c}">${c}</button>`;
  box.innerHTML = h;
  box.querySelectorAll('button').forEach(b=>b.onclick=()=>{ CAT=b.dataset.c; renderCat(); render(); });
}
function renderRes(){
  const box = document.getElementById('resRow');
  let h = '';
  for (const c of ['全部','金币','圣水','暗重油']) {
    const ic = RESURI[c] ? `<img class="g-ico" src="${RESURI[c]}">` : '';
    h += `<button class="chip ${c===RESF?'on':''}" data-r="${c}">${ic}${c}</button>`;
  }
  box.innerHTML = h;
  box.querySelectorAll('button').forEach(b=>b.onclick=()=>{ RESF=b.dataset.r; renderRes(); render(); });
}

/* 汇总 */
function renderSum(rows){
  let g=0,e=0,d=0,t=0,lab=0,n=0;
  for (const r of rows){
    const c = r.L.cost * r.cnt;
    if (r.L.res==='金币') g += c;
    else if (r.L.res==='圣水') e += c;
    else if (r.L.res==='暗重油') d += c;
    if (r.L.time) t += r.L.time * r.cnt;
    if (r.it.cat==='兵种'||r.it.cat==='暗黑兵种'||r.it.cat==='法术'||r.it.cat==='暗黑法术'||r.it.cat==='攻城器械'||r.it.cat==='宠物') lab += (r.L.time||0)*r.cnt;
    n++;
  }
  const wd = Math.ceil(t/1440);
  const card = (k,v,s,ic)=>`<div class="card"><div class="k">${ic||''}${k}</div><div class="v">${v}</div><div class="s">${s}</div></div>`;
  let html = '';
  html += card('金币合计', fmt(g), '按可建数量计算', RESURI['金币']?`<img class="i" src="${RESURI['金币']}">`:'');
  html += card('圣水合计', fmt(e), '按可建数量计算', RESURI['圣水']?`<img class="i" src="${RESURI['圣水']}">`:'');
  html += card('暗黑重油合计', fmt(d), '按可建数量计算', RESURI['暗重油']?`<img class="i" src="${RESURI['暗重油']}">`:'');
  html += card('工人工时', (t/1440).toFixed(1)+' 天', `4 工人约 ${Math.ceil(t/(1440*4))} 天`);
  html += card('实验室工时', (lab/1440).toFixed(1)+' 天', '研究与升级总时长');
  html += card('升级项', n+' 项', MODE==='all'?'全部等级':'当前大本营');
  document.getElementById('sum').innerHTML = html;
}

/* 分组渲染 */
function render(){
  const out = [];
  const all = MODE === 'all';
  const byCat = new Map();
  let totalRows = 0;

  for (const it of D.items){
    if (CAT !== '全部' && it.cat !== CAT) continue;
    if (Q && !(it.cn.includes(Q) || it.en.toLowerCase().includes(Q.toLowerCase()))) continue;
    const rows = rowsOf(it, TH, all).filter(L=>{
      if (RESF === '全部') return true;
      return L.res === RESF;
    });
    if (!rows.length) continue;
    if (!byCat.has(it.cat)) byCat.set(it.cat, []);
    byCat.get(it.cat).push({it, rows});
    totalRows += rows.length;
  }

  renderSum([].concat(...[...byCat.values()].map(g=>g.flatMap(x=>x.rows.map(L=>({L, it:x.it, cnt: all?1:countOf(x.it,TH)}))))));

  if (!byCat.size){
    document.getElementById('body').innerHTML = '<div class="empty">这个筛选条件下没有升级项</div>';
    return;
  }

  let html = '';
  for (const cat of CATS){
    if (!byCat.has(cat)) continue;
    const list = byCat.get(cat);
    let sumG=0,sumE=0,sumD=0,sumT=0;
    const body = [];
    for (const {it, rows} of list){
      const cnt = all ? 1 : countOf(it, TH);
      const first = rows[0];
      const minTh = Math.min(...it.levels.filter(L=>L.th).map(L=>L.th));
      const isNew = minTh === TH && MODE === 'th';
      let subG=0,subE=0,subD=0,subT=0;
      for (const L of rows){
        const c = (L.cost||0) * (MODE==='all'?1:cnt);
        if (L.res==='金币') subG+=c; else if (L.res==='圣水') subE+=c; else if (L.res==='暗重油') subD+=c;
        subT += (L.time||0) * (MODE==='all'?1:cnt);
      }
      sumG+=subG; sumE+=subE; sumD+=subD; sumT+=subT;

      const maxLv = Math.max(...rows.map(r=>r.lv));
      const ic = pickIcon(it, maxLv);
      const badge = (it.cat==='大本营'||it.cat==='兵种'||it.cat==='暗黑兵种'||it.cat==='法术'||it.cat==='暗黑法术'||it.cat==='宠物'||it.cat==='攻城器械'||it.cat==='英雄')
        ? '' : (isNew ? '<span class="bdg new">新增</span>' : '');
      const isUnit = ['兵种','暗黑兵种','法术','暗黑法术','攻城器械','小队兵种','宠物','英雄','英雄装备'].includes(it.cat);
      const st0 = (isUnit || rows[0].lv === 1) ? rows[0].lv : rows[0].lv - 1;
      const lvTxt = rows.length === 1
        ? (rows[0].lv === 1 ? 'Lv 1' : `Lv ${rows[0].lv-1} → ${rows[0].lv}`)
        : `Lv ${st0} → ${rows[rows.length-1].lv}`;
      const cell = (r)=>{
        if (r.ore){
          const parts = Object.keys(r.ore).filter(k=>r.ore[k]>0)
            .map(k=>`${OREURI[k]?`<img class="g-ico" src="${OREURI[k]}">`:''}${fmtNum(r.ore[k])}`).join(' ');
          return `<td class="cost" title="闪耀/流光/星辉矿石">${parts}</td><td>${fmtT(r.time)}</td>`;
        }
        const ic2 = RESURI[r.res] ? `<img class="g-ico" src="${RESURI[r.res]}">` : '';
        const c = r.cost==null?'—':`${ic2}${fmt(r.cost)}`;
        return `<td class="cost">${c}</td><td>${fmtT(r.time)}</td>`;
      };
      let trs = '';
      if (rows.length === 1){
        const r = rows[0];
        trs = `<tr data-k="${it.en}"><td><div class="nm"><img src="${ic}"><div class="t"><b>${it.cn}${badge}</b><i>${it.en}</i></div></div></td>
          <td class="lv">${lvTxt}</td>${cell(r)}<td>${MODE==='all'?'TH'+r.th:cnt}</td>
          <td class="cost">${fmt((r.cost||0)*cnt)}</td><td>${fmtT((r.time||0)*cnt)}</td></tr>`;
      } else {
        const isOre = it.cat === '英雄装备';
        const mr = subG>=subE && subG>=subD ? '金币' : (subE>=subD?'圣水':'暗重油');
        const mv = Math.max(subG,subE,subD);
        const mic = isOre ? '' : (RESURI[mr] ? `<img class="g-ico" src="${RESURI[mr]}">` : '');
        const costTxt = isOre ? '<span style="color:#8c9ab0;font-size:12px">矿石 · 见明细</span>' : mic+fmt(mv);
        trs = `<tr data-k="${it.en}"><td><div class="nm"><img src="${ic}"><div class="t"><b>${it.cn}${badge}</b><i>${it.en}</i></div></div></td>
          <td class="lv">${lvTxt}<span style="color:#5f6b7f"> · ${rows.length} 级</span></td>
          <td class="cost">${costTxt}</td><td>${fmtT(subT)}</td><td>${MODE==='all'?'—':cnt}</td>
          <td class="cost">${costTxt}</td><td>${fmtT(subT)}</td></tr>`;
      }
      body.push(trs);
    }
    const money = [['金币',sumG],['圣水',sumE],['暗重油',sumD]].filter(x=>x[1]>0)
      .map(x=>`${RESURI[x[0]]?`<img class="g-ico" src="${RESURI[x[0]]}">`:''}${fmt(x[1])}`).join(' / ') || '—';
    body.push(`<tr class="sub"><td>${cat} 小计</td><td></td><td colspan="2">${fmtT(sumT)}</td><td></td><td>${money}</td><td></td></tr>`);
    html += `<div class="sec"><div class="sec-h"><h2>${cat}</h2><span>${list.length} 项</span></div>
      <table><thead><tr><th>项目</th><th class="l">等级</th><th>费用</th><th>时间</th><th>数量</th><th>小计</th><th>总时间</th></tr></thead>
      <tbody>${body.join('')}</tbody></table></div>`;
  }
  document.getElementById('body').innerHTML = html;
  bindRows();
}


function bindRows(){
  document.querySelectorAll('tr[data-k]').forEach(tr=>{
    tr.onclick = ()=>{
      if (tr.dataset.k === '__wall__'){
        const wd = document.getElementById('wallDet');
        if (wd) wd.style.display = wd.style.display === 'none' ? 'block' : 'none';
        return;
      }
      const next = tr.nextElementSibling;
      if (next && next.classList.contains('detail')){ next.remove(); return; }
      const it = D.items.find(x=>x.en===tr.dataset.k);
      if (!it) return;
      const d = document.createElement('tr');
      d.className = 'detail';
      d.innerHTML = `<td colspan="7"><div class="det">${detailHTML(it)}</div></td>`;
      tr.after(d);
    };
  });
}

function detailHTML(it){
  const lvs = it.levels;
  const strip = lvs.filter(L=>it.icons[String(L.lv)]).map(L=>
    `<figure><img src="${uri(it.icons[String(L.lv)])}"><figcaption>Lv${L.lv}</figcaption></figure>`).join('');
  const rows = lvs.map(L=>{
    const cur = (MODE==='th' && L.th===TH) ? ' class="cur"' : '';
    let costTxt;
    if (L.ore){
      costTxt = Object.keys(L.ore).filter(k=>L.ore[k]>0)
        .map(k=>`${OREURI[k]?`<img class="g-ico" src="${OREURI[k]}">`:''}${fmtNum(L.ore[k])}`).join(' ');
    } else {
      const ic = RESURI[L.res] ? `<img class="g-ico" src="${RESURI[L.res]}">` : '';
      costTxt = L.cost==null?'—':ic+fmtNum(L.cost);
    }
    return `<tr${cur}><td>${L.lv}</td><td>TH${L.th||'—'}</td><td>${costTxt}</td><td>${fmtT(L.time)}</td></tr>`;
  }).join('');
  return `${strip?`<h4>各级外观</h4><div class="strip">${strip}</div>`:''}
    <h4>逐级明细${MODE==='th'?'（金色行为当前大本营可升等级）':''}</h4>
    <table class="mini"><thead><tr><th>等级</th><th>所需大本营</th><th>费用</th><th>时间</th></tr></thead><tbody>${rows}</tbody></table>`;
}

/* 城墙 */
function renderWall(){
  const w = D.wall.filter(x=>x.th===TH || (MODE==='all'));
  return w;
}

/* hero */
(function(){
  const n = D.items.length;
  const lv = D.items.reduce((a,b)=>a+b.levels.length,0);
  const imgs = Object.values(D.res).length + D.items.reduce((a,b)=>a+Object.keys(b.icons).length,0);
  document.getElementById('heroStat').innerHTML =
    `<div><b>${n}</b>可升级项目</div><div><b>${lv}</b>条等级数据</div>
     <div><b>${imgs}</b>张游戏图片</div><div><b>TH8–TH19</b>12 个大本营</div>`;
})();

document.getElementById('q').oninput = e=>{ Q = e.target.value.trim(); render(); };
renderTH(); renderCat(); renderRes(); render();
</script>
</body>
</html>
"""

html = HTML.replace('__CSS__', CSS).replace('__DATA__', DATA).replace('__LOGO__', 'data:' + D['logo']['m'] + ';base64,' + D['logo']['b'])
open('部落冲突_TH8-TH19_全数据.html', 'w', encoding='utf-8').write(html)
print('生成 %.2f MB' % (len(html.encode('utf-8')) / 1048576))
