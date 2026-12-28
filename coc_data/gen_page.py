# -*- coding: utf-8 -*-
"""生成 TH8-TH19 全量数据浏览页（单文件、含全部图标 + 我的进度 + 逐级属性）"""
import json

D = json.load(open('coc_data/page_data.json', encoding='utf-8'))
D['bb'] = json.load(open('coc_data/bb_data.json', encoding='utf-8'))
DATA = json.dumps(D, ensure_ascii=False, separators=(',', ':'))

CSS = r"""
*{box-sizing:border-box;margin:0;padding:0}
:root{
--bg:#0b1018;--bg2:#101826;--card:#151e2d;--card2:#1c283b;--line:rgba(148,170,205,.13);
--txt:#eaf0fa;--dim:#8a99b4;--gold:#f6bd3c;--gold2:#ffd87a;
--g:#ffd24d;--e:#e46be8;--d:#8b6ce0;--x:#4dc3ff;
--new:#3ecf8e;--up:#5b9cf8;
}
html{scroll-behavior:smooth}
body{
background-color:var(--bg);
background-image:radial-gradient(1200px 600px at 50% -180px,rgba(88,56,170,.20),transparent 65%),
radial-gradient(900px 500px at 95% 10%,rgba(30,110,190,.07),transparent 70%);
color:var(--txt);font:14px/1.5 -apple-system,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;
-webkit-font-smoothing:antialiased;padding-bottom:56px;font-variant-numeric:tabular-nums}
.wrap{max-width:1380px;margin:0 auto;padding:0 22px}
::-webkit-scrollbar{width:10px;height:10px}
::-webkit-scrollbar-track{background:#0d131d}
::-webkit-scrollbar-thumb{background:#26334a;border-radius:6px;border:2px solid #0d131d}
::-webkit-scrollbar-thumb:hover{background:#364869}

/* ---------- 顶部 Hero ---------- */
.hero{position:relative;overflow:hidden;border-bottom:1px solid rgba(246,189,60,.18);
background:radial-gradient(900px 360px at 12% -30%,rgba(124,72,210,.34),transparent 70%),
radial-gradient(760px 320px at 90% -40%,rgba(246,189,60,.14),transparent 70%),
radial-gradient(1100px 420px at 50% 120%,rgba(28,90,160,.22),transparent 70%),
linear-gradient(180deg,#131b2b 0%,#0c121d 100%)}
.hero::after{content:'';position:absolute;left:0;right:0;bottom:-1px;height:1px;
background:linear-gradient(90deg,transparent,rgba(246,189,60,.55),transparent)}
.hero-in{display:flex;align-items:center;gap:26px;padding:28px 0 26px;position:relative;z-index:1}
.hero img{width:172px;height:auto;border-radius:14px;flex:none;
box-shadow:0 12px 30px rgba(0,0,0,.5),0 0 0 1px rgba(255,205,90,.32),0 0 40px rgba(245,185,66,.14)}
.hero h1{font-size:27px;font-weight:800;letter-spacing:1px;line-height:1.25}
.hero h1 b{background:linear-gradient(180deg,#ffe49c,#f0a92c);-webkit-background-clip:text;background-clip:text;color:transparent}
.hero p{color:#9cabc4;font-size:12.5px;margin-top:8px;line-height:1.6;max-width:720px}
.hero .stat{display:grid;grid-template-columns:repeat(3,minmax(104px,1fr));gap:9px;margin-top:0;margin-left:auto}
.hero .stat div{font-size:11px;color:#93a3be;background:rgba(255,255,255,.035);
border:1px solid rgba(255,255,255,.08);border-radius:11px;padding:8px 11px;text-align:left;backdrop-filter:blur(6px)}
.hero .stat b{display:block;font-size:18px;color:var(--gold2);font-weight:700;letter-spacing:.3px;margin-bottom:1px}

/* ---------- 控制面板 ---------- */
.ctrl{position:sticky;top:0;z-index:40;background:rgba(11,16,24,.88);backdrop-filter:blur(14px);
border-bottom:1px solid var(--line);padding:13px 0 13px;box-shadow:0 10px 28px rgba(0,0,0,.32)}
.row{display:flex;gap:7px;align-items:center;flex-wrap:wrap}
.row+.row{margin-top:9px}
.lab{font-size:12px;color:#7f8ea8;min-width:64px;flex:none;font-weight:600;letter-spacing:.5px}
.th-b,.chip{cursor:pointer;border:1px solid rgba(148,170,205,.14);background:rgba(255,255,255,.03);color:#b6c3d9;
border-radius:9px;padding:5px 12px;font-size:13px;transition:all .16s ease;white-space:nowrap;
display:inline-flex;align-items:center;justify-content:center;gap:6px;font-family:inherit;line-height:1.45}
.chip.sm{padding:4px 11px;font-size:12.5px;border-radius:999px}
.th-b:hover,.chip:hover{border-color:rgba(246,189,60,.45);color:var(--txt);background:rgba(246,189,60,.06);transform:translateY(-1px)}
.th-b.on{background:linear-gradient(180deg,#ffd164,#e8a21d);border-color:#ffcf5c;color:#261a00;font-weight:700;
box-shadow:inset 0 1px 0 rgba(255,255,255,.5),0 3px 14px rgba(245,185,66,.28);transform:none}
.th-b.lock{opacity:.35}
.th-b.all-btn{margin-left:12px;border-radius:999px}
.chip.on{background:rgba(246,189,60,.13);border-color:rgba(246,189,60,.6);color:var(--gold2);font-weight:600}
/* 主模式切换：实心金突出 */
#modeRow button[data-m]{border-radius:9px;padding:5px 15px;font-size:13px}
#modeRow button[data-m].on{background:linear-gradient(180deg,#ffd164,#e8a21d);border-color:#ffcf5c;color:#261a00;font-weight:700;
box-shadow:0 3px 12px rgba(245,185,66,.22)}
#worldRow .chip{padding:5px 14px;border-radius:9px;font-size:12.5px}
#worldRow .chip.on{border-color:rgba(91,156,248,.6);background:rgba(91,156,248,.14);color:#8cc2ff}
#acctRow .chip span{font-size:11px}
.c-ico{width:18px;height:18px;object-fit:contain;flex:none;filter:drop-shadow(0 1px 2px rgba(0,0,0,.6))}
.c-grid{width:4px;height:4px;flex:none;background:#8ea0bd;box-shadow:6px 0 #8ea0bd,0 6px #8ea0bd,6px 6px #8ea0bd;margin:0 7px 6px 0}
input[type=search]{background:rgba(255,255,255,.04);border:1px solid rgba(148,170,205,.18);color:var(--txt);border-radius:999px;
padding:6px 14px 6px 32px;font-size:12.5px;width:230px;outline:none;font-family:inherit;transition:.18s;
background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='14' height='14' viewBox='0 0 24 24' fill='none' stroke='%238a99b4' stroke-width='2.4' stroke-linecap='round'%3E%3Ccircle cx='11' cy='11' r='7'/%3E%3Cpath d='M20 20l-3.5-3.5'/%3E%3C/svg%3E");
background-repeat:no-repeat;background-position:11px center}
input[type=search]::placeholder{color:#65738c}
input[type=search]:focus{border-color:var(--gold);box-shadow:0 0 0 3px rgba(246,189,60,.14);width:260px}
.hide{display:none!important}

/* ---------- 提示与汇总卡 ---------- */
.imp-note{margin:18px 0 0;padding:12px 16px;border:1px solid rgba(62,207,142,.35);background:linear-gradient(90deg,rgba(62,207,142,.1),rgba(62,207,142,.03));border-radius:12px;font-size:13px;line-height:1.65;color:var(--txt)}
.imp-note.warn{border-color:rgba(246,189,60,.45);background:linear-gradient(90deg,rgba(246,189,60,.1),rgba(246,189,60,.03))}
.imp-note .dim{color:var(--dim)}
.imp-note b{color:var(--gold2)}
.sum{display:grid;grid-template-columns:repeat(auto-fit,minmax(146px,1fr));gap:11px;margin:18px 0 4px}
.card{position:relative;overflow:hidden;background:linear-gradient(180deg,#182233,#131b28);
border:1px solid rgba(148,170,205,.12);border-radius:14px;padding:14px 16px 13px;
box-shadow:0 4px 16px rgba(0,0,0,.2);transition:transform .18s,border-color .18s}
.card::before{content:'';position:absolute;left:0;right:0;top:0;height:2px;
background:linear-gradient(90deg,rgba(246,189,60,.7),rgba(246,189,60,.06))}
.card:nth-child(3n+2)::before{background:linear-gradient(90deg,rgba(228,107,232,.7),rgba(228,107,232,.06))}
.card:nth-child(3n)::before{background:linear-gradient(90deg,rgba(91,156,248,.7),rgba(91,156,248,.06))}
.card:hover{transform:translateY(-2px);border-color:rgba(246,189,60,.28)}
.card .k{font-size:12px;color:#93a3be;display:flex;align-items:center;gap:6px;font-weight:500}
.card .v{font-size:23px;font-weight:750;margin-top:6px;letter-spacing:.3px;color:#f4f7fc;line-height:1.2}
.card .s{font-size:11px;color:#74839d;margin-top:6px;line-height:1.45}
.i{width:16px;height:16px;object-fit:contain;vertical-align:-3px}

/* ---------- 分区与表格 ---------- */
.sec{margin-top:26px}
.sec-h{display:flex;align-items:center;gap:10px;margin-bottom:11px;padding:0 2px}
.sec-h h2{font-size:15.5px;font-weight:700;color:#f3cf75;display:flex;align-items:center;letter-spacing:.5px}
.sec-h h2::before{content:'';display:inline-block;width:4px;height:16px;border-radius:2px;margin-right:9px;
background:linear-gradient(180deg,#ffe08a,#e09d1e);box-shadow:0 0 10px rgba(246,189,60,.35)}
.sec-h span{font-size:11.5px;color:#8ea0bd;background:rgba(255,255,255,.045);border:1px solid rgba(148,170,205,.14);
border-radius:999px;padding:1px 9px}
.sec-h::after{content:'';flex:1;height:1px;background:linear-gradient(90deg,rgba(148,170,205,.14),transparent);margin-left:6px}
.tbl-wrap{overflow-x:auto;border-radius:14px;box-shadow:0 6px 22px rgba(0,0,0,.22)}
table{width:100%;border-collapse:separate;border-spacing:0;background:var(--card);
border:1px solid rgba(148,170,205,.12);border-radius:14px;overflow:hidden}
thead th{background:linear-gradient(180deg,#1d283b,#192232);color:#96a6c2;font-size:11.5px;font-weight:600;letter-spacing:.6px;
text-align:right;padding:11px 12px;border-bottom:1px solid rgba(148,170,205,.16)}
thead th:first-child{text-align:left;padding-left:16px}
thead th.l{text-align:left}
tbody td{padding:9px 12px;border-bottom:1px solid rgba(148,170,205,.055);text-align:right;font-variant-numeric:tabular-nums;font-size:13px;color:#dde6f5}
tbody td:first-child{text-align:left;padding-left:16px}
tbody tr[data-k]{cursor:pointer;transition:background .12s}
tbody tr[data-k]:hover{background:rgba(246,189,60,.045)}
tbody tr[data-k]:hover td:first-child{box-shadow:inset 3px 0 0 var(--gold)}
tbody tr[data-k]:last-child td{border-bottom:none}
/* 保留定宽列对齐，弱化竖线避免网格压迫感 */
table.vt{table-layout:fixed;min-width:990px}
.vt th+th,.vt td+td{border-left:1px solid rgba(148,170,205,.045)}
.mini th+th,.mini td+td{border-left:1px solid rgba(148,170,205,.04)}
thead th.c{text-align:center}
tbody td.c{text-align:center}
tbody td.l{text-align:left}
.nm{display:flex;align-items:center;gap:11px}
.nm img{width:38px;height:38px;object-fit:contain;flex:none;padding:3px;border-radius:10px;
background:linear-gradient(180deg,#26334b,#1b2538);box-shadow:inset 0 0 0 1px rgba(148,170,205,.14),0 2px 6px rgba(0,0,0,.3)}
.nm .t{line-height:1.3;min-width:0}
.nm .t b{font-weight:600;font-size:13.5px;color:#eef3fc}
.nm .t i{display:block;font-style:normal;font-size:11px;color:#7e8da8;margin-top:2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:520px}
.lvp{display:inline-block;background:rgba(255,255,255,.04);border:1px solid rgba(148,170,205,.12);
border-radius:999px;padding:2px 10px;font-size:12px;color:#cfd9ec;white-space:nowrap}
.lvp-sub{color:#7c8ca6;font-size:11px;margin-left:3px}
.cost{color:#f0f5ff;font-weight:500}
.lv{color:var(--dim);font-size:12px}
.bdg{display:inline-block;font-size:10px;padding:1px 7px;border-radius:999px;margin-left:6px;vertical-align:1px;font-weight:600}
.bdg.new{background:rgba(62,207,142,.14);color:var(--new);border:1px solid rgba(62,207,142,.32)}
.bdg.up{background:rgba(91,156,248,.14);color:#7db4ff;border:1px solid rgba(91,156,248,.32)}
.g-ico{width:16px;height:16px;object-fit:contain;vertical-align:-3px;margin-right:4px;
filter:drop-shadow(0 1px 2px rgba(0,0,0,.65))}
tr.sub{background:linear-gradient(90deg,rgba(246,189,60,.12),rgba(246,189,60,.03))}
tr.sub td{background:transparent;border-top:1px solid rgba(246,189,60,.22);border-bottom:none;font-weight:600;color:var(--gold2);cursor:default;padding:10px 12px;font-size:12.5px}
tr.sub:hover td{background:transparent;box-shadow:none}
tr.detail td{background:#0f1724;padding:0;cursor:default;border-bottom:1px solid rgba(246,189,60,.16)}
tr.detail:hover td{background:#0f1724}
.det{padding:16px 18px 20px;box-shadow:inset 3px 0 0 rgba(246,189,60,.55)}
.det h4{font-size:12px;color:#a9b7cf;font-weight:600;margin:4px 0 10px;letter-spacing:.4px}
.strip{display:flex;gap:8px;overflow-x:auto;padding:2px 2px 12px;margin-bottom:10px}
.strip figure{flex:none;text-align:center;background:#151e2e;border:1px solid rgba(148,170,205,.1);border-radius:10px;padding:7px 8px 5px;transition:border-color .15s}
.strip figure:hover{border-color:rgba(246,189,60,.45)}
.strip img{width:48px;height:48px;object-fit:contain}
.strip figcaption{font-size:10.5px;color:#8a99b4;margin-top:3px}
.tbl-scroll{overflow-x:auto;border-radius:11px}
.mini{width:100%;border-collapse:separate;border-spacing:0;border:1px solid rgba(148,170,205,.13);border-radius:11px;overflow:hidden}
.mini th{background:#1a2436;color:#93a3be;font-size:11px;padding:7px 10px;text-align:right;font-weight:600;white-space:nowrap}
.mini th:first-child{text-align:left}
.mini td{padding:5px 10px;font-size:12px;border-top:1px solid rgba(148,170,205,.06);text-align:right;white-space:nowrap;color:#cdd8ec}
.mini td:first-child{text-align:left}
.mini tr.cur{background:linear-gradient(90deg,rgba(246,189,60,.16),rgba(246,189,60,.06))}
.mini tr.cur td{color:#ffd97d;font-weight:600}
.mini tr.cur td:first-child{box-shadow:inset 3px 0 0 var(--gold)}
.empty{text-align:center;color:var(--dim);padding:60px 20px;font-size:13.5px;line-height:2;background:var(--card);
border:1px dashed rgba(148,170,205,.2);border-radius:14px;margin-top:20px}

/* ---------- 我的进度 ---------- */
.lv-in{width:64px;background:#0d1420;border:1px solid rgba(148,170,205,.2);color:#f2f6fd;border-radius:8px;
padding:4px 6px;font-size:13px;font-weight:600;text-align:center;outline:none;font-variant-numeric:tabular-nums;transition:.15s}
.lv-in:focus{border-color:var(--gold);box-shadow:0 0 0 3px rgba(246,189,60,.16)}
.lv-in.done{border-color:rgba(62,207,142,.45);color:var(--new)}
.inpw{display:flex;align-items:center;gap:6px;justify-content:center}
.dim{color:var(--dim);font-size:12px}
tr.done td:first-child b{color:#8b9ab4}
.pbar{width:104px;height:4px;border-radius:99px;background:rgba(255,255,255,.07);margin:6px auto 0;overflow:hidden}
.pbar i{display:block;height:100%;background:linear-gradient(90deg,#e8a21d,#ffd86b);border-radius:99px}
tr.done .pbar i{background:linear-gradient(90deg,#2aa66e,#4ee0a0)}
.stat-chips{display:flex;gap:7px;flex-wrap:wrap;margin-bottom:12px}
.stat-chips span{font-size:11.5px;color:#b7c5dc;background:rgba(255,255,255,.045);border:1px solid rgba(148,170,205,.15);border-radius:999px;padding:3px 11px}
.prog-tip{font-size:12px;color:#8393ad;margin:16px 2px 0;line-height:1.85;background:rgba(255,255,255,.025);
border:1px solid rgba(148,170,205,.1);border-radius:12px;padding:12px 16px}
.prog-tip b{color:#c8d5ea}
.prog-bar{display:flex;height:8px;border-radius:6px;overflow:hidden;background:#1b2432;margin-top:8px;border:1px solid #24304a}
.prog-bar i{display:block;height:100%}

/* ---------- 弹窗与页脚 ---------- */
.paste-mask{position:fixed;inset:0;background:rgba(4,8,15,.72);backdrop-filter:blur(6px);z-index:100;display:flex;align-items:center;justify-content:center;padding:20px}
.paste-box{width:min(740px,100%);background:linear-gradient(180deg,#1a2436,#141d2c);border:1px solid rgba(246,189,60,.28);border-radius:16px;padding:22px;box-shadow:0 24px 70px rgba(0,0,0,.6)}
.paste-box h3{font-size:16px;color:var(--gold2);margin-bottom:8px}
.paste-box p{font-size:12.5px;color:#9aa9c2;line-height:1.75;margin-bottom:10px}
.paste-box code{background:#0d1420;border:1px solid var(--line);border-radius:4px;padding:0 5px;color:#ffd87a}
.paste-box textarea{width:100%;height:230px;background:#0b111c;border:1px solid rgba(148,170,205,.2);color:var(--txt);border-radius:10px;
padding:12px;font:12px/1.5 ui-monospace,Consolas,monospace;resize:vertical;outline:none;white-space:pre;overflow:auto}
.paste-box textarea:focus{border-color:var(--gold)}
.paste-box .acts{display:flex;gap:8px;justify-content:flex-end;margin-top:12px;align-items:center}
.paste-box .perr{flex:1;color:#ff8f8f;font-size:12px;line-height:1.5}
footer{margin-top:40px;padding-top:18px;border-top:1px solid var(--line);color:#7c8aa3;font-size:12px}
.foot-info summary{cursor:pointer;list-style:none;display:inline-flex;align-items:center;gap:8px;color:#9fb0cc;font-size:12.5px;font-weight:600;
padding:6px 14px;border-radius:999px;background:rgba(255,255,255,.04);border:1px solid rgba(148,170,205,.16);user-select:none}
.foot-info summary::-webkit-details-marker{display:none}
.foot-info summary::after{content:'▾';font-size:11px;transition:transform .2s;color:var(--gold)}
.foot-info[open] summary::after{transform:rotate(180deg)}
.foot-body{margin-top:14px;padding:16px 18px;background:rgba(255,255,255,.02);border:1px solid rgba(148,170,205,.09);border-radius:12px;line-height:1.9}
.foot-body b{color:#aebdd6}
.foot-body code{background:#0d1420;border-radius:4px;padding:0 4px}
.foot-bottom{margin-top:14px;color:#58657d;font-size:11.5px;display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px}
@media (max-width:640px){
  .wrap{padding:0 12px}
  .th-b,.chip.sm{padding:4px 9px;font-size:12px}
  #resRow input[type=search]{flex:1;min-width:170px;width:auto}
  .hero .stat{grid-template-columns:repeat(3,minmax(0,1fr))}
  .hero .stat div{padding:7px 8px}
  .hero .stat b{font-size:15px}
}
@media (max-width:1080px){
  .hero-in{flex-wrap:wrap;gap:16px}
  .hero img{width:120px;height:auto;border-radius:12px}
  .hero .stat{margin-left:0;width:100%}
  .hero h1{font-size:22px}
}
"""


HTML = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>部落冲突 TH8–TH19 与夜世界 全量升级数据</title>
<style>__CSS__</style>
</head>
<body>
<div class="hero"><div class="wrap hero-in">
  <img src="__LOGO__" alt="Clash of Clans">
  <div>
    <h1>部落冲突 <b>TH8 → TH19</b> 全量升级数据</h1>
    <p>国际服 · 主世界 TH8–TH19 + 建筑大师基地（夜世界）BH1–BH10 · 逐级费用与用时 · 逐级属性（生命/秒伤/射程）· 我的进度计算器</p>
    <div class="stat" id="heroStat"></div>
  </div>
</div></div>

<div class="ctrl"><div class="wrap">
  <div class="row" id="worldRow"><span class="lab">世界</span>
    <button class="chip sm" data-w="home" title="家乡主世界：TH8–TH19">主世界（家乡）</button>
    <button class="chip sm" data-w="bb" title="建筑大师基地（夜世界）：BH1–BH10，独立数据，不与主世界混淆">建筑大师基地（夜世界）</button>
  </div>
  <div class="row" id="modeRow"><span class="lab">模式</span>
    <button class="chip sm on" data-m="browse">数据表</button>
    <button class="chip sm" data-m="prog">我的进度</button>
    <button class="chip sm" data-m="village" title="导入村庄 JSON 后，这里列出该账号主世界全部项目的当前等级；建筑大师基地（夜世界）的数据自动排除，不混淆">村庄数据</button>
    <span style="flex:1"></span>
    <button class="chip sm" id="btnImport" title="读取游戏内导出的村庄 JSON，或官方 API 生成的 official_xxx.json（也可以把文件直接拖进页面）">导入 JSON（村庄 / 官方 API）</button>
    <button class="chip sm" id="btnPaste" title="把游戏里复制的整段导出文本直接粘贴进来，不用先存成文件">粘贴导入</button>
    <button class="chip sm" id="btnExport" title="把当前填写的进度存成 JSON，换电脑或备份用">导出进度</button>
    <input type="file" id="fileIn" style="display:none">
  </div>
  <div class="row" id="acctRow"><span class="lab">账号</span></div>
  <div class="row" id="thRow"><span class="lab">大本营</span></div>
  <div class="row" id="bldRow"><span class="lab">工人</span></div>
  <div class="row" id="potionRow"><span class="lab">药水</span></div>
  <div class="row" id="catRow"><span class="lab">分类</span></div>
  <div class="row" id="resRow"><span class="lab">资源</span><span class="row" id="resChips" style="gap:8px"></span>
    <span style="flex:1"></span>
    <input type="search" id="q" placeholder="搜索中文 / 英文名称…"></div>
</div></div>

<div class="wrap">
  <div id="impNote" class="imp-note hide"></div>
  <div class="sum" id="sum"></div>
  <div id="body"></div>
  <div class="paste-mask hide" id="pasteMask">
    <div class="paste-box">
      <h3>粘贴导入数据</h3>
      <p>把游戏里「设置 → 更多设置 → 导出数据」复制出来的整段文本粘贴到下面（Ctrl+V）。<code>{</code> 开头、<code>}</code> 结尾即可，前后多点空格/引号也没关系；也可以粘 <code>official_xxx.json</code> 或「导出进度」文件的内容。</p>
      <textarea id="pasteArea" spellcheck="false" placeholder='{"tag":"#XXXXXXXX","timestamp":...,"buildings":[{"data":1000001,"lvl":9}, ...]}'></textarea>
      <div class="acts">
        <span class="perr" id="pasteErr"></span>
        <button class="chip sm" id="pasteCancel">取消</button>
        <button class="chip sm" id="pasteOk" style="border-color:var(--gold);color:var(--gold2);font-weight:700">导入</button>
      </div>
    </div>
  </div>
  <footer>
    <details class="foot-info">
    <summary>数值来源 · 计算口径 · 导入说明</summary>
    <div class="foot-body">
    <b>数值来源</b>：ClashKing 官方解析的客户端静态数据（assets.clashk.ing/static_data），主世界含每个等级的费用、用时、所需大本营，以及生命值 / 秒伤 / 伤害 / 持续时间 / 范围 / 治疗量等战斗属性；<b>建筑大师基地（夜世界）</b> BH1–BH10 的建筑、陷阱、兵种、英雄同样取自该静态数据（village=builderBase），数量与城墙数按建筑大师大本营各级解锁累计；主世界城墙数量取自 Clash of Clans 社区 Wiki 的 NumberAvailable 模板；2026-12-08 新增的铁匠铺 11 级（源数据尚未收录）按 Fandom Wiki 补录。抓取时间 2026-12-01（核对至 2026-12-28）。<br>
    <b>图片</b>：主世界与夜世界的建筑各级外观、兵种/英雄/宠物/法术/装备图标、资源图标均取自 ClashKing 公共资源库（夜世界用建筑大师金币 / 圣水图标）；游戏 Logo 取自官方社区 Wiki。<br>
    <b>计算口径</b>：每行代表「升到该等级」的一次升级；小计 = 单次花费 × 该大本营可建数量；数量按大本营解锁记录累加。法术的「所需大本营」取 max(实验室等级所需大本营, 解锁该法术所需的法术工厂 / 暗黑法术工厂等级所需大本营)——源数据的 required_townhall 只对应实验室等级（所以闪电等 1 级会标成 TH3），已按法术工厂（1 级 TH5 起）与暗黑法术工厂（1 级 TH8 起）修正。兵种 / 法术 / 英雄 / 宠物 / 英雄装备在源数据里的 `upgrade_cost` / `upgrade_time` 是「从本级升到下一级」，已错位一格记到目标等级并保留最高级（否则费用与用时整体提前一级、最高级丢失）；建筑与陷阱的 `build_cost` / `build_time` 是「升到本级」，不做错位；建筑与陷阱数量按大本营自身等级号累计 unlocks（TH8 箭塔 5、TH9 X 连弩 2 等）。夜世界兵种 / 英雄同样错位并保留最高级，等级编号按游戏内从解锁等级起算（如 Beta Minion 3–20 级）。<br>
    <b>多账号</b>：顶部「账号」可添加多个账号，各自独立保存主世界大本营、工人数、各项目等级、导入的村庄快照，以及夜世界的 BH 等级、夜世界进度与夜世界快照；点账号标签切换，「导入」只会写入当前选中的账号。<br>
    <b>村庄数据</b>：导入游戏导出的村庄 JSON 后，主世界与夜世界（buildings2 / traps2 / units2 / heroes2）会分别保存——在「主世界」下看家乡，在「建筑大师基地（夜世界）」下看夜世界，两边各自列出当前等级（同级合并、混级分行列出）、数量、升级中剩余时间、满级/未满，以及继续升到当前大本营上限还需的资源与时间，互不混淆。<br>
    <b>我的进度</b>：主世界填当前等级，按「高于当前、且大本营 ≤ 所选大本营」的等级求和；工期按四条线算：① 工人线（建筑、陷阱、英雄升级都占工人，总工时 ÷ 工人数）；② 实验室（兵种/法术/攻城器械，单线程排队）；③ 宠物小屋（单线程排队，不占工人也不占实验室）；④ 城墙与英雄装备瞬时完成、不占队列；整体完工取最慢的一条。夜世界按两条线：① 工人线（建筑、陷阱、英雄，BH6 起 2 个工人——建筑大师 + 奥托；BH1–5 只有 1 个）；② 星空实验室（兵种，单线程）；城墙与高级各档升级瞬时、不占队列。假设同种建筑当前等级一致。主世界实验室还可在「药水」栏按每周研究药水数量折算（突袭奖章 200 奖章/瓶、每周限 3 瓶；每瓶 24 倍速 1 小时 = 省 23 小时，3 瓶/周约把实验室工期缩短 29%）。<br>
    <b>导入</b>：点「导入 JSON」选文件、把文件拖进页面，或点「粘贴导入」把游戏里复制出来的整段文本直接粘进去（支持 .json / .txt / 无后缀文件，自动去掉 BOM 和 JSON 前后的杂字符）。支持两种内容——① 游戏内导出的村庄数据：自动识别大本营、工人数与各项目当前等级，同时读入 buildings2 / traps2 / units2 / heroes2 作为夜世界数据（正在升级的按完成后 +1 级计；同种建筑等级不一致时按最低等级估算，并在顶部列出差异）；② 官方 API 玩家档案（仓库里 <code>tracker/fetch_official.py</code> 生成）：更新大本营、英雄、兵种/宠物/攻城器械、法术、英雄装备的等级；官方 API 不含建筑、陷阱、城墙等级和工人数，这部分保留原填写内容。「导出进度」会把当前填写内容（含夜世界）存成 JSON。<br>
    <b>资源容量/产量</b>：资源类建筑（圣水收集器、金矿、圣水库、金币库、暗黑重油钻井/储存罐、夜世界的圣水收集器/金矿/储水瓶/储金罐/宝石矿井）的行副标题与逐级明细里显示该等级的单座容量与每小时产量（宝石矿井按每天），数值取自 Clash of Clans Fandom Wiki 资源建筑等级表。<br>
    <b>属性</b>：射程原始值 100 = 1 格；攻击间隔 = 攻击速度 / 1000 秒；速度值为游戏内原始值（越大越快）。<br>
    <b>注意</b>：游戏内版本更新频繁，若与游戏实际不符，以游戏内为准。本页仅供规划参考，与 Supercell 无关。
    </div>
    </details>
    <div class="foot-bottom"><span>Clash of Clans TH8–TH19 &amp; Builder Base BH1–BH10 升级数据与进度规划</span><span>与 Supercell 无关 · 仅供个人规划参考</span></div>
  </footer>
</div>

<script>
const D = __DATA__;
const BB = D.bb;                       // 建筑大师基地（夜世界）独立数据集
const RES_ICON = {
  '金币': D.res.gold, '圣水': D.res.elixir, '暗重油': D.res.dark_elixir, '宝石': D.res.gems
};
const ORE_ICON = { 'shiny_ore': D.res.shiny_ore, 'glowy_ore': D.res.glowy_ore, 'starry_ore': D.res.starry_ore };
const ORE_CN = { shiny_ore:'闪耀', glowy_ore:'流光', starry_ore:'星辉' };
function uri(o){ return o ? 'data:'+o.m+';base64,'+o.b : ''; }
const OREURI = {}; for (const k in ORE_ICON) OREURI[k] = uri(ORE_ICON[k]);
const RESURI = {}; for (const k in RES_ICON) RESURI[k] = uri(RES_ICON[k]);
const RES_MAIN_URI = Object.assign({}, RESURI);
const RES_BB_URI = { '金币': uri(BB.res.gold), '圣水': uri(BB.res.elixir) };
function applyResSet(){
  for (const k in RESURI) delete RESURI[k];
  Object.assign(RESURI, NIGHT ? RES_BB_URI : RES_MAIN_URI);
}

const CATS = ['大本营','防御','陷阱','资源','军队','英雄','宠物','兵种','暗黑兵种','攻城器械','法术','暗黑法术','英雄装备','城墙','其他'];
const BBCATS = ['大本营','防御','陷阱','资源','军队','兵种','英雄','城墙','其他'];
const UNIT_CATS = ['兵种','暗黑兵种','法术','暗黑法术','攻城器械','宠物','英雄','英雄装备'];
const LAB_CATS = ['兵种','暗黑兵种','法术','暗黑法术','攻城器械'];
const PET_CATS = ['宠物'];
const FLEX_CATS = ['英雄装备', '宠物'];  // 升级只受铁匠铺/宠物小屋等级限制，不与大本营逐级绑定
const HERO_CATS = ['英雄'];

function fmt(n){
  if (n==null) return '—';
  if (n>=1e8) return (n/1e8).toFixed(2).replace(/\.?0+$/,'')+' 亿';
  if (n>=1e4) return (n/1e4).toFixed(n>=1e6?0:1).replace(/\.0$/,'')+' 万';
  return n.toLocaleString();
}
function fmtNum(n){ return n==null?'—':n.toLocaleString(); }
function capBits(it, L){
  const b = [];
  if (L && L.cap!=null) b.push('容量 '+fmtNum(L.cap));
  if (L && L.prod!=null) b.push('产量 '+fmtNum(L.prod)+'/'+(it.pu||'时'));
  return b;
}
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

let TH = 8, MODE = 'th', CAT = '全部', RESF = '全部', Q = '', PROG_MODE = false, VILLAGE_MODE = false;
let BUILDERS = 4, POTIONS = 0, PROG = {}, SNAP = null, refocus = null, deb = null;
/* 夜世界（建筑大师基地）独立状态：BH 1–10、夜世界进度、夜世界快照 */
let NIGHT = false, BH = 8, PROGBB = {}, SNAPBB = null;

/* ---------- 多账号：每个账号独立保存 大本营、工人数、各项目等级、导入的村庄快照、夜世界状态 ---------- */
let ACCTS = [], ACT = 0;
function esc(s){ return String(s==null?'':s).replace(/[&<>"]/g, c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])); }
function acct(){ return ACCTS[ACT] || ACCTS[0]; }
function persistAccts(){ try { localStorage.setItem('coc_accts_v2', JSON.stringify({act:ACT, list:ACCTS})); } catch(e){} }
function syncAcct(){ const a = ACCTS[ACT]; if (!a) return; a.th = TH; a.builders = BUILDERS; a.potions = POTIONS; a.prog = PROG; a.snap = SNAP; a.bh = BH; a.prog2 = PROGBB; a.snap2 = SNAPBB; }
function applyAcct(){
  const a = acct(); if (!a) return;
  TH = a.th || 8; BUILDERS = Math.min(6, Math.max(2, a.builders || 4));
  POTIONS = Math.min(3, Math.max(0, Math.round(a.potions || 0)));
  PROG = a.prog || {}; SNAP = a.snap || null;
  BH = Math.min(10, Math.max(1, a.bh || 8)); PROGBB = a.prog2 || {}; SNAPBB = a.snap2 || null;
}
function saveProg(){ syncAcct(); persistAccts(); }
function switchAcct(i){
  if (i === ACT || !ACCTS[i]) return;
  syncAcct(); ACT = i; applyAcct(); persistAccts();
  note('<b>已切换到「' + esc(acct().name) + '」</b>：TH' + TH + ' · ' + BUILDERS + ' 工人 · ' + Object.keys(PROG).length + ' 项已填' + (SNAP ? ' · 已导入村庄数据（' + (SNAP.tag || '无标签') + '）' : ' · 还没导入村庄数据'));
  refreshAll();
}
(function initAccts(){
  try {
    const s = JSON.parse(localStorage.getItem('coc_accts_v2') || 'null');
    if (s && Array.isArray(s.list) && s.list.length){
      ACCTS = s.list; ACT = Math.min(s.list.length - 1, Math.max(0, +s.act || 0));
    }
  } catch(e){}
  if (!ACCTS.length){
    let builders = 4, lv = {};
    try {
      const old = JSON.parse(localStorage.getItem('coc_prog_v1') || 'null');
      if (old){ builders = Math.min(6, Math.max(2, old.builders || 4)); lv = old.lv || {}; }
    } catch(e){}
    ACCTS = [{ id: 1, name: '账号 1', th: 8, builders, prog: lv, snap: null }];
    ACT = 0;
  }
  applyAcct();
})();

/* ---------- 通用 ---------- */
function pickIcon(it, lv){
  const keys = Object.keys(it.icons);
  if (!keys.length) return '';
  if (keys.length === 1) return uri(it.icons[keys[0]]);
  const nums = keys.map(Number).sort((a,b)=>a-b);
  let k = nums[0];
  for (const n of nums) if (n <= lv) k = n;
  return uri(it.icons[String(k)]);
}
function rowsOf(it, th, all){ return it.levels.filter(L => all || (FLEX_CATS.includes(it.cat) ? (L.th||99) <= th : L.th === th)); }
function countOf(it, th){ const c = it.count && it.count[String(th)]; return c || 1; }
function maxLvAt(it, th){ let m = 0; for (const L of it.levels) if ((L.th||99) <= th && L.lv > m) m = L.lv; return m; }
function ITEMS(){ return NIGHT ? BB.items : D.items; }
function CATSOF(){ return NIGHT ? BBCATS : CATS; }
function capNow(){ return NIGHT ? BH : TH; }
function snapNow(){ return NIGHT ? SNAPBB : SNAP; }
function progMap(){ return NIGHT ? PROGBB : PROG; }
function curBuilders(){ return NIGHT ? (BH >= 6 ? 2 : 1) : BUILDERS; }
function resList(){ return NIGHT ? ['全部','金币','圣水'] : ['全部','金币','圣水','暗重油']; }
function curOf(it){ const n = parseInt(progMap()[it.en], 10); return isNaN(n) ? 0 : n; }

/* ---------- 控件 ---------- */
function applyModeUI(){
  const noRes = PROG_MODE || VILLAGE_MODE;
  document.getElementById('bldRow').classList.toggle('hide', !PROG_MODE || NIGHT);
  document.getElementById('potionRow').classList.toggle('hide', !PROG_MODE || NIGHT);
  document.getElementById('resChips').classList.toggle('hide', noRes);
  document.querySelector('#resRow .lab').classList.toggle('hide', noRes);
  document.getElementById('resRow').classList.toggle('hide', VILLAGE_MODE);
  document.getElementById('thRow').classList.toggle('hide', VILLAGE_MODE);
  const rs = document.getElementById('btnReset');
  if (rs) rs.classList.toggle('hide', !PROG_MODE);
}
function renderWorld(){
  document.querySelectorAll('#worldRow button[data-w]').forEach(b=>{
    b.classList.toggle('on', (b.dataset.w === 'bb') === NIGHT);
    b.onclick = ()=>{
      const night = b.dataset.w === 'bb';
      if (night === NIGHT) return;
      NIGHT = night;
      PROG_MODE = false; VILLAGE_MODE = false; MODE = 'th';
      CAT = '全部'; RESF = '全部';
      if (NIGHT && !(BH >= 1)) BH = 8;
      applyResSet();
      refreshAll();
    };
  });
}
function renderMode(){
  document.querySelectorAll('#modeRow button[data-m]').forEach(b=>{
    b.classList.toggle('on', b.dataset.m === (VILLAGE_MODE ? 'village' : (PROG_MODE ? 'prog' : 'browse')));
    b.onclick = ()=>{
      const m = b.dataset.m;
      PROG_MODE = m === 'prog';
      VILLAGE_MODE = m === 'village';
      if (PROG_MODE || VILLAGE_MODE){ MODE = 'th'; }
      if (PROG_MODE){ RESF = '全部'; }
      renderMode(); applyModeUI(); renderTH(); renderRes(); render();
    };
  });
  applyModeUI();
}
function renderTH(){
  const box = document.getElementById('thRow');
  const lab = PROG_MODE ? '我是' : '大本营';
  let h = `<span class="lab">${lab}</span>`;
  if (NIGHT){
    for (let b=1;b<=10;b++) h += `<button class="th-b ${b===BH&&(PROG_MODE||MODE==='th')?'on':''}" data-bh="${b}">BH${b}</button>`;
  } else {
    for (let t=8;t<=19;t++) h += `<button class="th-b ${t===TH&&(PROG_MODE||MODE==='th')?'on':''}" data-th="${t}">TH${t}</button>`;
  }
  if (!PROG_MODE) h += `<button class="th-b all-btn ${MODE==='all'?'on':''}" data-all="1">全部等级表</button>`;
  box.innerHTML = h;
  box.querySelectorAll('button').forEach(b=>b.onclick=()=>{
    if (b.dataset.all){ MODE='all'; }
    else if (b.dataset.bh){ MODE='th'; BH=+b.dataset.bh; }
    else { MODE='th'; TH=+b.dataset.th; }
    syncAcct(); persistAccts(); renderTH(); renderAcct(); render();
  });
}
function renderAcct(){
  const box = document.getElementById('acctRow');
  let h = '<span class="lab">账号</span>';
  ACCTS.forEach((a, i)=>{
    const tip = 'TH' + (a.th || '?') + ' · ' + (a.builders || '?') + ' 工人 · ' + Object.keys(a.prog || {}).length + ' 项已填' + (a.snap ? ' · 已导入村庄 ' + (a.snap.tag || '无标签') : ' · 未导入村庄') + ' ｜ 夜世界 BH' + (a.bh || '?') + (a.snap2 ? ' · 已导入夜世界' : ' · 未导入夜世界');
    h += `<button class="chip sm ${i===ACT?'on':''}" data-i="${i}" title="${esc(tip)}">${esc(a.name)} <span style="opacity:.65;font-weight:400">TH${a.th || '?'}·${a.builders || '?'}工</span></button>`;
  });
  h += `<span style="flex:1"></span>`;
  h += `<button class="chip sm" id="acctAdd" title="添加一个账号：大本营、工人数、进度和导入的村庄数据各自独立保存">＋ 添加账号</button>`;
  h += `<button class="chip sm" id="acctRename" title="给当前账号改名">改名</button>`;
  if (ACCTS.length > 1) h += `<button class="chip sm" id="acctDel" title="删除当前账号（进度和导入的村庄数据一起清掉）">删除</button>`;
  box.innerHTML = h;
  box.querySelectorAll('button[data-i]').forEach(b=> b.onclick = ()=> switchAcct(+b.dataset.i));
  const add = document.getElementById('acctAdd');
  if (add) add.onclick = ()=>{
    syncAcct();
    const a = { id: Date.now(), name: '账号 ' + (ACCTS.length + 1), th: TH, builders: BUILDERS, potions: 0, prog: {}, snap: null, bh: BH, prog2: {}, snap2: null };
    ACCTS.push(a); ACT = ACCTS.length - 1; applyAcct(); persistAccts(); refreshAll();
    note('<b>已新建「' + esc(a.name) + '」</b>：当前 TH' + TH + ' · ' + BUILDERS + ' 工人。把该号的村庄数据导入进来，或切到「我的进度」手动改大本营和工人数。');
  };
  const ren = document.getElementById('acctRename');
  if (ren) ren.onclick = ()=>{
    const a = acct();
    const v = (prompt('账号名称（例如：大号 / 8本小号）', a.name) || '').trim();
    if (!v) return;
    a.name = v.slice(0, 20); persistAccts(); renderAcct();
  };
  const del = document.getElementById('acctDel');
  if (del) del.onclick = ()=>{
    const a = acct();
    if (!confirm('删除账号「' + a.name + '」？它的进度和导入的村庄数据会一起清掉。')) return;
    syncAcct(); ACCTS.splice(ACT, 1); ACT = Math.max(0, ACT - 1); applyAcct(); persistAccts(); refreshAll();
  };
}
function renderBuilders(){
  const box = document.getElementById('bldRow');
  let h = '<span class="lab">工人</span>';
  // 工人上限 6：5 座工人小屋 + B.O.B 控制小屋（第 6 个，夜世界解锁）
  for (let i=2;i<=6;i++) h += `<button class="chip sm ${i===BUILDERS?'on':''}" data-b="${i}" title="${i===6?'5 座工人小屋 + B.O.B 小屋（第 6 个工人）':''}">${i}</button>`;
  h += `<span style="flex:1"></span><button class="chip sm" id="btnReset" title="清空已填等级">清零</button>`;
  box.innerHTML = h;
  box.querySelectorAll('button[data-b]').forEach(b=>b.onclick=()=>{ BUILDERS=+b.dataset.b; syncAcct(); persistAccts(); renderBuilders(); renderAcct(); render(); });
  const rs = document.getElementById('btnReset');
  if (rs) rs.onclick = ()=>{ if (confirm('清空所有已填的当前等级？')){ PROG = {}; saveProg(); render(); } };
}
function renderPotions(){
  const box = document.getElementById('potionRow');
  if (!box) return;
  let h = '<span class="lab">药水</span>';
  for (const [n, t] of [[0,'不用'],[1,'1 瓶/周'],[2,'2 瓶/周'],[3,'3 瓶/周']])
    h += `<button class="chip sm ${POTIONS===n?'on':''}" data-p="${n}" title="每周用突袭奖章兑换的研究药水数量（200 奖章/瓶，每周限 3 瓶）">${t}</button>`;
  h += `<span class="dim" style="margin-left:6px">研究药水：200 奖章/瓶 · 每周限 3 瓶 · 1 瓶 = 实验室 24 倍速 1 小时（省 23 小时）</span>`;
  box.innerHTML = h;
  box.querySelectorAll('button[data-p]').forEach(b=>b.onclick=()=>{
    POTIONS = +b.dataset.p; syncAcct(); persistAccts(); renderPotions(); render();
  });
}
function renderCat(){
  const box = document.getElementById('catRow');
  let h = '<span class="lab">分类</span>';
  const all = ['全部', ...CATSOF()];
  const catIc = {};
  for (const it of ITEMS()) if (!catIc[it.cat] && it.icons && Object.keys(it.icons).length) catIc[it.cat] = pickIcon(it, it.levels.length ? it.levels[it.levels.length-1].lv : 1);
  for (const c of all) {
    const ic = c === '全部' ? '<i class="c-grid"></i>' : (catIc[c] ? `<img class="c-ico" src="${catIc[c]}" alt="">` : '');
    h += `<button class="chip sm ${c===CAT?'on':''}" data-c="${c}">${ic}${c}</button>`;
  }
  box.innerHTML = h;
  box.querySelectorAll('button').forEach(b=>b.onclick=()=>{ CAT=b.dataset.c; renderCat(); render(); });
}
function renderRes(){
  const box = document.getElementById('resChips');
  let h = '';
  for (const c of resList()) {
    const ic = RESURI[c] ? `<img class="g-ico" src="${RESURI[c]}">` : '';
    h += `<button class="chip sm ${c===RESF?'on':''}" data-r="${c}">${ic}${c}</button>`;
  }
  box.innerHTML = h;
  box.querySelectorAll('button').forEach(b=>b.onclick=()=>{ RESF=b.dataset.r; renderRes(); render(); });
}

/* ---------- 浏览模式 ---------- */
function renderBrowseSum(rows){
  let g=0,e=0,d=0,t=0,lab=0,pet=0,n=0;
  for (const r of rows){
    const c = r.L.cost * r.cnt;
    if (r.L.res==='金币') g += c;
    else if (r.L.res==='圣水') e += c;
    else if (r.L.res==='暗重油') d += c;
    if (r.L.time) t += r.L.time * r.cnt;
    if (PET_CATS.includes(r.it.cat)) pet += (r.L.time||0)*r.cnt;
    else if (LAB_CATS.includes(r.it.cat)) lab += (r.L.time||0)*r.cnt;
    n++;
  }
  const wT = Math.max(0, t - lab - pet);
  const WB = curBuilders();
  const card = (k,v,s,ic)=>`<div class="card"><div class="k">${ic||''}${k}</div><div class="v">${v}</div><div class="s">${s}</div></div>`;
  let html = '';
  html += card('金币合计', fmt(g), NIGHT ? '建筑大师金币 · 按数量计算' : '按可建数量计算', RESURI['金币']?`<img class="i" src="${RESURI['金币']}">`:'');
  html += card(NIGHT ? '圣水合计' : '圣水合计', fmt(e), NIGHT ? '建筑大师圣水 · 按数量计算' : '按可建数量计算', RESURI['圣水']?`<img class="i" src="${RESURI['圣水']}">`:'');
  if (!NIGHT) html += card('暗黑重油合计', fmt(d), '按可建数量计算', RESURI['暗重油']?`<img class="i" src="${RESURI['暗重油']}">`:'');
  html += card('工人线工时', (wT/1440).toFixed(1)+' 天', `${NIGHT ? '建筑/陷阱/英雄' : '含英雄'} · ${WB} 工人约 ${Math.ceil(wT/(1440*WB))} 天`);
  html += card(NIGHT ? '星空实验室工时' : '实验室工时', (lab/1440).toFixed(1)+' 天', '单线程总时长');
  if (pet) html += card('宠物小屋', (pet/1440).toFixed(1)+' 天', '单线程总时长');
  html += card('升级项', n+' 项', MODE==='all'?'全部等级':(NIGHT?'当前 BH':'当前大本营'));
  document.getElementById('sum').innerHTML = html;
}

function renderBrowse(){
  const all = MODE === 'all';
  const CAP = capNow();
  const byCat = new Map();
  for (const it of ITEMS()){
    if (CAT !== '全部' && it.cat !== CAT) continue;
    if (Q && !(it.cn.includes(Q) || it.en.toLowerCase().includes(Q.toLowerCase()))) continue;
    const rows = rowsOf(it, CAP, all).filter(L=> RESF==='全部' ? true : L.res===RESF);
    if (!rows.length) continue;
    if (!byCat.has(it.cat)) byCat.set(it.cat, []);
    byCat.get(it.cat).push({it, rows});
  }
  renderBrowseSum([].concat(...[...byCat.values()].map(g=>g.flatMap(x=>x.rows.map(L=>({L, it:x.it, cnt: all?1:countOf(x.it,CAP)}))))));
  if (!byCat.size){
    document.getElementById('body').innerHTML = '<div class="empty">这个筛选条件下没有升级项</div>';
    return;
  }
  let html = '';
  for (const cat of CATSOF()){
    if (!byCat.has(cat)) continue;
    const list = byCat.get(cat);
    let sumG=0,sumE=0,sumD=0,sumT=0;
    const body = [];
    for (const {it, rows} of list){
      const cnt = all ? 1 : countOf(it, CAP);
      const minTh = Math.min(...it.levels.filter(L=>L.th).map(L=>L.th));
      const isNew = minTh === CAP && MODE === 'th';
      /* 单座（单个）费用/时间：同 TH 可升多级时，累加该 TH 下的各级；再 × 数量得小计 */
      let uG=0,uE=0,uD=0,uT=0;
      for (const L of rows){
        const c = (L.cost||0);
        if (L.res==='金币') uG+=c; else if (L.res==='圣水') uE+=c; else if (L.res==='暗重油') uD+=c;
        uT += (L.time||0);
      }
      const subG=uG*cnt, subE=uE*cnt, subD=uD*cnt, subT=uT*cnt;
      sumG+=subG; sumE+=subE; sumD+=subD; sumT+=subT;
      const maxLv = Math.max(...rows.map(r=>r.lv));
      const ic = pickIcon(it, maxLv);
      const badge = UNIT_CATS.includes(it.cat) ? '' : (isNew ? '<span class="bdg new">新增</span>' : '');
      const st0 = (UNIT_CATS.includes(it.cat) || rows[0].lv === 1) ? rows[0].lv : rows[0].lv - 1;
      const lvTxt = rows.length === 1
        ? (rows[0].lv === 1 ? 'Lv 1' : `Lv ${rows[0].lv-1} → ${rows[0].lv}`)
        : `Lv ${st0} → ${rows[rows.length-1].lv}`;
      const topL = rows[rows.length-1];
      const bits = [];
      if (it.s && it.s.housing_space) bits.push('占'+it.s.housing_space+'格');
      if (topL.hp!=null) bits.push('生命 '+topL.hp);
      if (topL.dps!=null) bits.push(topL.dps<0 ? '治疗 '+(-topL.dps) : '秒伤 '+topL.dps);
      if (topL.dmg!=null) bits.push('伤害 '+topL.dmg);
      bits.push(...capBits(it, topL));
      const hs = bits.length ? ' · ' + bits.join(' · ') : '';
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
        trs = `<tr data-k="${it.en}"><td><div class="nm"><img src="${ic}"><div class="t"><b>${it.cn}${badge}</b><i>${it.en}${hs}</i></div></div></td>
          <td class="lv c"><span class="lvp">${lvTxt}</span></td>${cell(r)}<td class="c">${MODE==='all'?'TH'+r.th:cnt}</td>
          <td class="cost">${fmt((r.cost||0)*cnt)}</td><td>${fmtT((r.time||0)*cnt)}</td></tr>`;
      } else {
        const isOre = it.cat === '英雄装备';
        const uMax = Math.max(uG,uE,uD);
        const uMr = uG>=uE && uG>=uD ? '金币' : (uE>=uD?'圣水':'暗重油');
        const uIc = isOre ? '' : (RESURI[uMr] ? `<img class="g-ico" src="${RESURI[uMr]}">` : '');
        const costTxt = isOre ? '<span style="color:#8c9ab0;font-size:12px">矿石 · 见明细</span>' : uIc+fmt(uMax);
        const totTxt = isOre ? '<span style="color:#8c9ab0;font-size:12px">见明细</span>' : uIc+fmt(uMax*(all?1:cnt));
        trs = `<tr data-k="${it.en}"><td><div class="nm"><img src="${ic}"><div class="t"><b>${it.cn}${badge}</b><i>${it.en}${hs}</i></div></div></td>
          <td class="lv c"><span class="lvp">${lvTxt}</span> <span class="lvp-sub">${rows.length} 级</span></td>
          <td class="cost">${costTxt}</td><td>${fmtT(uT)}</td><td class="c">${MODE==='all'?'—':cnt}</td>
          <td class="cost">${totTxt}</td><td>${fmtT(subT)}</td></tr>`;
      }
      body.push(trs);
    }
    const money = [['金币',sumG],['圣水',sumE],['暗重油',sumD]].filter(x=>x[1]>0)
      .map(x=>`${RESURI[x[0]]?`<img class="g-ico" src="${RESURI[x[0]]}">`:''}${fmt(x[1])}`).join(' / ') || '—';
    body.push(`<tr class="sub"><td>${cat} 小计</td><td></td><td></td><td></td><td></td><td>${money}</td><td>${fmtT(sumT)}</td></tr>`);
    const flexTip = (!all && FLEX_CATS.includes(cat)) ? `<span title="这类升级只受铁匠铺 / 宠物小屋等级限制，不随大本营逐级解锁">可达全段</span>` : '';
    html += `<div class="sec"><div class="sec-h"><h2>${cat}</h2><span>${list.length} 项</span>${flexTip}</div>
      <div class="tbl-wrap"><table class="vt"><colgroup><col><col style="width:146px"><col style="width:156px"><col style="width:128px"><col style="width:70px"><col style="width:156px"><col style="width:124px"></colgroup>
      <thead><tr><th>项目</th><th class="c">等级</th><th>费用</th><th>时间</th><th class="c">数量</th><th>小计</th><th>总时间</th></tr></thead>
      <tbody>${body.join('')}</tbody></table></div></div>`;
  }
  document.getElementById('body').innerHTML = html;
  bindRows();
}

/* ---------- 我的进度 ---------- */
function remain(it, th){
  const cur = curOf(it), cnt = countOf(it, th), maxLv = maxLvAt(it, th);
  const r = {g:0,e:0,d:0,t:0,n:0,left:0,maxLv,cnt,ore:{shiny_ore:0,glowy_ore:0,starry_ore:0}};
  for (const L of it.levels){
    if ((L.th||99) > th || L.lv <= cur) continue;
    r.left++; r.n++;
    if (L.ore) for (const k in r.ore) if (L.ore[k]) r.ore[k] += L.ore[k]*cnt;
    const c = (L.cost||0) * cnt;
    if (L.res==='金币') r.g+=c; else if (L.res==='圣水') r.e+=c; else if (L.res==='暗重油') r.d+=c;
    r.t += (L.time||0) * cnt;
  }
  return r;
}
function costMix(r){
  const p = [];
  if (r.g) p.push(`${RESURI['金币']?`<img class="g-ico" src="${RESURI['金币']}">`:''}${fmt(r.g)}`);
  if (r.e) p.push(`${RESURI['圣水']?`<img class="g-ico" src="${RESURI['圣水']}">`:''}${fmt(r.e)}`);
  if (r.d) p.push(`${RESURI['暗重油']?`<img class="g-ico" src="${RESURI['暗重油']}">`:''}${fmt(r.d)}`);
  if (!p.length){
    const o = [];
    for (const k in r.ore) if (r.ore[k]) o.push(`${OREURI[k]?`<img class="g-ico" src="${OREURI[k]}">`:''}${fmtNum(r.ore[k])}`);
    if (o.length) return o.join(' ');
  }
  return p.length ? p.join('&nbsp; ') : '—';
}
function progTotals(){
  let g=0,e=0,d=0,w=0,lab=0,hero=0,pet=0,n=0,items=0;
  const CAP = capNow();
  const ore={shiny_ore:0,glowy_ore:0,starry_ore:0};
  for (const it of ITEMS()){
    if (!maxLvAt(it,CAP)) continue;
    const r = remain(it, CAP);
    g+=r.g; e+=r.e; d+=r.d; n+=r.n;
    for (const k in ore) ore[k]+=r.ore[k];
    if (PET_CATS.includes(it.cat)) pet+=r.t;
    else if (LAB_CATS.includes(it.cat)) lab+=r.t;
    else if (HERO_CATS.includes(it.cat)) hero+=r.t;
    else w+=r.t;
    if (r.left) items++;
  }
  return {g,e,d,w,lab,hero,pet,n,ore,items};
}
/* 研究药水：24 倍速 1 小时 = 1 瓶省 23 小时（1380 分钟）；每周从突袭奖章商店最多买 3 瓶（200 奖章/瓶）。
   按每周 7 天的稳态折算：日历时间 T 内实验室实际推进 T + 23h × 瓶数 × (T / 7天)。 */
function labAfterPotions(labMin, potions){
  if (!potions || !(labMin > 0)) return labMin || 0;
  return labMin * (7*1440) / (7*1440 + potions * 23 * 60);
}
function renderProgSum(){
  const T = progTotals();
  const WB = curBuilders();
  const bT = T.w + T.hero;                                    // 建筑/陷阱 + 英雄，都占工人
  const dW = bT/(1440*WB), rawLab = T.lab/1440, dP = T.pet/1440;  // 工人并行；实验室、宠物小屋各自单线程
  const dL = NIGHT ? rawLab : labAfterPotions(T.lab, POTIONS)/1440;  // 主世界实验室可按每周研究药水折算
  const saved = rawLab - dL;
  const eta = Math.max(dW, dL, dP);
  const bn = !eta ? '' : (eta === dL ? (NIGHT ? '星空实验室' : '实验室') + (!NIGHT && POTIONS && T.lab ? '（含药水）' : '')
    : (eta === dW ? '工人线' : '宠物小屋'));
  const dt = new Date(Date.now() + eta*86400000);
  const dtxt = (dt.getMonth()+1)+' 月 '+dt.getDate()+' 日';
  const card = (k,v,s,ic)=>`<div class="card"><div class="k">${ic||''}${k}</div><div class="v">${v}</div><div class="s">${s}</div></div>`;
  let html = '';
  html += card('剩余金币', fmt(T.g), NIGHT ? '建筑大师金币' : '按当前进度计算', RESURI['金币']?`<img class="i" src="${RESURI['金币']}">`:'');
  html += card('剩余圣水', fmt(T.e), NIGHT ? '建筑大师圣水' : '按当前进度计算', RESURI['圣水']?`<img class="i" src="${RESURI['圣水']}">`:'');
  if (!NIGHT) html += card('剩余暗黑重油', fmt(T.d), '按当前进度计算', RESURI['暗重油']?`<img class="i" src="${RESURI['暗重油']}">`:'');
  html += card('工人线工时', (bT/1440).toFixed(1)+' 天', `${WB} 工人并行 ≈ ${Math.ceil(dW)} 天 · 含英雄 ${(T.hero/1440).toFixed(1)} 天`);
  if (NIGHT){
    html += card('星空实验室', rawLab.toFixed(1)+' 天', '单线程 · 与工人并行');
  } else {
    const dL3 = labAfterPotions(T.lab, 3)/1440;
    const hint3 = rawLab > 0 ? `3 瓶/周 → ${dL3.toFixed(1)} 天（省 ${(rawLab-dL3).toFixed(1)} 天）` : '单线程 · 与工人并行';
    if (POTIONS > 0 && T.lab > 0){
      html += card('实验室（含药水）', dL.toFixed(1)+' 天', `每周 ${POTIONS} 瓶 · 原 ${rawLab.toFixed(1)} 天，省 ${saved.toFixed(1)} 天`);
    } else {
      html += card('实验室', rawLab.toFixed(1)+' 天', '单线程 · ' + hint3);
    }
  }
  if (!NIGHT) html += card('宠物小屋', (T.pet/1440).toFixed(1)+' 天', T.pet ? '单线程 · 不占工人与实验室' : '暂无宠物升级');
  html += card('预计完工', eta ? ('≈ '+Math.ceil(eta)+' 天') : '已满级', eta ? dtxt + (bn ? ' · 瓶颈：' + bn : '') : '没有待升级项');
  html += card('待升级档数', T.n+' 档', T.items+' 个项目未满');
  document.getElementById('sum').innerHTML = html;
}
function renderProg(){
  const CAP = capNow();
  const byCat = new Map();
  for (const it of ITEMS()){
    if (CAT !== '全部' && it.cat !== CAT) continue;
    if (Q && !(it.cn.includes(Q) || it.en.toLowerCase().includes(Q.toLowerCase()))) continue;
    if (!maxLvAt(it, CAP)) continue;
    if (!byCat.has(it.cat)) byCat.set(it.cat, []);
    byCat.get(it.cat).push(it);
  }
  renderProgSum();
  if (!byCat.size){
    document.getElementById('body').innerHTML = '<div class="empty">这个筛选条件下没有可升级项目</div>';
    return;
  }
  let html = '';
  for (const cat of CATSOF()){
    if (!byCat.has(cat)) continue;
    const list = byCat.get(cat);
    const body = [];
    let sg=0,se=0,sd=0,st=0,sn=0,left=0;
    for (const it of list){
      const r = remain(it, CAP);
      const maxLv = r.maxLv, cur = Math.min(curOf(it), maxLv);
      const ic = pickIcon(it, cur || maxLv);
      const Lstat = cur ? it.levels.find(L=>L.lv === cur) : null;
      const cbits = capBits(it, Lstat);
      const hs = cbits.length ? ' · ' + cbits.join(' · ') : '';
      sg+=r.g; se+=r.e; sd+=r.d; st+=r.t; sn+=r.n;
      if (r.left) left++;
      body.push(`<tr data-k="${it.en}" class="${r.left?'':'done'}">
        <td><div class="nm"><img src="${ic}"><div class="t"><b>${it.cn}</b><i>${it.en}${hs}</i></div></div></td>
        <td class="c"><div class="inpw"><input class="lv-in ${r.left?'':'done'}" type="number" inputmode="numeric" data-en="${it.en}" min="0" max="${maxLv}" value="${cur}"><span class="dim">/ ${maxLv}</span></div><div class="pbar"><i style="width:${maxLv?Math.min(100,Math.round(cur/maxLv*100)):0}%"></i></div></td>
        <td class="cost">${r.left?costMix(r):'<span class="dim">已满</span>'}</td>
        <td class="rt">${r.left?fmtT(r.t):'<span class="dim">—</span>'}</td>
      </tr>`);
    }
    const money = [['金币',sg],['圣水',se],['暗重油',sd]].filter(x=>x[1]>0)
      .map(x=>`${RESURI[x[0]]?`<img class="g-ico" src="${RESURI[x[0]]}">`:''}${fmt(x[1])}`).join(' ' + ' / ') || '—';
    body.push(`<tr class="sub"><td>${cat} 小计</td><td class="c">${left} 项未满</td><td>${money}</td><td>${fmtT(st)}</td></tr>`);
    html += `<div class="sec"><div class="sec-h"><h2>${cat}</h2><span>${list.length} 项</span></div>
      <div class="tbl-wrap"><table class="vt"><colgroup><col><col style="width:172px"><col style="width:180px"><col style="width:146px"></colgroup>
      <thead><tr><th>项目</th><th class="c">当前 / 满级</th><th>剩余资源</th><th>剩余时间</th></tr></thead>
      <tbody>${body.join('')}</tbody></table></div></div>`;
  }
  if (NIGHT){
    const nb = curBuilders();
    html += `<div class="prog-tip">夜世界两条队列并行，完工取最慢的一条：<b>工人线</b>——建筑、陷阱、英雄升级都占工人，${nb === 2 ? 'BH6 起有 2 个工人（建筑大师 + 奥托）' : 'BH1–5 只有 1 个工人（建筑大师）'}，当前 BH${BH} 共 ${nb} 个工人并行，总工时 ÷ ${nb}；<b>星空实验室</b>——兵种单线程排队（总时长就是剩余天数）。城墙与部分即时升级瞬时完成、不占队列。同种建筑按统一等级估算。</div>`;
  } else {
    html += `<div class="prog-tip">三条队列并行，完工取最慢的一条：<b>工人线</b>——建筑、陷阱、英雄升级都占工人，共 ${BUILDERS} 个工人并行，总工时 ÷ ${BUILDERS}；<b>实验室</b>——兵种/法术/攻城器械单线程排队（总时长就是剩余天数）；<b>宠物小屋</b>——宠物单线程排队，不占工人也不占实验室。城墙与英雄装备升级瞬时完成、不占任何队列。同种建筑按统一等级估算（你有 4 座加农炮，只有 1 座没升满时，填平均等级会更接近实际）。<br><b>实验室加速</b>：实验室只能单线程排队，加工人也没用；可以靠突袭奖章商店的研究药水（200 奖章/瓶、每周限 3 瓶 = 每周 600 奖章）压缩——每瓶让实验室 24 倍速 1 小时 = 省 23 小时，3 瓶/周每周省 69 小时，约把实验室工期缩短 29%。用上方「药水」栏切换按每周几瓶折算。</div>`;
  }
  document.getElementById('body').innerHTML = html;
  bindRows();
}

/* ---------- 村庄数据（导入的村庄快照；主世界 / 夜世界各自独立） ---------- */
function snapLvSet(it){
  const set = {};
  const SN = snapNow();
  if (!SN || !SN.items) return set;
  const sp = SN.items.find(x => x.en === it.en);
  if (sp) for (const r of sp.rows) set[r.lv] = 1;
  return set;
}
function snapRemain(it, rows, th){
  const r = {g:0,e:0,d:0,t:0,n:0,nw:0,left:0,ore:{shiny_ore:0,glowy_ore:0,starry_ore:0}};
  // 大本营的“TH 上限”就是当前大本营本身（游戏数据里 TH9 的 required_townhall=8 表示能从 TH8 升上去，不算 TH8 的满级）
  const cap = it.cat === '大本营' ? Math.min(th, maxLvAt(it, th)) : maxLvAt(it, th);
  for (const row of rows){
    const cur = row.lv + (row.timer ? 1 : 0), cnt = row.cnt || 1;
    for (const L of it.levels){
      if ((L.th||99) > th || L.lv > cap || L.lv <= cur) continue;
      r.left++; r.n++; r.nw += cnt;
      if (L.ore) for (const k in r.ore) if (L.ore[k]) r.ore[k] += L.ore[k]*cnt;
      const c = (L.cost||0)*cnt;
      if (L.res==='金币') r.g+=c; else if (L.res==='圣水') r.e+=c; else if (L.res==='暗黑重油') r.d+=c;
      r.t += (L.time||0)*cnt;
    }
  }
  return r;
}
function renderVillage(){
  const sumEl = document.getElementById('sum'), bodyEl = document.getElementById('body');
  const s = snapNow();
  const UNIT = NIGHT ? 'BH' : 'TH';
  if (!s || !s.items || !s.items.length){
    sumEl.innerHTML = '';
    bodyEl.innerHTML = NIGHT
      ? '<div class="empty">当前账号还没有导入夜世界（建筑大师基地）数据。<br>点上方「导入 JSON」或「粘贴导入」，把游戏里「设置 → 更多设置 → 导出数据」复制出来的内容导进来即可（其中的 buildings2 / traps2 / units2 / heroes2 会自动归到夜世界）。<br><span class="dim">夜世界数据与主世界完全分开保存；顶栏「世界 → 主世界（家乡）」可查看主世界村庄数据。</span></div>'
      : '<div class="empty">当前账号还没有导入村庄数据。<br>点上方「导入 JSON」或「粘贴导入」，把游戏里「设置 → 更多设置 → 导出数据」复制出来的内容导进来。<br><span class="dim">只统计主世界（家乡）数据；建筑大师基地（夜世界）的数据会单独保存，切到顶栏「世界 → 建筑大师基地（夜世界）」查看。</span></div>';
    return;
  }
  const all = [];
  let nItems = 0, nDone = 0, nLeft = 0, nUp = 0, nUpDone = 0, nRemain = 0;
  for (const sp of s.items){
    const it = ITEMS().find(x => x.en === sp.en);
    if (!it) continue;
    const mx = it.cat === '大本营' ? Math.min(s.th, maxLvAt(it, s.th)) : maxLvAt(it, s.th);
    if (!mx) continue;
    all.push({it, sp, r: snapRemain(it, sp.rows, s.th), mx});
  }
  for (const x of all){
    nItems++;
    const up = x.sp.rows.some(q=>q.timer);
    if (up){ nUp++; if (!x.r.left) nUpDone++; }
    if (!x.r.left) nDone++;
    else { nLeft++; nRemain += (x.r.nw || 0); }
  }
  const imp = s.importedAt ? new Date(s.importedAt) : null;
  const impTxt = imp ? (imp.getMonth()+1) + '-' + imp.getDate() + ' ' + String(imp.getHours()).padStart(2,'0') + ':' + String(imp.getMinutes()).padStart(2,'0') + ' 导入' : '';
  const card = (k,v,sub)=>`<div class="card"><div class="k">${k}</div><div class="v">${v}</div><div class="s">${sub}</div></div>`;
  let out = '';
  out += card(NIGHT ? '建筑大师大本营' : '大本营', UNIT + s.th, (s.tag || '无标签') + (impTxt ? ' · ' + impTxt : ''));
  if (NIGHT) out += card('工人', (s.th >= 6 ? 2 : 1) + ' 人', s.th >= 6 ? '建筑大师 + 奥托（BH6 起）' : 'BH1–5 只有建筑大师');
  else out += card('工人', s.builders + ' 人', s.builders >= 6 ? '5 座工人小屋 + B.O.B 小屋' : '工人小屋数量');
  out += card(NIGHT ? '夜世界项目' : '村庄项目', nItems + ' 项', NIGHT ? '建筑 / 陷阱 / 城墙 / 兵种 / 英雄等' : '主世界建筑 / 陷阱 / 城墙 / 兵种 / 法术 / 英雄等');
  out += card('升级中', nUp + ' 项', nUp ? '剩余时间见各行状态' : '当前没有在建项目');
  out += card('已满级', nDone + ' 项', '已达到 ' + UNIT + s.th + ' 上限' + (nUpDone ? '（含 ' + nUpDone + ' 项升级中）' : ''));
  out += card('未满级', nLeft + ' 项', '还有等级要升的项目（按种类算）');
  out += card('待升级', nRemain + ' 档', '按数量累计 · 升 1 级减对应数量');
  sumEl.innerHTML = out;

  const cats = new Map();
  for (const x of all){
    const it = x.it;
    if (CAT !== '全部' && it.cat !== CAT) continue;
    if (Q && !(it.cn.includes(Q) || it.en.toLowerCase().includes(Q.toLowerCase()))) continue;
    if (!cats.has(it.cat)) cats.set(it.cat, []);
    cats.get(it.cat).push(x);
  }
  if (!cats.size){
    bodyEl.innerHTML = '<div class="empty">这个筛选条件下没有项目</div>';
    return;
  }
  let html = '';
  for (const cat of CATSOF()){
    if (!cats.has(cat)) continue;
    const list = cats.get(cat);
    const body = [];
    let sg=0,se=0,sd=0,st=0,leftN=0;
    for (const {it, sp, r, mx} of list){
      sg+=r.g; se+=r.e; sd+=r.d; st+=r.t;
      if (r.left) leftN++;
      const rows = sp.rows.slice().sort((a,b)=>a.lv-b.lv);
      const ic = pickIcon(it, Math.max(...rows.map(q=>q.lv)));
      const cnt = rows.reduce((a,q)=>a+(q.cnt||1),0);
      const multi = sp.rows.length > 1;
      const lvTxt = rows.map(q=>`Lv${q.lv}${q.timer?`<span class="bdg up">→Lv${q.lv+1}</span>`:''}${multi?` ×${q.cnt||1}`:''}`).join('，');
      const ups = rows.filter(q=>q.timer);
      let stTxt;
      if (ups.length){
        const mn = Math.min(...ups.map(q=>q.timer));
        stTxt = `<span class="bdg up">升级中</span>${ups.length>1?' '+ups.length+' 项 ·':''} 剩 ${fmtT(mn/60)}` +
          (!r.left ? ' <span class="bdg new">完成后满级</span>' : '');
      } else if (!r.left) stTxt = '<span class="bdg new">已满级</span>';
      else stTxt = `可升 <span class="dim">${r.n} 档</span>`;
      body.push(`<tr data-k="${it.en}" class="${r.left?'':'done'}">
        <td><div class="nm"><img src="${ic}"><div class="t"><b>${it.cn}</b><i>${it.en} · 上限 Lv${mx}</i></div></div></td>
        <td class="c">${lvTxt}</td>
        <td class="c">${cnt}</td>
        <td class="l">${stTxt}</td>
        <td class="cost">${r.left?costMix(r):'<span class="dim">—</span>'}</td>
        <td>${r.left?fmtT(r.t):'<span class="dim">—</span>'}</td>
      </tr>`);
    }
    const money = [['金币',sg],['圣水',se],['暗重油',sd]].filter(x=>x[1]>0)
      .map(x=>`${RESURI[x[0]]?`<img class="g-ico" src="${RESURI[x[0]]}">`:''}${fmt(x[1])}`).join(' / ') || '—';
    body.push(`<tr class="sub"><td>${cat} 小计</td><td class="c"></td><td class="c"></td><td class="l">${leftN} 项未满</td><td>${money}</td><td>${fmtT(st)}</td></tr>`);
    html += `<div class="sec"><div class="sec-h"><h2>${cat}</h2><span>${list.length} 项</span></div>
      <div class="tbl-wrap"><table class="vt"><colgroup><col><col style="width:190px"><col style="width:74px"><col style="width:190px"><col style="width:170px"><col style="width:130px"></colgroup>
      <thead><tr><th>项目</th><th class="c">当前等级</th><th class="c">数量</th><th class="l">状态</th><th>后续还需</th><th>还需时间</th></tr></thead>
      <tbody>${body.join('')}</tbody></table></div></div>`;
  }
  let tail = '';
  if (s.unknown && s.unknown.length) tail += `<div class="prog-tip">未收录、已跳过的数据 ID：${s.unknown.slice(0, 12).join('、')}${s.unknown.length>12?' 等 '+s.unknown.length+' 个':''}</div>`;
  tail += `<div class="prog-tip">「后续还需」= 该等级继续升到 ${UNIT}${s.th} 上限的花费与用时，按数量相乘；同种项目混级时逐档分别累加。升级中的项目按完成后等级（+1）继续算。点任意一行可展开逐级明细和各级外观。</div>`;
  bodyEl.innerHTML = html + tail;
  bindRows();
}

/* ---------- 明细 ---------- */
const STAT_DEFS = [['hp','生命值'],['dps','秒伤'],['dmg','伤害'],['dur','持续'],['rad','范围'],['heal','治疗'],['cap','容量'],['prod','产量']];

const TYPE_CN = {Defense:'防御建筑', Army:'军队建筑', Resource:'资源建筑', Wall:'城墙', Worker:'工人小屋', Helper:'助手小屋', 'Town Hall':'大本营', 'BB Builder Hall':'大本营', Common:'普通装备', Epic:'史诗装备'};
function itemStatic(it){
  const s = it.s || {}, a = [];
  if (s.housing_space) a.push('占用空间 '+s.housing_space);
  if (s.movement_speed) a.push('速度 '+s.movement_speed);
  if (s.attack_speed) a.push('攻击间隔 '+(s.attack_speed/1000)+' 秒');
  if (s.attack_range!=null) a.push(s.attack_range<100 ? '近战' : '射程 '+(s.attack_range/100)+' 格');
  if (s.is_flying) a.push('飞行');
  const tg=[]; if (s.is_ground_targeting) tg.push('地面'); if (s.is_air_targeting) tg.push('空中');
  if (tg.length) a.push('目标 '+tg.join('/'));
  if (s.width) a.push('占地 '+s.width+'×'+s.width);
  if (s.type) a.push(TYPE_CN[s.type] || s.type);
  if (s.rarity) a.push(TYPE_CN[s.rarity] || s.rarity);
  return a;
}

function detailHTML(it){
  const lvs = it.levels;
  const sInfo = itemStatic(it);
  const cols = STAT_DEFS.filter(([k])=>lvs.some(L=>L[k]!=null))
    .map(([k,n])=>[k, (k==='dps' && lvs.every(L=>L.dps==null||L.dps<0)) ? '治疗量' : n]);
  const strip = lvs.filter(L=>it.icons[String(L.lv)]).map(L=>
    `<figure><img src="${uri(it.icons[String(L.lv)])}"><figcaption>Lv${L.lv}</figcaption></figure>`).join('');
  const isTHView = (!VILLAGE_MODE) && (PROG_MODE || MODE === 'th');
  const CAP = capNow(), UNIT = NIGHT ? 'BH' : 'TH';
  const maxAtTH = maxLvAt(it, CAP);
  const vilLvs = VILLAGE_MODE ? snapLvSet(it) : null;
  const rows = lvs.map(L=>{
    // 数据表：当前大本营可升的等级段；我的进度：当前大本营下的最高等级；村庄数据：村里现有的等级
    const hit = VILLAGE_MODE ? !!(vilLvs && vilLvs[L.lv]) : (isTHView && (PROG_MODE ? L.lv === maxAtTH : (FLEX_CATS.includes(it.cat) ? (L.th||0) <= CAP : L.th === CAP)));
    const cur = hit ? ' class="cur"' : '';
    let costTxt;
    if (L.ore){
      costTxt = Object.keys(L.ore).filter(k=>L.ore[k]>0)
        .map(k=>`${OREURI[k]?`<img class="g-ico" src="${OREURI[k]}">`:''}${fmtNum(L.ore[k])}`).join(' ');
    } else {
      const ic = RESURI[L.res] ? `<img class="g-ico" src="${RESURI[L.res]}">` : '';
      costTxt = L.cost==null?'—':ic+fmtNum(L.cost);
    }
    const st = cols.map(([k])=>{
      if (L[k]==null) return '<td>—</td>';
      if (k==='dps' && L[k]<0) return `<td>${fmtNum(-L[k])}</td>`;
      if (k==='prod') return `<td>${fmtNum(L[k])}/${it.pu||'时'}</td>`;
      return `<td>${fmtNum(L[k])}</td>`;
    }).join('');
    return `<tr${cur}><td>${L.lv}</td><td>${UNIT}${L.th||'—'}</td><td>${costTxt}</td><td>${fmtT(L.time)}</td>${st}</tr>`;
  }).join('');
  const head = cols.map(([k,n])=>`<th>${n}</th>`).join('');
  return `${sInfo.length?`<div class="stat-chips">${sInfo.map(x=>`<span>${x}</span>`).join('')}</div>`:''}
    ${strip?`<h4>各级外观</h4><div class="strip">${strip}</div>`:''}
    <h4>逐级明细${VILLAGE_MODE ? '（金色行为' + (NIGHT ? '夜世界现有' : '村庄中现有') + '的等级）' : (isTHView ? (PROG_MODE ? '（金色行为当前' + (NIGHT ? 'BH' : '大本营') + '下的最高等级）' : '（金色行为当前' + (NIGHT ? 'BH' : '大本营') + '可升等级）') : '')}</h4>
    <div class="tbl-scroll"><table class="mini"><thead><tr><th>等级</th><th>所需${NIGHT ? 'BH' : '大本营'}</th><th>费用</th><th>时间</th>${head}</tr></thead><tbody>${rows}</tbody></table></div>`;
}

function bindRows(){
  const span = PROG_MODE ? 4 : (VILLAGE_MODE ? 6 : 7);
  document.querySelectorAll('tr[data-k]').forEach(tr=>{
    tr.onclick = (e)=>{
      if (e.target.closest('input')) return;
      const next = tr.nextElementSibling;
      if (next && next.classList.contains('detail')){ next.remove(); return; }
      const it = ITEMS().find(x=>x.en===tr.dataset.k);
      if (!it) return;
      const d = document.createElement('tr');
      d.className = 'detail';
      d.innerHTML = `<td colspan="${span}"><div class="det">${detailHTML(it)}</div></td>`;
      tr.after(d);
    };
  });
  document.querySelectorAll('input.lv-in').forEach(inp=>{
    inp.oninput = ()=>{
      const en = inp.dataset.en, m = +inp.max;
      let v = parseInt(inp.value, 10); if (isNaN(v)) v = 0;
      v = Math.max(0, Math.min(m, v));
      progMap()[en] = v; saveProg();
      refocus = en;
      clearTimeout(deb);
      deb = setTimeout(()=>render(), 400);
    };
  });
}

/* ---------- 导入 / 导出 ---------- */
const ID2EN = {};
for (const it of D.items) if (it.id) ID2EN[it.id] = it.en;
/* 夜世界 ID → 英文名（含仅用于识别导入、不参与升级列表的 兵营） */
const ID2EN_BB = Object.assign({}, BB.idmap || {});
for (const it of BB.items) if (it.id) ID2EN_BB[it.id] = it.en;
/* 官方 API 用英文名（如 "P.E.K.K.A"、"L.A.S.S.I"），归一化后忽略大小写/空格/标点再匹配 */
const EN_BY_NORM = {};
for (const it of D.items){
  const k = it.en.toLowerCase().replace(/[^a-z0-9]/g, '');
  if (k && !(k in EN_BY_NORM)) EN_BY_NORM[k] = it.en;
}
function clampNum(n, a, b){ return Math.max(a, Math.min(b, n)); }

function note(msg, warn){
  const el = document.getElementById('impNote');
  if (!msg){ el.classList.add('hide'); return; }
  el.innerHTML = msg;
  el.className = 'imp-note' + (warn ? ' warn' : '');
}
/* 容错解析：去掉 BOM/首尾空白，前面或后面夹了别的文字时截取最外层 { ... } 再试 */
function parseImportText(text){
  let t = String(text == null ? '' : text).replace(/^\uFEFF/, '').trim();
  if (!t) throw new Error('内容是空的');
  try { return JSON.parse(t); } catch(e0){
    const a = t.indexOf('{'), b = t.lastIndexOf('}');
    if (a >= 0 && b > a){
      try { return JSON.parse(t.slice(a, b + 1)); } catch(e1){}
    }
    throw e0;
  }
}
function readFile(f){
  if (!f) return;
  const r = new FileReader();
  r.onload = ()=>{
    try { applyImport(parseImportText(r.result)); }
    catch(e){
      note('读取失败：这个文件不是合法的 JSON（' + e.message + '）。<br>如果文件是游戏里复制出来的文本，可以点「粘贴导入」把整段内容直接粘进来。', true);
    }
  };
  r.onerror = ()=> note('读取文件失败，换个文件再试；或者点「粘贴导入」直接粘贴文本。', true);
  r.readAsText(f, 'utf-8');
}
function refreshAll(){
  applyResSet(); renderWorld(); renderAcct(); renderMode(); applyModeUI(); renderTH(); renderBuilders(); renderPotions(); renderCat(); renderRes(); render();
}
function applyImport(o){
  if (o && o.format === 'coc-progress' && o.lv){
    PROG = o.lv || {};
    if (o.th) TH = clampNum(+o.th, 8, 19);
    if (o.builders) BUILDERS = clampNum(+o.builders, 2, 6);
    if (o.potions != null) POTIONS = clampNum(Math.round(+o.potions || 0), 0, 3);
    if (o.bh) BH = clampNum(+o.bh, 1, 10);
    if (o.lv2) PROGBB = o.lv2 || {};
    if (o.account) acct().name = String(o.account).slice(0, 20);
    PROG_MODE = true; VILLAGE_MODE = false; NIGHT = false;
    saveProg(); refreshAll();
    note('<b>已恢复进度文件</b>到「' + esc(acct().name) + '」：TH' + TH + ' · ' + Object.keys(PROG).length + ' 项等级 · ' + BUILDERS + ' 工人 · 药水 ' + POTIONS + ' 瓶/周 · 夜世界 BH' + BH + '（' + Object.keys(PROGBB).length + ' 项等级）');
    return;
  }
  /* 官方 API 数据：脚本包装的 coc-official-player，或直接粘贴/下载的 /players/{tag} 原始响应 */
  const off = (o && o.format === 'coc-official-player' && o.player) ? o.player
    : (o && o.townHallLevel != null && Array.isArray(o.troops) ? o : null);
  if (off){ applyOfficial(off); return; }
  if (!o || !Array.isArray(o.buildings)){
    let got = '';
    if (o && typeof o === 'object') got = '当前字段：' + Object.keys(o).slice(0, 14).join('、');
    else got = '当前内容类型：' + typeof o;
    note('这不是游戏导出的村庄 JSON（缺少 buildings 字段）。<br>游戏内：<b>设置 → 更多设置 → 导出数据</b>，把复制出来的整段内容用「粘贴导入」粘进来，或存成文件后拖进本页面。<br><span class="dim">' + got + '</span>', true);
    return;
  }
  const thRec = o.buildings.find(b => b.data === 1000001);
  const th = thRec ? +thRec.lvl : 0;
  if (!th || th < 8 || th > 19){
    note('这个村庄是大本营 TH' + (th || '?') + '；本页数据只覆盖 TH8–TH19。', true);
    return;
  }
  // 只读取主世界（村庄）的分区；buildings2 / traps2 / units2 / heroes2 等是建筑大师基地（夜世界），在后面单独读取并存到夜世界
  const secs = ['buildings','traps','units','siege_machines','spells','heroes','pets','equipment'];
  const eff = {}, dist = {}, unknown = [], snapMap = new Map();
  let upgrading = 0;
  for (const sec of secs){
    for (const e of (o[sec] || [])){
      const en = ID2EN[e.data];
      if (!en){ if (!unknown.includes(e.data)) unknown.push(e.data); continue; }
      const base = +e.lvl || 0;
      const done = base + (e.timer ? 1 : 0);
      if (e.timer) upgrading += (e.cnt || 1);
      const m = dist[en] || (dist[en] = new Map());
      m.set(done, (m.get(done) || 0) + (e.cnt || 1));
      if (!(en in eff) || done < eff[en]) eff[en] = done;
      let lm = snapMap.get(en); if (!lm) snapMap.set(en, lm = new Map());
      const prev = lm.get(base);
      if (prev){ prev.cnt += (e.cnt || 1); if (e.timer && !prev.timer) prev.timer = e.timer; }
      else lm.set(base, { lv: base, cnt: (e.cnt || 1), timer: e.timer || 0 });
    }
  }
  /* 夜世界（建筑大师基地）：buildings2 / traps2 / units2 / heroes2 独立读取，存入当前账号的夜世界快照与进度 */
  let bbInfo = null;
  if (Array.isArray(o.buildings2) && o.buildings2.length){
    const bs = ['buildings2','traps2','units2','heroes2','pets2','siege_machines2'];
    const eff2 = {}, snapMap2 = new Map(), unknown2 = [];
    let bh = 0, up2 = 0;
    for (const sec of bs){
      for (const e of (o[sec] || [])){
        const en = ID2EN_BB[e.data];
        if (en === 'Builder Hall') bh = Math.max(bh, +e.lvl || 0);
        if (!en){ if (!unknown2.includes(e.data)) unknown2.push(e.data); continue; }
        const base = +e.lvl || 0, done = base + (e.timer ? 1 : 0);
        if (e.timer) up2 += (e.cnt || 1);
        if (!(en in eff2) || done < eff2[en]) eff2[en] = done;
        let lm = snapMap2.get(en); if (!lm) snapMap2.set(en, lm = new Map());
        const prev = lm.get(base);
        if (prev){ prev.cnt += (e.cnt || 1); if (e.timer && !prev.timer) prev.timer = e.timer; }
        else lm.set(base, { lv: base, cnt: (e.cnt || 1), timer: e.timer || 0 });
      }
    }
    if (bh){
      const NG2 = {};
      let filled2 = 0;
      for (const en in eff2){
        const it = BB.items.find(x => x.en === en);
        if (!it) continue;
        const mx = maxLvAt(it, bh);
        if (!mx) continue;
        NG2[en] = Math.min(eff2[en], mx); filled2++;
      }
      PROGBB = NG2; BH = bh;
      SNAPBB = {
        tag: o.tag || '', importedAt: Date.now(), th: bh,
        unknown: unknown2.slice(0, 30),
        items: [...snapMap2.entries()].map(([en, lm]) => ({ en, rows: [...lm.values()] }))
      };
      bbInfo = { bh, filled: filled2, up: up2, unknown: unknown2.length };
    }
  }
  const NG = {}, diffs = [];
  let filled = 0;
  for (const en in eff){
    const it = D.items.find(x => x.en === en);
    if (!it) continue;
    const mx = maxLvAt(it, th);
    if (!mx) continue;
    const v = Math.min(eff[en], mx);
    NG[en] = v; filled++;
    const m = dist[en];
    if (m && m.size > 1){
      const arr = [...m.entries()].sort((a,b)=>a[0]-b[0]).map(([lv,c])=>lv+'级×'+c).join('、');
      diffs.push(it.cn + '（' + arr + '）按最低等级 ' + v + ' 填');
    }
  }
  let builders = 0;
  for (const e of (o.buildings || [])) if (e.data === 1000015 || e.data === 1000064) builders += (e.cnt || 1);
  builders = builders ? clampNum(builders, 2, 6) : 4;
  const snap = {
    tag: o.tag || '', importedAt: Date.now(), th, builders,
    unknown: unknown.slice(0, 30),
    items: [...snapMap.entries()].map(([en, lm]) => ({ en, rows: [...lm.values()] }))
  };
  PROG = NG; TH = th; BUILDERS = builders; SNAP = snap;
  PROG_MODE = false; VILLAGE_MODE = true; NIGHT = false;
  saveProg(); refreshAll();
  let msg = '<b>已导入到「' + esc(acct().name) + '」</b>：' + (o.tag ? o.tag + ' · ' : '') + 'TH' + th + ' · ' + filled + ' 个项目已填入（其中 ' + upgrading + ' 个正在升级，已按完成后 +1 级算）· ' + builders + ' 工人';
  msg += '<br>已切到「<b>村庄数据</b>」列出该号全部主世界项目；切「我的进度」可看剩余资源和工期。';
  if (bbInfo) msg += '<br><b>建筑大师基地（夜世界）</b>数据也已读入：BH' + bbInfo.bh + ' · ' + bbInfo.filled + ' 项已填入' + (bbInfo.up ? '（其中 ' + bbInfo.up + ' 项升级中，按完成后 +1 级算）' : '') + '——点顶栏「世界 → 建筑大师基地（夜世界）」可查看夜世界的表格、进度与现状。';
  else msg += '<br><span class="dim">这份导出里没有夜世界数据（buildings2）。</span>';
  if (unknown.length) msg += '<br><span class="dim">' + unknown.length + ' 个数据 ID 本页未收录，已跳过：' + unknown.slice(0, 8).join('、') + '</span>';
  if (diffs.length) msg += '<br><span class="dim">同种项目等级不一：已在「村庄数据」逐项列明；「我的进度」按最低等级保守估算：' + diffs.slice(0, 6).join('；') + (diffs.length > 6 ? ' 等 ' + diffs.length + ' 项' : '') + '</span>';
  note(msg);
}
/* 官方 API 玩家档案（/players/{tag}）：只有大本营、英雄、兵种/宠物/攻城器械、法术、装备，没有建筑/陷阱/城墙和工人数 */
function applyOfficial(p){
  const th = +p.townHallLevel || 0;
  if (!th || th < 8 || th > 19){
    note('这个玩家是大本营 TH' + (th || '?') + '；本页数据只覆盖 TH8–TH19。', true);
    return;
  }
  const NG = Object.assign({}, PROG);
  const cnt = {hero:0, troop:0, spell:0, equip:0, pet:0};
  const skipped = [], seen = new Set();
  const take = (arr)=>{
    for (const x of (arr || [])){
      if (!x || !x.name || seen.has(x.name)) continue;
      if (x.village && x.village !== 'home') continue;   // 夜世界兵种/英雄不在本页范围
      seen.add(x.name);
      const en = EN_BY_NORM[String(x.name).toLowerCase().replace(/[^a-z0-9]/g, '')];
      const it = en ? D.items.find(v => v.en === en) : null;
      if (!it || !maxLvAt(it, th)){ skipped.push(x.name); continue; }
      NG[it.en] = clampNum(Math.round(+x.level || 0), 0, maxLvAt(it, th));
      if (it.cat === '英雄') cnt.hero++;
      else if (it.cat === '英雄装备') cnt.equip++;
      else if (it.cat === '宠物') cnt.pet++;
      else if (it.cat === '兵种' || it.cat === '暗黑兵种' || it.cat === '攻城器械') cnt.troop++;
      else cnt.spell++;
    }
  };
  take(p.heroes); take(p.troops); take(p.spells); take(p.heroEquipment);
  take(p.heroPets || p.pets);
  TH = th; PROG = NG; PROG_MODE = true; VILLAGE_MODE = false; NIGHT = false; saveProg(); refreshAll();
  const uniq = [...new Set(skipped)];
  let msg = '<b>已从官方 API 导入</b> ' + (p.name ? p.name + ' ' : '') + (p.tag ? '（' + p.tag + '）' : '') + ' · TH' + th + '<br>' +
    '英雄 ' + cnt.hero + ' 项 · 兵种/宠物/攻城器械 ' + (cnt.troop + cnt.pet) + ' 项 · 法术 ' + cnt.spell + ' 项 · 英雄装备 ' + cnt.equip + ' 项，等级已更新。' +
    '<br><span class="dim">官方 API 不提供建筑、陷阱、城墙等级和工人数，这部分保留原填写内容（工人数仍是 ' + BUILDERS + '）；要补全建筑请再用游戏内「导出数据」的 JSON 导入。' +
    (uniq.length ? ' 本页未收录或当前大本营尚未解锁的项目已跳过：' + uniq.slice(0, 8).join('、') + (uniq.length > 8 ? ' 等 ' + uniq.length + ' 个' : '') : '') +
    '</span>';
  note(msg);
}
function exportProg(){
  const an = acct().name || '账号';
  const data = { format:'coc-progress', version:3, account: an, exportedAt:new Date().toISOString(), th:TH, builders:BUILDERS, potions:POTIONS, lv:PROG, bh:BH, lv2:PROGBB };
  const blob = new Blob([JSON.stringify(data, null, 2)], { type:'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'coc-progress-' + an.replace(/[\\/:*?"<>|\s]+/g, '_') + '-TH' + TH + '.json';
  document.body.appendChild(a); a.click(); a.remove();
  setTimeout(()=>URL.revokeObjectURL(a.href), 3000);
}
function bindImport(){
  const fileIn = document.getElementById('fileIn');
  document.getElementById('btnImport').onclick = ()=> fileIn.click();
  fileIn.onchange = e=>{ const f = e.target.files[0]; if (f) readFile(f); e.target.value = ''; };
  document.getElementById('btnExport').onclick = exportProg;
  document.addEventListener('dragover', e=> e.preventDefault());
  document.addEventListener('drop', e=>{
    e.preventDefault();
    const f = e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0];
    if (f) readFile(f);
  });
  /* 粘贴导入：不用存文件，直接把游戏复制出来的文本贴进来 */
  const mask = document.getElementById('pasteMask'), ta = document.getElementById('pasteArea'), perr = document.getElementById('pasteErr');
  const closePaste = ()=>{ mask.classList.add('hide'); };
  const openPaste = ()=>{
    perr.textContent = '';
    ta.value = '';
    mask.classList.remove('hide');
    setTimeout(()=>{ try { ta.focus(); } catch(e){} }, 30);
  };
  document.getElementById('btnPaste').onclick = openPaste;
  document.getElementById('pasteCancel').onclick = closePaste;
  mask.onclick = e=>{ if (e.target === mask) closePaste(); };
  document.addEventListener('keydown', e=>{ if (e.key === 'Escape' && !mask.classList.contains('hide')) closePaste(); });
  document.getElementById('pasteOk').onclick = ()=>{
    const txt = ta.value;
    if (!txt || !txt.trim()){ perr.textContent = '还没粘贴内容，先把导出的文本粘进来。'; return; }
    let o;
    try { o = parseImportText(txt); }
    catch(e){ perr.textContent = '不是合法 JSON：' + e.message + '（检查是否复制完整，开头应为 { 结尾为 }）'; return; }
    closePaste();
    applyImport(o);
  };
}

/* ---------- 入口 ---------- */
function render(){
  if (VILLAGE_MODE) renderVillage();
  else if (PROG_MODE) renderProg();
  else renderBrowse();
  if (refocus){
    const el = document.querySelector('input.lv-in[data-en="'+refocus.replace(/"/g,'')+'"]');
    if (el){ el.focus(); if (el.setSelectionRange){ try{ el.setSelectionRange(el.value.length, el.value.length); }catch(e){} } }
    refocus = null;
  }
}

(function(){
  const n = D.items.length;
  const lv = D.items.reduce((a,b)=>a+b.levels.length,0);
  const imgs = Object.values(D.res).length + D.items.reduce((a,b)=>a+Object.keys(b.icons).length,0);
  const n2 = BB.items.length;
  const lv2 = BB.items.reduce((a,b)=>a+b.levels.length,0);
  const imgs2 = Object.values(BB.res || {}).length + BB.items.reduce((a,b)=>a+Object.keys(b.icons).length,0);
  document.getElementById('heroStat').innerHTML =
    `<div><b>${n}</b>主世界项目</div><div><b>${lv}</b>条等级数据</div>
     <div><b>${n2}</b>夜世界项目</div><div><b>${lv2}</b>条夜世界等级数据</div>
     <div><b>${imgs + imgs2}</b>张游戏图片</div><div><b>TH8–19 · BH1–10</b>大本营</div>`;
})();

document.getElementById('q').oninput = e=>{ Q = e.target.value.trim(); render(); };
applyResSet(); renderWorld(); bindImport(); renderAcct(); renderMode(); applyModeUI(); renderTH(); renderBuilders(); renderPotions(); renderCat(); renderRes(); render();
</script>
</body>
</html>
"""

html = HTML.replace('__CSS__', CSS).replace('__DATA__', DATA).replace('__LOGO__', 'data:' + D['logo']['m'] + ';base64,' + D['logo']['b'])
open('部落冲突_TH8-TH19_全数据.html', 'w', encoding='utf-8').write(html)
print('生成 %.2f MB' % (len(html.encode('utf-8')) / 1048576))
