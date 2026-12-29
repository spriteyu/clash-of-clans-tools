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

/* ---------- 方案 A：非吸顶导航条 + 双行吸顶筛选 ---------- */
.nav-strip{border-bottom:1px solid var(--line);background:rgba(16,24,38,.92);padding:11px 0}
.nav-in{display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap}
.nav-left{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.seg-row{display:inline-flex;align-items:center;gap:3px;background:rgba(255,255,255,.035);
border:1px solid rgba(148,170,205,.14);border-radius:11px;padding:3px}
.seg-row .chip{border:none;background:transparent;border-radius:8px;padding:4px 12px;font-size:12.5px}
.seg-row .chip:hover{transform:none}
.nav-right{display:flex;align-items:center;gap:8px;margin-left:auto}
.prog-params{display:flex;flex-direction:column;gap:6px;align-items:stretch}
.prog-params .row{margin-top:0}
.prog-params #bldRow .lab,.prog-params #potionRow .lab{width:34px;min-width:34px;padding:0;text-align:left}
#bldRow #btnReset{margin-left:6px}
.prog-params .lab{min-width:auto;padding:0 4px}
.ctrl{position:sticky;top:0;z-index:40;background:rgba(11,16,24,.92);backdrop-filter:blur(14px);
border-bottom:1px solid var(--line);padding:9px 0 8px;box-shadow:0 8px 22px rgba(0,0,0,.28)}
.ctrl-in{display:flex;flex-direction:column;gap:7px}
.row{display:flex;gap:7px;align-items:center;flex-wrap:wrap}
.lab{font-size:12px;color:#7f8ea8;min-width:64px;flex:none;font-weight:600;letter-spacing:.5px}
.scope-line{display:flex;align-items:center;gap:10px;min-width:0}
#thRow{flex:1;min-width:0;display:flex;align-items:center;gap:5px;flex-wrap:nowrap}
#thRow .th-b{flex:1 1 0;min-width:0;padding:5px 4px;border-radius:8px;font-size:12.5px}
#resRow{flex:none;display:flex;align-items:center;gap:6px}
#resChips{display:inline-flex;align-items:center;gap:4px;flex-wrap:nowrap}
#resRow .chip.sm{padding:4px 9px;font-size:12px;gap:3px}
.cat-strip-wrap{position:relative;min-width:0}
#catRow{display:flex;align-items:center;gap:6px;flex-wrap:nowrap;overflow-x:auto;
scrollbar-width:none;-ms-overflow-style:none;padding:1px 1px 2px}
#catRow::-webkit-scrollbar{display:none}
#catRow .chip{flex:none}
.cat-strip-wrap.can-scroll::after{content:'›';position:absolute;right:0;top:0;bottom:2px;width:30px;
display:flex;align-items:center;justify-content:flex-end;padding-right:4px;font-size:18px;color:var(--gold2);
background:linear-gradient(90deg,transparent,rgba(11,16,24,.96) 55%);pointer-events:none}
.th-b,.chip{cursor:pointer;border:1px solid rgba(148,170,205,.14);background:rgba(255,255,255,.03);color:#b6c3d9;
border-radius:9px;padding:5px 12px;font-size:13px;transition:all .16s ease;white-space:nowrap;
display:inline-flex;align-items:center;justify-content:center;gap:6px;font-family:inherit;line-height:1.45}
.chip.sm{padding:4px 11px;font-size:12.5px;border-radius:999px}
.th-b:hover,.chip:hover{border-color:rgba(246,189,60,.45);color:var(--txt);background:rgba(246,189,60,.06);transform:translateY(-1px)}
.th-b.on{background:linear-gradient(180deg,#ffd164,#e8a21d);border-color:#ffcf5c;color:#261a00;font-weight:700;
box-shadow:inset 0 1px 0 rgba(255,255,255,.5),0 3px 14px rgba(245,185,66,.28);transform:none}
.th-b.lock{opacity:.35}
.chip.on{background:rgba(246,189,60,.13);border-color:rgba(246,189,60,.6);color:var(--gold2);font-weight:600}
/* 主模式切换：分段控件内实心金突出 */
#modeRow button[data-m]{border-radius:8px;padding:4px 13px;font-size:12.5px}
#modeRow button[data-m].on{background:linear-gradient(180deg,#ffd164,#e8a21d);border-color:#ffcf5c;color:#261a00;font-weight:700;
box-shadow:0 2px 10px rgba(245,185,66,.2)}
#worldRow .chip{padding:4px 12px;border-radius:8px;font-size:12.5px}
#worldRow .chip.on{border-color:transparent;background:rgba(91,156,248,.2);color:#8cc2ff;font-weight:600}
.c-ico{width:18px;height:18px;object-fit:contain;flex:none;filter:drop-shadow(0 1px 2px rgba(0,0,0,.6))}
.c-grid{width:4px;height:4px;flex:none;background:#8ea0bd;box-shadow:6px 0 #8ea0bd,0 6px #8ea0bd,6px 6px #8ea0bd;margin:0 7px 6px 0}
input[type=search]{background:rgba(255,255,255,.04);border:1px solid rgba(148,170,205,.18);color:var(--txt);border-radius:999px;
padding:6px 14px 6px 32px;font-size:12.5px;width:230px;outline:none;font-family:inherit;transition:.18s;
background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='14' height='14' viewBox='0 0 24 24' fill='none' stroke='%238a99b4' stroke-width='2.4' stroke-linecap='round'%3E%3Ccircle cx='11' cy='11' r='7'/%3E%3Cpath d='M20 20l-3.5-3.5'/%3E%3C/svg%3E");
background-repeat:no-repeat;background-position:11px center}
input[type=search]::placeholder{color:#65738c}
#q{width:220px}
input[type=search]:focus{border-color:var(--gold);box-shadow:0 0 0 3px rgba(246,189,60,.14);width:260px}
#q:focus{width:260px}
.hide{display:none!important}

/* ---------- 提示与汇总卡 ---------- */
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
.sec-h h2{font-size:15.5px;font-weight:700;color:#f3cf75;display:flex;align-items:center;letter-spacing:.5px;margin:0}
.sec-h h2::before{content:'';display:inline-block;width:4px;height:16px;border-radius:2px;margin-right:9px;
background:linear-gradient(180deg,#ffe08a,#e09d1e);box-shadow:0 0 10px rgba(246,189,60,.35)}
.sec-h span{font-size:11.5px;color:#8ea0bd;background:rgba(255,255,255,.045);border:1px solid rgba(148,170,205,.14);
border-radius:999px;padding:1px 9px}
.sec-h::after{content:'';flex:1;height:1px;background:linear-gradient(90deg,rgba(148,170,205,.14),transparent);margin-left:6px}
.tbl-wrap{overflow-x:auto;border-radius:14px;box-shadow:0 6px 22px rgba(0,0,0,.22)}
table{width:100%;border-collapse:separate;border-spacing:0;background:var(--card);
border:1px solid rgba(148,170,205,.12);border-radius:14px}
thead th{background:#1b2638;color:#96a6c2;font-size:11.5px;font-weight:600;letter-spacing:.6px;
text-align:right;padding:11px 12px;border-bottom:1px solid rgba(148,170,205,.16)}
.float-head{position:fixed;z-index:35;overflow:hidden;pointer-events:none;border-radius:10px 10px 0 0;
box-shadow:0 2px 0 rgba(148,170,205,.24),0 10px 22px rgba(0,0,0,.38);background:#1b2638}
.float-head table{margin:0;border-radius:0;border-top:1px solid rgba(148,170,205,.12);border-bottom:none;table-layout:fixed}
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

/* ---------- 资源计算器 ---------- */
.sum.calc-sum{grid-template-columns:repeat(auto-fit,minmax(132px,1fr))}
.calc-panel{background:linear-gradient(180deg,#172132,#121a28);border:1px solid rgba(246,189,60,.22);border-radius:14px;
padding:15px 18px 14px;margin:18px 0 4px;box-shadow:0 6px 20px rgba(0,0,0,.22)}
.calc-panel h3{font-size:14px;color:var(--gold2);font-weight:700;margin-bottom:10px;display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.calc-panel h3 span{font-size:11.5px;color:#8ea0bd;font-weight:400}
.calc-bar{display:flex;align-items:center;gap:9px;flex-wrap:wrap}
.calc-lab{font-size:12px;color:#93a3be}
select.calc-sel,.calc-num{background:#0d1420;border:1px solid rgba(148,170,205,.24);color:#f2f6fd;border-radius:8px;
padding:6px 10px;font-size:13px;font-family:inherit;outline:none;transition:.15s;color-scheme:dark}
select.calc-sel{min-width:220px;max-width:340px}
select.calc-sel:focus,.calc-num:focus{border-color:var(--gold);box-shadow:0 0 0 3px rgba(246,189,60,.14)}
.calc-num{width:78px;text-align:center;font-weight:600;padding:5px 6px}
.calc-num.sm{width:64px}
.arrow{color:#8ea0bd;font-weight:700;padding:0 2px}
.calc-ops{display:flex;gap:8px;flex-wrap:wrap;margin-top:11px;align-items:center}
.calc-pass{margin-top:11px;padding-top:11px;border-top:1px dashed rgba(246,189,60,.22)}
.calc-pass .calc-lab.gold{color:var(--gold2);font-weight:700}
.calc-plan{margin-top:12px;padding-top:12px;border-top:1px dashed rgba(246,189,60,.22)}
.calc-preview{margin-top:10px;padding:8px 12px;border-radius:10px;background:rgba(13,20,32,.75);border:1px solid rgba(148,170,205,.16);font-size:12px;color:#b9c7de;line-height:1.8}
.pv-pill{display:inline-flex;align-items:center;gap:4px;margin:2px 6px 2px 0;padding:1px 9px;border-radius:999px;background:rgba(246,189,60,.1);color:#f6d47a;font-size:11.5px;border:1px solid rgba(246,189,60,.22)}
.note-tag{display:block;width:fit-content;margin-top:3px;padding:0 7px;border-radius:999px;font-size:10.5px;font-weight:600;line-height:1.6;background:rgba(94,155,255,.13);color:#8ec2ff;border:1px solid rgba(94,155,255,.24)}
th.r, td.r{text-align:right}
td.th-req{font-weight:600;color:#e8eefb}
td.th-req.over{color:#ff8f8f}
.tip-inline{font-size:11.5px;color:#8393ad;margin-top:10px;line-height:1.6}
.del-btn{background:none;border:none;color:#9aa9c2;cursor:pointer;font-size:12px;padding:3px 8px;border-radius:6px;font-family:inherit}
.del-btn:hover{color:#ff8f8f;background:rgba(255,100,100,.1)}
.mini-note{font-size:11px;color:#7c8ca6;margin-top:4px}

#calcListWrap .sec-h::after{display:none}
#calcListWrap .sec-h .chip.sm{flex:none}

/* ---------- 页脚 ---------- */
.foot-info summary{cursor:pointer;list-style:none;display:inline-flex;align-items:center;gap:8px;color:#9fb0cc;font-size:12.5px;font-weight:600;
padding:6px 14px;border-radius:999px;background:rgba(255,255,255,.04);border:1px solid rgba(148,170,205,.16);user-select:none}
.foot-info summary::-webkit-details-marker{display:none}
.foot-info summary::after{content:'▾';font-size:11px;transition:transform .2s;color:var(--gold)}
.foot-info[open] summary::after{transform:rotate(180deg)}
.foot-body{margin-top:14px;padding:16px 18px;background:rgba(255,255,255,.02);border:1px solid rgba(148,170,205,.09);border-radius:12px;line-height:1.9}
.foot-body b{color:#aebdd6}
.foot-body code{background:#0d1420;border-radius:4px;padding:0 4px}
.foot-bottom{margin-top:14px;color:#58657d;font-size:11.5px;display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px}
@media (max-width:980px){
  .scope-line{flex-wrap:wrap;gap:7px}
  #thRow{flex-basis:100%}
  #resRow{margin-left:auto}
}
@media (max-width:640px){
  .wrap{padding:0 12px}
  .th-b,.chip.sm{padding:4px 9px;font-size:12px}
  #thRow{overflow-x:auto;scrollbar-width:none;padding-bottom:2px}
  #thRow::-webkit-scrollbar{display:none}
  #thRow .th-b{flex:0 0 auto;min-width:48px;padding:4px 8px}
  .nav-in{gap:8px}
  .nav-left{gap:6px}
  .seg-row .chip{padding:4px 9px;font-size:12px}
  #modeRow button[data-m]{padding:4px 9px;font-size:12px}
  .nav-right{margin-left:0;width:100%}
  #q,#q:focus{width:100%!important;flex:1}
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
    <p>国际服 · 主世界 TH8–TH19 + 夜世界 BH1–BH10 · 逐级费用用时与属性 · 进度与资源计算器</p>
    <div class="stat" id="heroStat"></div>
  </div>
</div></div>

<div class="nav-strip"><div class="wrap">
  <div class="nav-in">
    <div class="nav-left">
      <div class="seg-row" id="worldRow">
        <button class="chip sm" data-w="home" title="家乡主世界：TH8–TH19">主世界（家乡）</button>
        <button class="chip sm" data-w="bb" title="建筑大师基地（夜世界）：BH1–BH10，独立数据，不与主世界混淆">建筑大师基地（夜世界）</button>
      </div>
      <div class="seg-row" id="modeRow">
        <button class="chip sm on" data-m="browse">数据表</button>
        <button class="chip sm" data-m="prog">我的进度</button>
        <button class="chip sm" data-m="calc" title="输入当前等级、目标等级与数量，计算金币/圣水/黑水、升级时间、工人数折算工期与所需大本营等级">资源计算器</button>
        <button class="chip sm" data-m="all" title="不按大本营筛选，一次查看 TH8–TH19 全部等级行">全部等级表</button>
      </div>
    </div>
    <div class="nav-right">
      <button class="chip sm" id="btnClearFilter" title="清空分类、资源筛选和搜索关键词">重置筛选</button>
      <input type="search" id="q" placeholder="搜索中文 / 英文名称…">
    </div>
  </div>
  <div class="prog-params" id="progParams">
    <div class="row hide" id="bldRow"><span class="lab">工人</span></div>
    <div class="row hide" id="potionRow"><span class="lab">药水</span></div>
  </div>
</div></div>

<div class="ctrl"><div class="wrap ctrl-in">
  <div class="scope-line">
    <div id="thRow"></div>
    <div id="resRow"><span id="resChips"></span></div>
  </div>
  <div class="cat-strip-wrap" id="catStripWrap"><div id="catRow"></div></div>
</div></div>

<div class="wrap">
  <div class="sum" id="sum"></div>
  <div id="body"></div>
  <footer>
    <details class="foot-info">
    <summary>数值来源 · 计算口径 · 使用说明</summary>
    <div class="foot-body">
    <b>数值来源</b>：ClashKing 官方解析的客户端静态数据（assets.clashk.ing/static_data），主世界含每个等级的费用、用时、所需大本营，以及生命值 / 秒伤 / 伤害 / 持续时间 / 范围 / 治疗量等战斗属性；<b>建筑大师基地（夜世界）</b> BH1–BH10 的建筑、陷阱、兵种、英雄同样取自该静态数据（village=builderBase），数量与城墙数按建筑大师大本营各级解锁累计；主世界城墙数量取自 Clash of Clans 社区 Wiki 的 NumberAvailable 模板；2026-12-08 新增的铁匠铺 11 级（源数据尚未收录）按 Fandom Wiki 补录。抓取时间 2026-12-01（核对至 2026-12-28）。<br>
    <b>图片</b>：主世界与夜世界的建筑各级外观、兵种/英雄/宠物/法术/装备图标、资源图标均取自 ClashKing 公共资源库（夜世界用建筑大师金币 / 圣水图标）；游戏 Logo 取自官方社区 Wiki。<br>
    <b>计算口径</b>：每行代表「升到该等级」的一次升级；小计 = 单次花费 × 该大本营可建数量；数量按大本营解锁记录累加。法术的「所需大本营」取 max(实验室等级所需大本营, 解锁该法术所需的法术工厂 / 暗黑法术工厂等级所需大本营)——源数据的 required_townhall 只对应实验室等级（所以闪电等 1 级会标成 TH3），已按法术工厂（1 级 TH5 起）与暗黑法术工厂（1 级 TH8 起）修正。兵种 / 法术 / 英雄 / 宠物 / 英雄装备在源数据里的 `upgrade_cost` / `upgrade_time` 是「从本级升到下一级」，已错位一格记到目标等级并保留最高级（否则费用与用时整体提前一级、最高级丢失）；建筑与陷阱的 `build_cost` / `build_time` 是「升到本级」，不做错位；建筑与陷阱数量按大本营自身等级号累计 unlocks（TH8 箭塔 5、TH9 X 连弩 2 等）。夜世界兵种 / 英雄同样错位并保留最高级，等级编号按游戏内从解锁等级起算（如 Beta Minion 3–20 级）。<br>
    <b>本地保存</b>：手动填写的等级、大本营、工人数与药水设置会自动保存在当前浏览器中，刷新或重开页面不会丢失。<br>
    <b>我的进度</b>：主世界填当前等级，按「高于当前、且大本营 ≤ 所选大本营」的等级求和；工期按四条线算：① 工人线（建筑、陷阱、英雄升级都占工人，总工时 ÷ 工人数）；② 实验室（兵种/法术/攻城器械，单线程排队）；③ 宠物小屋（单线程排队，不占工人也不占实验室）；④ 城墙与英雄装备瞬时完成、不占队列；整体完工取最慢的一条。夜世界按两条线：① 工人线（建筑、陷阱、英雄，BH6 起 2 个工人——建筑大师 + 奥托；BH1–5 只有 1 个）；② 星空实验室（兵种，单线程）；城墙与高级各档升级瞬时、不占队列。假设同种建筑当前等级一致。主世界实验室还可在「药水」栏按每周研究药水数量折算（突袭奖章 200 奖章/瓶、每周限 3 瓶；每瓶 24 倍速 1 小时 = 省 23 小时，3 瓶/周约把实验室工期缩短 29%）。<br>
    <b>资源计算器</b>：手动添加「当前等级 → 目标等级 + 数量」（当前等级 0 表示未建造，含 1 级建造费与用时；等级需小于目标等级）。费用按「每座逐级累加 × 数量」计算，时间为未并行前的单线程总工时；预计完工按工人线（建筑/陷阱/英雄，总工时 ÷ 工人数）、实验室（兵种/法术/攻城器械单线程，可用药水折算）、宠物小屋（单线程）三条队列取最大值估算，与「我的进度」口径一致。所需大本营为该区间各级 `required_townhall` 的最大值（大本营自身显示升级所需的当前大本营）。主世界与夜世界清单分开保存在本地。<br>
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
const GEM_URI = uri(D.res.gems || {});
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

function fmtWan(n){
  if (n == null || isNaN(n)) return '—';
  const neg = n < 0, a = Math.abs(n);
  if (a < 10000) return n.toLocaleString();
  if (a >= 1e8){
    return (neg ? '-' : '') + (a / 1e8).toFixed(2).replace(/\.?0+$/, '') + '亿';
  }
  let s;
  if (Number.isInteger(a)){
    const ip = Math.floor(a / 1e4), rem = a % 1e4;
    const frac = rem ? String(rem).padStart(4, '0').replace(/0+$/, '') : '';
    s = ip.toLocaleString() + (frac ? '.' + frac : '');
  } else {
    s = (a / 1e4).toFixed(4).replace(/\.?0+$/, '');
  }
  return (neg ? '-' : '') + s + '万';
}
function fmt(n){ return fmtWan(n); }
function fmtNum(n){ return fmtWan(n); }
function capBits(it, L){
  const b = [];
  if (L && L.cap!=null) b.push('容量 '+fmtNum(L.cap));
  if (L && L.prod!=null) b.push('产量 '+fmtNum(L.prod)+'/'+(it.pu||'时'));
  return b;
}
function fmtT(m){
  if (m==null || m<=0) return '—';
  m = Math.round(m);
  if (m <= 0) return '不足 1 分';
  const d = Math.floor(m/1440), h = Math.floor((m%1440)/60), mi = m%60;
  let s = '';
  if (d) s += d+' 天 ';
  if (h) s += h+' 小时 ';
  if (mi && !d) s += mi+' 分';
  return s.trim() || '0 分';
}

let TH = 8, MODE = 'th', CAT = '全部', RESF = '全部', Q = '', PROG_MODE = false, CALC_MODE = false;
let BUILDERS = 4, POTIONS = 0, PROG = {}, refocus = null, deb = null;
/* 夜世界（建筑大师基地）独立状态：BH 1–10、夜世界进度 */
let NIGHT = false, BH = 8, PROGBB = {};

/* ---------- 单份本地进度存储（自动迁移旧版当前账号的已填等级） ---------- */
const STORE_KEY = 'coc_manual_prog_v1';
function saveProg(){
  try { localStorage.setItem(STORE_KEY, JSON.stringify({th:TH, builders:BUILDERS, potions:POTIONS, prog:PROG, bh:BH, prog2:PROGBB})); } catch(e){}
}
(function initProg(){
  let s = null;
  try { s = JSON.parse(localStorage.getItem(STORE_KEY) || 'null'); } catch(e){}
  if (!s){
    try {
      const old = JSON.parse(localStorage.getItem('coc_accts_v2') || 'null');
      if (old && Array.isArray(old.list) && old.list.length){
        const a = old.list[Math.min(old.list.length - 1, Math.max(0, +old.act || 0))];
        s = { th:a.th, builders:a.builders, potions:a.potions, prog:a.prog, bh:a.bh, prog2:a.prog2 };
      }
    } catch(e){}
  }
  if (!s){
    try {
      const v1 = JSON.parse(localStorage.getItem('coc_prog_v1') || 'null');
      if (v1) s = { builders:v1.builders, prog:v1.lv };
    } catch(e){}
  }
  if (s){
    TH = Math.min(19, Math.max(8, +s.th || 8));
    BUILDERS = Math.min(6, Math.max(2, +s.builders || 4));
    POTIONS = Math.min(3, Math.max(0, Math.round(+s.potions || 0)));
    PROG = (s.prog && typeof s.prog === 'object') ? s.prog : {};
    BH = Math.min(10, Math.max(1, +s.bh || 8));
    PROGBB = (s.prog2 && typeof s.prog2 === 'object') ? s.prog2 : {};
  }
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
function progMap(){ return NIGHT ? PROGBB : PROG; }
function curBuilders(){ return NIGHT ? (BH >= 6 ? 2 : 1) : BUILDERS; }
function resList(){ return NIGHT ? ['全部','金币','圣水'] : ['全部','金币','圣水','暗重油']; }
function curOf(it){ const n = parseInt(progMap()[it.en], 10); return isNaN(n) ? 0 : n; }

/* ---------- 控件 ---------- */
function applyModeUI(){
  const showQ = PROG_MODE || CALC_MODE;
  document.getElementById('bldRow').classList.toggle('hide', !showQ || NIGHT);
  document.getElementById('potionRow').classList.toggle('hide', !showQ || NIGHT);
  document.getElementById('progParams').style.marginTop = (showQ && !NIGHT) ? '9px' : '0';
  document.getElementById('resRow').classList.toggle('hide', PROG_MODE);
  const allBtn = document.querySelector('#modeRow button[data-m="all"]');
  if (allBtn) allBtn.classList.toggle('hide', PROG_MODE || CALC_MODE);
  const rs = document.getElementById('btnReset');
  if (rs) rs.classList.toggle('hide', !PROG_MODE);
  syncStickyOffsets();
}
function syncCatOverflow(){
  const box = document.getElementById('catRow'), wrap = document.getElementById('catStripWrap');
  if (box && wrap) wrap.classList.toggle('can-scroll', box.scrollWidth > box.clientWidth + 6);
}
function scrollChipIntoView(box, el){
  if (!box || !el || box.scrollWidth <= box.clientWidth + 1) return;
  const br = box.getBoundingClientRect(), er = el.getBoundingClientRect();
  if (er.left < br.left + 4) box.scrollLeft -= (br.left + 12 - er.left);
  else if (er.right > br.right - 22) box.scrollLeft += (er.right - (br.right - 28));
}
let floatHeadEl = null, floatHeadTblKey = '';
function syncStickyOffsets(){
  const c = document.querySelector('.ctrl');
  if (c) document.documentElement.style.setProperty('--ctrlH', Math.round(c.getBoundingClientRect().height) + 'px');
  syncCatOverflow();
  syncFloatHead();
}
function syncFloatHead(){
  const ctrl = document.querySelector('.ctrl');
  if (!ctrl) return;
  const limit = ctrl.getBoundingClientRect().bottom;
  const hh = 40;
  let best = null;
  for (const wrap of document.querySelectorAll('.sec .tbl-wrap')){
    const tbl = wrap.querySelector('table');
    if (!tbl || !tbl.querySelector('thead th')) continue;
    const r = tbl.getBoundingClientRect();
    const wRect = wrap.getBoundingClientRect();
    if (r.top < limit - 2 && r.bottom > limit + hh + 4){
      if (!best || r.top > best.r.top) best = { wrap, tbl, r, wRect };
    }
  }
  if (!best){
    if (floatHeadEl){ floatHeadEl.remove(); floatHeadEl = null; floatHeadTblKey = ''; }
    return;
  }
  const {wrap, tbl, r, wRect} = best;
  if (!floatHeadEl){
    floatHeadEl = document.createElement('div');
    floatHeadEl.className = 'float-head';
    floatHeadEl.id = 'floatHead';
    document.body.appendChild(floatHeadEl);
    floatHeadTblKey = '';
  }
  const key = (tbl.querySelector('thead').innerText || '') + '|' + (wrap.className) + '|' + (tbl.getAttribute('style') || '');
  if (key !== floatHeadTblKey || !floatHeadEl.firstChild || floatHeadEl.dataset.forTbl !== tbl.dataset.fhId){
    if (!tbl.dataset.fhId) tbl.dataset.fhId = String(Math.random()).slice(2);
    floatHeadEl.dataset.forTbl = tbl.dataset.fhId;
    floatHeadTblKey = key;
    const cg = tbl.querySelector('colgroup');
    const clon = tbl.cloneNode(false);
    clon.style.borderRadius = '0';
    clon.style.margin = '0';
    clon.innerHTML = (cg ? cg.outerHTML : '') + tbl.querySelector('thead').outerHTML;
    floatHeadEl.innerHTML = '';
    floatHeadEl.appendChild(clon);
  }
  const cw = floatHeadEl.querySelector('table');
  cw.style.width = r.width + 'px';
  // 逐列复制实际像素宽度，保证与下方数据列完全对齐
  const srcCols = tbl.querySelectorAll('colgroup col');
  const dstCols = cw.querySelectorAll('colgroup col');
  srcCols.forEach((c, i)=>{
    const cs = tbl.querySelector('colgroup') ? c.getBoundingClientRect().width : 0;
    if (dstCols[i] && cs) dstCols[i].style.width = cs + 'px';
  });
  floatHeadEl.style.left = wRect.left + 'px';
  floatHeadEl.style.top = Math.max(0, limit) + 'px';
  floatHeadEl.style.width = wRect.width + 'px';
  floatHeadEl.style.height = (floatHeadEl.querySelector('thead')?.getBoundingClientRect().height || hh) + 'px';
  cw.style.transform = `translateX(${-wrap.scrollLeft}px)`;
}
window.addEventListener('scroll', syncFloatHead, { passive: true });
document.addEventListener('scroll', e=>{ if (e.target && e.target.classList && e.target.classList.contains('tbl-wrap')) syncFloatHead(); }, true);
function renderWorld(){
  document.querySelectorAll('#worldRow button[data-w]').forEach(b=>{
    b.classList.toggle('on', (b.dataset.w === 'bb') === NIGHT);
    b.onclick = ()=>{
      const night = b.dataset.w === 'bb';
      if (night === NIGHT) return;
      NIGHT = night;
      CALC = NIGHT ? CALC_STORE.bb : CALC_STORE.home;
      PICK_CAT = '全部'; PICK_EN = '';
      CALC_MODE = false; PROG_MODE = false; MODE = 'th';
      CAT = '全部'; RESF = '全部';
      if (NIGHT && !(BH >= 1)) BH = 8;
      applyResSet();
      refreshAll();
    };
  });
}
function renderMode(){
  const curM = CALC_MODE ? 'calc' : (PROG_MODE ? 'prog' : (MODE === 'all' ? 'all' : 'browse'));
  document.querySelectorAll('#modeRow button[data-m]').forEach(b=>{
    b.classList.toggle('on', b.dataset.m === curM);
    b.onclick = ()=>{
      const m = b.dataset.m;
      PROG_MODE = m === 'prog';
      CALC_MODE = m === 'calc';
      MODE = m === 'all' ? 'all' : 'th';
      if (PROG_MODE){ RESF = '全部'; }
      renderMode(); applyModeUI(); renderTH(); renderRes(); render();
    };
  });
  applyModeUI();
}
function renderTH(){
  const box = document.getElementById('thRow');
  const showOn = PROG_MODE || MODE === 'th';
  let h = '';
  if (NIGHT){
    for (let b=1;b<=10;b++) h += `<button class="th-b ${b===BH&&showOn?'on':''}" data-bh="${b}">BH${b}</button>`;
  } else {
    for (let t=8;t<=19;t++) h += `<button class="th-b ${t===TH&&showOn?'on':''}" data-th="${t}">TH${t}</button>`;
  }
  box.innerHTML = h;
  box.querySelectorAll('button').forEach(b=>b.onclick=()=>{
    if (b.dataset.bh){ BH=+b.dataset.bh; } else { TH=+b.dataset.th; }
    MODE = 'th';
    saveProg(); renderMode(); applyModeUI(); renderTH(); render();
  });
  requestAnimationFrame(()=>scrollChipIntoView(box, box.querySelector('button.on')));
}
function renderBuilders(){
  const box = document.getElementById('bldRow');
  let h = '<span class="lab">工人</span>';
  // 工人上限 6：5 座工人小屋 + B.O.B 控制小屋（第 6 个，夜世界解锁）
  for (let i=2;i<=6;i++) h += `<button class="chip sm ${i===BUILDERS?'on':''}" data-b="${i}" title="${i===6?'5 座工人小屋 + B.O.B 小屋（第 6 个工人）':''}">${i}</button>`;
  h += `<button class="chip sm" id="btnReset" title="清空已填等级">清零</button>`;
  box.innerHTML = h;
  box.querySelectorAll('button[data-b]').forEach(b=>b.onclick=()=>{ BUILDERS=+b.dataset.b; saveProg(); renderBuilders(); render(); });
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
    POTIONS = +b.dataset.p; saveProg(); renderPotions(); render();
  });
}
function renderCat(){
  const box = document.getElementById('catRow');
  let h = '';
  const all = ['全部', ...CATSOF()];
  const catIc = {};
  for (const it of ITEMS()) if (!catIc[it.cat] && it.icons && Object.keys(it.icons).length) catIc[it.cat] = pickIcon(it, it.levels.length ? it.levels[it.levels.length-1].lv : 1);
  for (const c of all) {
    const ic = c === '全部' ? '<i class="c-grid"></i>' : (catIc[c] ? `<img class="c-ico" src="${catIc[c]}" alt="">` : '');
    h += `<button class="chip sm ${c===CAT?'on':''}" data-c="${c}">${ic}${c}</button>`;
  }
  box.innerHTML = h;
  box.querySelectorAll('button').forEach(b=>b.onclick=()=>{ CAT=b.dataset.c; renderCat(); render(); });
  syncCatOverflow();
  requestAnimationFrame(()=>{ scrollChipIntoView(box, box.querySelector('button.on')); syncCatOverflow(); });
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

/* ---------- 资源计算器 ---------- */
const CALC_KEY = 'coc_calc_plan_v1';
const PASS_PCTS = [0, 10, 15, 20];
let CALC_STORE = { home: [], bb: [], pass: { b: 0, r: 0 }, wallPay: 'g' }, CALC = CALC_STORE.home;
let calcRefocus = null;
function passP(v){ const n = +v; return PASS_PCTS.includes(n) ? n : 0; }
(function loadCalc(){
  try {
    const s = JSON.parse(localStorage.getItem(CALC_KEY) || 'null');
    if (s && typeof s === 'object'){
      for (const k of ['home','bb']){
        const pool = k === 'home' ? D.items : BB.items;
        if (Array.isArray(s[k])) CALC_STORE[k] = s[k].filter(r=>r && pool.some(it=>it.en===r.en)).map(r=>({
          en:r.en, cur:Math.max(0, parseInt(r.cur,10)||0), tgt:Math.max(1, parseInt(r.tgt,10)||1),
          qty:Math.max(1, Math.min(999, parseInt(r.qty,10)||1)),
          note: (typeof r.note === 'string' ? r.note.slice(0, 20) : '')
        }));
      }
      if (s.pass && typeof s.pass === 'object') CALC_STORE.pass = { b: passP(s.pass.b), r: passP(s.pass.r) };
      if (s.wallPay === 'e' || s.wallPay === 'g') CALC_STORE.wallPay = s.wallPay;
    }
  } catch(e){}
  CALC = NIGHT ? CALC_STORE.bb : CALC_STORE.home;
})();
function saveCalc(){
  try { localStorage.setItem(CALC_KEY, JSON.stringify(CALC_STORE)); } catch(e){}
}
function itemMaxLv(it){ return it.levels.reduce((m,L)=>Math.max(m,L.lv),0); }
function itemMinTgtLv(it){ return it.levels.reduce((m,L)=>Math.min(m,L.lv), 99) === 99 ? 1 : Math.max(1, it.levels[0].lv); }
function itemDefaultCur(it){
  const mx = itemMaxLv(it);
  return Math.min(mx - 1, Math.max(0, curOf(it)));
}
function itemDefaultTgt(it, cur){
  const mx = itemMaxLv(it), capMx = maxLvAt(it, capNow());
  let t = capMx > cur ? capMx : mx;
  if (t <= cur) t = mx;
  return Math.max(cur + 1, Math.min(mx, t));
}
function availCountAt(it, th){
  if (it.count && Object.keys(it.count).length) return it.count[String(th)] || 0;
  return maxLvAt(it, th) > 0 ? 1 : 0;
}
function addCalcItem(it, useDefaults){
  const cur = useDefaults ? itemDefaultCur(it) : 0;
  CALC.push({ en: it.en, cur, tgt: itemDefaultTgt(it, cur), qty: Math.max(1, availCountAt(it, capNow())), note: '' });
  saveCalc();
}
/* 黄金令牌口径：建筑工人加成 -> 建筑/陷阱/城墙资源费/英雄；研究加成 -> 实验室（含夜世界星空实验室）与宠物。
   英雄装备只耗矿石，不吃令牌折扣；宝石与城墙戒指数量也不打折。 */
function passKind(it){
  if (it.cat === '英雄装备') return '';
  return (PET_CATS.includes(it.cat) || LAB_CATS.includes(it.cat)) ? 'r' : 'b';
}
function boostCost(c, pct){
  c = c || 0;
  if (!pct || c <= 0) return c;
  return Math.ceil(c * (100 - pct) / 100 - 1e-7);  // 费用小数向上取整，逐级算完再乘数量
}
function boostTime(m, pct){
  m = m || 0;
  if (!pct || m <= 0) return m;
  const raw = m * (100 - pct) / 100;
  if (m < 30) return Math.ceil(raw * 60 - 1e-7) / 60;       // 不足 30 分：仅小数秒向上取整（返回分钟，可为小数）
  if (m <= 1440) return Math.floor(raw / 10 + 1e-7) * 10;   // 30 分–1 天：向下取整到 10 分钟
  return Math.floor(raw / 60 + 1e-7) * 60;                  // 超过 1 天：向下取整到小时
}
function fmtCalcT(m){
  if (m == null || m <= 0) return '—';
  if (Math.abs(m - Math.round(m)) < 1e-8) return fmtT(m);
  const s = Math.ceil(m * 60 - 1e-7), mi = Math.floor(s / 60), ss = s % 60;
  return (mi ? mi + ' 分' : '') + (ss ? (mi ? ' ' : '') + ss + ' 秒' : '') || '不足 1 秒';
}
/* 城墙 Lv5+ 可金币或圣水同价升级（Lv1 免费，Lv2–4 只能金币）；切换只改变计入哪个资源桶 */
function wallPayMode(){ return CALC_STORE.wallPay === 'e' ? 'e' : 'g'; }
function rowResOf(it, L){
  if (it.cat === '城墙' && L.altRes === '圣水' && wallPayMode() === 'e') return '圣水';
  return L.res;
}
/* 跨大本营批量计划纯函数：存量组从 curLv 逐本推进到各本目标；每本 availCountAt 差额为新增组，从 Lv0（含 Lv1 建造）起 */
function buildThPlan(it, opt){
  const UNIT = NIGHT ? 'BH' : 'TH';
  const minLv = it.levels.length ? it.levels[0].lv : 1;
  const thStart = Math.max(1, parseInt(opt.thStart, 10) || 1);
  const thEnd = Math.max(thStart, parseInt(opt.thEnd, 10) || thStart);
  const maxLv = itemMaxLv(it);
  const capStart = maxLvAt(it, thStart) || maxLv;
  const fixedTgt = Math.max(1, Math.min(maxLv, parseInt(opt.fixedTgt, 10) || maxLv));
  const targetAt = th => Math.min(maxLvAt(it, th), opt.mode === 'fixed' ? fixedTgt : maxLv);
  const qtyOld = Math.max(0, Math.min(999, parseInt(opt.qtyOld, 10) || 0));
  const qtyNew0 = Math.max(0, Math.min(999, parseInt(opt.qtyNew0, 10) || 0));
  const baseCur = Math.max(0, Math.min(capStart, parseInt(opt.curLv, 10) || 0));
  const groups = [];
  if (qtyOld > 0) groups.push({ cur: baseCur, qty: qtyOld, tag: '存量' });
  const rows = [];
  for (let th = thStart; th <= thEnd; th++){
    if (th > thStart){
      const add = Math.max(0, availCountAt(it, th) - availCountAt(it, th - 1));
      if (add > 0) groups.push({ cur: 0, qty: add, tag: UNIT + th + '新建' });
    }
    const des = targetAt(th);
    for (const g of groups){
      if (des > g.cur){
        const label = g.tag === '存量' ? (`存量·至${UNIT}${th}`) : g.tag;
        rows.push({ en: it.en, cur: g.cur, tgt: des, qty: g.qty, note: label.slice(0, 20) });
        g.cur = des;
      }
    }
  }
  if (qtyNew0 > 0){
    const desEnd = targetAt(thEnd);
    if (desEnd > 0) rows.push({ en: it.en, cur: 0, tgt: desEnd, qty: qtyNew0, note: '指定新建·Lv1起' });
  }
  return rows;
}
function calcRowCalc(it, row){
  const lvls = it.levels.filter(L => L.lv > row.cur && L.lv <= row.tgt);
  const qty = row.qty;
  const kind = passKind(it), pct = kind ? passP(CALC_STORE.pass[kind]) : 0;
  const r = {g:0,e:0,d:0,gem:0,t:0,rawG:0,rawE:0,rawD:0,rawT:0,flexInG:0,flexInE:0,pct,kind,steps:0,qty,lvls,ore:{shiny_ore:0,glowy_ore:0,starry_ore:0},reqMin:0,reqMax:0,w:0,lab:0,pet:0,hero:0};
  for (const L of lvls){
    const rawC = L.cost || 0, rawM = L.time || 0;
    const unitC = (L.res === '金币' || L.res === '圣水' || L.res === '暗重油') ? boostCost(rawC, pct) : rawC;
    const unitM = boostTime(rawM, pct);
    const c = unitC * qty, rc = rawC * qty, res = rowResOf(it, L);
    if (res === '金币'){ r.g += c; r.rawG += rc; }
    else if (res === '圣水'){ r.e += c; r.rawE += rc; }
    else if (res === '暗重油'){ r.d += c; r.rawD += rc; }
    else if (res === '宝石') r.gem += c;
    if (L.altRes === '圣水'){ if (res === '圣水') r.flexInE += c; else r.flexInG += c; }
    if (L.ore) for (const k in r.ore) if (L.ore[k]) r.ore[k] += L.ore[k] * qty;
    r.t += unitM * qty; r.rawT += rawM * qty;
    r.steps += qty;
    if (L.th){ r.reqMax = Math.max(r.reqMax, L.th); if (!r.reqMin) r.reqMin = L.th; }
  }
  if (PET_CATS.includes(it.cat)) r.pet = r.t;
  else if (LAB_CATS.includes(it.cat)) r.lab = r.t;
  else if (HERO_CATS.includes(it.cat)) r.hero = r.t;
  else r.w = r.t;
  return r;
}
let PICK_CAT = '全部', PICK_EN = '';
function passSelOpts(v){ return PASS_PCTS.map(p=>`<option value="${p}" ${p===v?'selected':''}>${p ? p+'%' : '0%（未解锁）'}</option>`).join(''); }
function passPanelHTML(){
  const b = passP(CALC_STORE.pass.b), r = passP(CALC_STORE.pass.r);
  return `<div class="calc-pass">
    <div class="calc-bar">
      <span class="calc-lab gold">黄金令牌</span>
      <span class="calc-lab">建筑工人加成</span><select class="calc-sel" id="calcPassB" style="min-width:132px">${passSelOpts(b)}</select>
      <span class="calc-lab">研究加成</span><select class="calc-sel" id="calcPassR" style="min-width:132px">${passSelOpts(r)}</select>
      <button class="chip sm ${!b&&!r?'on':''}" id="calcPassNone">无折扣</button>
      <button class="chip sm ${b===20&&r===20?'on':''}" id="calcPassMax">满档 20% 参考</button>
      <span class="calc-lab" id="passStateNote" style="margin-left:auto;color:${b||r?'#f6bd3c':'#93a3be'}">${b||r ? `已计入：建筑 ${b}% · 研究 ${r}%` : '未计入令牌折扣'}</span>
    </div>
    <div class="calc-bar" style="margin-top:9px">
      <span class="calc-lab gold">城墙 Lv5+ 费用</span>
      <button class="chip sm ${wallPayMode()==='g'?'on':''}" id="wallPayG">用金币刷</button>
      <button class="chip sm ${wallPayMode()==='e'?'on':''}" id="wallPayE">用圣水刷</button>
      <span class="calc-lab">升到 <b>Lv5</b> 起可金币或圣水 <b>1:1 同价</b>任选；<b>Lv1 新建免费、瞬时</b>，Lv2–4 只能金币。切换只改变费用计入哪个桶，下方汇总卡同时标出可改用另一种资源的部分。</span>
    </div>
    <div class="tip-inline"><b>买令牌不是一上来就给 20%</b>：建筑工人加成与研究加成要在月度奖励路线上分 <b>10% → 15% → 20%</b> 三档解锁（且要手动领取对应档奖励），具体所需积分随赛季路线调整，以游戏内「特权 / Perks」页为准。加成只到当月月底，下月清零重解锁；本月买过令牌，下个月也不会继承折扣。这里按<b>你选的当前档位对清单里每一级都生效</b>做静态估算，不模拟月中逐步升档。建筑工人加成覆盖建筑、陷阱、城墙（资源费）、英雄；研究加成覆盖实验室（含星空实验室）与宠物；<b>英雄装备矿石、宝石、城墙戒指数量均不打折</b>。</div>
  </div>`;
}
function calcPickerHTML(){
  return `<div class="calc-panel">
    <h3>添加升级项目 <span>当前等级填 0 表示未建造（从 Lv1 建到目标级）；同种建筑等级不一致可分行添加</span></h3>
    <div class="calc-bar">
      <span class="calc-lab">分类</span><select class="calc-sel" id="calcPickCat" style="min-width:130px"></select>
      <span class="calc-lab">项目</span><select class="calc-sel" id="calcPickItem"></select>
      <span class="calc-lab">当前 Lv</span><input type="number" class="calc-num" id="calcPickCur" min="0">
      <span class="arrow">→</span>
      <span class="calc-lab">目标 Lv</span><input type="number" class="calc-num" id="calcPickTgt" min="1">
      <span class="calc-lab">数量</span><input type="number" class="calc-num" id="calcPickQty" min="1" max="999">
      <button class="chip sm on" id="calcAddBtn" style="padding:6px 16px;font-weight:700">＋ 加入计算</button>
    </div>
    <div class="tip-inline">当前等级默认带入「我的进度」已填数值（未填则为 0）；目标等级默认取当前${NIGHT ? ' BH' : '大本营'}可达上限。填好后点「＋ 加入计算」。点击清单任意一行可展开每一级的费用、时间与所需${NIGHT ? ' BH' : '大本营'}。</div>
    <div class="calc-plan">
      <h3>按大本营跨度批量生成 <span>解决跨本新增数量、新建 Lv1 起步、速本存量不满三种混在一起的问题——自动生成多行，可先预览</span></h3>
      <div class="calc-bar">
        <span class="calc-lab">分类</span><select class="calc-sel" id="planCat" style="min-width:110px"></select>
        <span class="calc-lab">项目</span><select class="calc-sel" id="planItem"></select>
        <span class="calc-lab" id="planUnitLab">从大本营</span><select class="calc-sel" id="planThStart" style="min-width:82px"></select>
        <span class="arrow">→</span>
        <span class="calc-lab">到大本营</span><select class="calc-sel" id="planThEnd" style="min-width:82px"></select>
        <span class="calc-lab">目标</span><select class="calc-sel" id="planMode" style="min-width:138px">
          <option value="max">各阶段升到本满级</option><option value="fixed">统一升到固定等级</option>
        </select>
        <span class="calc-lab" id="planFixedWrap" style="display:none">Lv<input type="number" class="calc-num" id="planFixedLv" min="1" value="20" style="margin-left:4px"></span>
      </div>
      <div class="calc-bar" style="margin-top:8px">
        <span class="calc-lab">存量老建筑当前 Lv</span><input type="number" class="calc-num" id="planCurLv" min="0" value="0">
        <span class="calc-lab">数量</span><input type="number" class="calc-num" id="planQtyOld" min="0" max="999" value="1">
        <span class="calc-lab">另有未建数量</span><input type="number" class="calc-num" id="planQtyNew" min="0" max="999" value="0">
        <span class="calc-lab" id="planCapHint" style="color:#8ea0bd"></span>
        <button class="chip sm on" id="planAddBtn" style="margin-left:auto;padding:6px 16px;font-weight:700">＋ 生成并加入清单</button>
      </div>
      <div class="calc-preview" id="planPreview"></div>
      <div class="tip-inline">规则：① <b>存量老建筑</b>（数量可改）从「当前 Lv」逐本升（默认取「我的进度」，未填进度则取当前本满级；速本可直接改小，若同种建筑等级参差不齐，分不同等级生成多次即可累加）。② 从「到本营」跨度内每个本相对上一本的<b>官方可建数量增量</b>（如 9→10 本城墙 250→275 自动拆出 25 面、加农炮 5→6 拆出 1 个），<b>自动按 Lv0（含 Lv1 建造）升到该本目标</b>。③「另有未建数量」用于人已在目标本、但新增建筑还没买的情况：从 Lv0 直接升到终点目标（连续升多级的总费用与总工时等于逐级相加，中途停不停结果一样）。</div>
    </div>
    ${passPanelHTML()}
  </div>`;
}
function syncPassPanel(){
  const b = passP(CALC_STORE.pass.b), r = passP(CALC_STORE.pass.r);
  const bEl = document.getElementById('calcPassB'), rEl = document.getElementById('calcPassR');
  if (bEl) bEl.value = String(b);
  if (rEl) rEl.value = String(r);
  const bn = document.getElementById('calcPassNone'), bm = document.getElementById('calcPassMax'), nt = document.getElementById('passStateNote');
  if (bn) bn.classList.toggle('on', !b && !r);
  if (bm) bm.classList.toggle('on', b === 20 && r === 20);
  if (nt){ nt.textContent = (b || r) ? `已计入：建筑 ${b}% · 研究 ${r}%` : '未计入令牌折扣'; nt.style.color = (b || r) ? '#f6bd3c' : '#93a3be'; }
  const wg = document.getElementById('wallPayG'), we = document.getElementById('wallPayE');
  if (wg) wg.classList.toggle('on', wallPayMode() === 'g');
  if (we) we.classList.toggle('on', wallPayMode() === 'e');
}
let PLAN_CAT = '城墙', PLAN_EN = 'Wall';
function bindCalcPicker(){
  const catEl = document.getElementById('calcPickCat'), itEl = document.getElementById('calcPickItem');
  const curEl = document.getElementById('calcPickCur'), tgtEl = document.getElementById('calcPickTgt'), qtyEl = document.getElementById('calcPickQty');
  catEl.innerHTML = `<option value="全部">全部分类</option>` + CATSOF().map(c=>`<option value="${c}">${c}</option>`).join('');
  curCatApply();
  function curCatApply(){
    if (!CATSOF().includes(PICK_CAT) && PICK_CAT !== '全部') PICK_CAT = '全部';
    catEl.value = PICK_CAT;
  }
  function fillItems(keepEn){
    const pool = ITEMS().filter(it => PICK_CAT === '全部' || it.cat === PICK_CAT);
    let h = '';
    for (const c of CATSOF()){
      const sub = pool.filter(it => it.cat === c);
      if (!sub.length) continue;
      h += `<optgroup label="${c}">` + sub.map(it=>`<option value="${it.en}">${it.cn}（${it.en} · 满级 Lv${itemMaxLv(it)}）</option>`).join('') + '</optgroup>';
    }
    itEl.innerHTML = h || '<option value="">无可选项目</option>';
    const has = pool.some(it => it.en === keepEn);
    itEl.value = has ? keepEn : (pool[0] ? pool[0].en : '');
    PICK_EN = itEl.value;
    syncDefaults();
  }
  function syncDefaults(){
    const it = ITEMS().find(x=>x.en === itEl.value);
    if (!it) return;
    PICK_EN = it.en;
    curEl.max = itemMaxLv(it) - 1;
    curEl.value = itemDefaultCur(it);
    tgtEl.max = itemMaxLv(it);
    tgtEl.value = itemDefaultTgt(it, +curEl.value);
    qtyEl.value = Math.max(1, availCountAt(it, capNow()));
  }
  catEl.onchange = ()=>{ PICK_CAT = catEl.value; fillItems(''); };
  itEl.onchange = ()=>{ PICK_EN = itEl.value; syncDefaults(); };
  fillItems(PICK_EN);
  document.getElementById('calcAddBtn').onclick = ()=>{
    const it = ITEMS().find(x=>x.en === itEl.value);
    if (!it) return;
    const mx = itemMaxLv(it);
    let c = parseInt(curEl.value, 10); if (isNaN(c)) c = 0;
    c = Math.max(0, Math.min(mx - 1, c));
    let t = parseInt(tgtEl.value, 10); if (isNaN(t)) t = c + 1;
    t = Math.max(c + 1, Math.min(mx, t));
    let q = parseInt(qtyEl.value, 10); if (isNaN(q)) q = 1;
    q = Math.max(1, Math.min(999, q));
    CALC.push({en:it.en, cur:c, tgt:t, qty:q, note:''});
    PICK_CAT = catEl.value; PICK_EN = itEl.value;
    saveCalc();
    updateCalcResults();
  };
  document.getElementById('calcPassB').onchange = e=>{ CALC_STORE.pass.b = passP(e.target.value); saveCalc(); syncPassPanel(); updateCalcResults(); };
  document.getElementById('calcPassR').onchange = e=>{ CALC_STORE.pass.r = passP(e.target.value); saveCalc(); syncPassPanel(); updateCalcResults(); };
  document.getElementById('calcPassNone').onclick = ()=>{ CALC_STORE.pass = {b:0, r:0}; saveCalc(); syncPassPanel(); updateCalcResults(); };
  document.getElementById('calcPassMax').onclick = ()=>{ CALC_STORE.pass = {b:20, r:20}; saveCalc(); syncPassPanel(); updateCalcResults(); };
  document.getElementById('wallPayG').onclick = ()=>{ CALC_STORE.wallPay = 'g'; saveCalc(); syncPassPanel(); updateCalcResults(); };
  document.getElementById('wallPayE').onclick = ()=>{ CALC_STORE.wallPay = 'e'; saveCalc(); syncPassPanel(); updateCalcResults(); };

  /* ---- 跨大本营生成器 ---- */
  const pCat = document.getElementById('planCat'), pIt = document.getElementById('planItem');
  const pThS = document.getElementById('planThStart'), pThE = document.getElementById('planThEnd');
  const pMode = document.getElementById('planMode'), pFixWrap = document.getElementById('planFixedWrap'), pFix = document.getElementById('planFixedLv');
  const pCur = document.getElementById('planCurLv'), pQtyO = document.getElementById('planQtyOld'), pQtyN = document.getElementById('planQtyNew');
  const pHint = document.getElementById('planCapHint'), pPrev = document.getElementById('planPreview');
  const uRange = NIGHT ? {min:1, max:10, cur:BH, unit:'BH'} : {min:8, max:19, cur:TH, unit:'TH'};
  document.getElementById('planUnitLab').textContent = NIGHT ? '从 BH' : '从大本营';
  pThS.innerHTML = pThE.innerHTML = Array.from({length: uRange.max - uRange.min + 1}, (_,i)=>uRange.min+i)
    .map(v=>`<option value="${v}">${uRange.unit}${v}</option>`).join('');

  function planDefaults(){
    const thS = +pThS.value;
    pThE.value = String(Math.max(thS, Math.min(uRange.max, Math.max(thS, +pThE.value))));
    const it = ITEMS().find(x=>x.en === pIt.value);
    if (!it) return;
    const capMx = maxLvAt(it, thS), mx = itemMaxLv(it);
    const pc = curOf(it);
    pCur.max = capMx || mx - 1;
    pCur.value = pc > 0 ? Math.min(capMx || pc, pc) : capMx;
    pQtyO.value = availCountAt(it, thS);
    pQtyN.value = 0;
    pFix.value = Math.min(mx, Math.max(maxLvAt(it, +pThE.value) || mx, itemMinTgtLv(it)));
    syncPlanUI();
  }
  function syncPlanUI(){
    pFixWrap.style.display = pMode.value === 'fixed' ? '' : 'none';
    const it = ITEMS().find(x=>x.en === pIt.value);
    if (!it) return;
    const thS = Math.min(+pThS.value, +pThE.value), thE = Math.max(+pThS.value, +pThE.value);
    const rows = buildThPlan(it, {thStart:thS, thEnd:thE, curLv:+pCur.value, qtyOld:+pQtyO.value, qtyNew0:+pQtyN.value, mode:pMode.value, fixedTgt:+pFix.value});
    const capS = maxLvAt(it, thS), nS = availCountAt(it, thS);
    pHint.textContent = `${uRange.unit}${thS} 可建 ${nS} 个 · 本满级 Lv${capS || '—'}`;
    if (!rows.length){
      pPrev.innerHTML = `<span>当前参数不会生成任何升级（起点已达目标或数量为 0）。可改小「存量老建筑当前 Lv」表示速本，或填「另有未建数量」。</span>`;
    } else {
      const pills = rows.slice(0, 16).map(r=>`<span class="pv-pill">Lv${r.cur}→${r.tgt} ×${r.qty}（${r.note}）</span>`).join('');
      pPrev.innerHTML = `<b style="color:#f6bd3c">预览（共生成 ${rows.length} 行）</b>${pills}${rows.length>16?`<span class="dim">… 等 ${rows.length} 行</span>`:''}`;
    }
  }
  function fillPlanItems(keepEn){
    const pool = ITEMS().filter(it => PLAN_CAT === '全部' || it.cat === PLAN_CAT);
    pCat.innerHTML = CATSOF().map(c=>`<option value="${c}" ${c===PLAN_CAT?'selected':''}>${c}</option>`).join('');
    pIt.innerHTML = pool.map(it=>`<option value="${it.en}">${it.cn}（${it.en} · 满级 Lv${itemMaxLv(it)}）</option>`).join('');
    if (pool.some(it=>it.en === keepEn)) pIt.value = keepEn;
    PLAN_EN = pIt.value;
  }
  fillPlanItems(PLAN_EN);
  pThS.value = String(uRange.cur); pThE.value = String(Math.min(uRange.max, uRange.cur + 1));
  planDefaults();
  pCat.onchange = ()=>{ PLAN_CAT = pCat.value; fillPlanItems(''); planDefaults(); };
  pIt.onchange = ()=>{ PLAN_EN = pIt.value; planDefaults(); };
  pThS.onchange = ()=>{
    const thS = +pThS.value;
    if (+pThE.value < thS) pThE.value = String(Math.min(uRange.max, thS + 1));
    planDefaults();
  };
  pThE.onchange = syncPlanUI;
  pMode.onchange = syncPlanUI;
  for (const el of [pCur, pQtyO, pQtyN, pFix]) el.oninput = syncPlanUI;
  document.getElementById('planAddBtn').onclick = ()=>{
    const it = ITEMS().find(x=>x.en === pIt.value);
    if (!it) return;
    const rows = buildThPlan(it, {thStart:+pThS.value, thEnd:+pThE.value, curLv:+pCur.value, qtyOld:+pQtyO.value, qtyNew0:+pQtyN.value, mode:pMode.value, fixedTgt:+pFix.value});
    if (!rows.length) return;
    for (const r of rows) CALC.push(r);
    saveCalc();
    updateCalcResults();
    const w = document.getElementById('calcListWrap');
    if (w) w.scrollIntoView({behavior:'smooth', block:'start'});
  };
}

function renderCalc(){
  document.getElementById('body').innerHTML = calcPickerHTML() + '<div id="calcListWrap"></div>';
  bindCalcPicker();
  updateCalcResults();
}

function updateCalcResults(){
  const sumEl = document.getElementById('sum');
  const wrap = document.getElementById('calcListWrap');
  if (!sumEl || !wrap) return;
  const UNIT = NIGHT ? 'BH' : 'TH', CAP = capNow();
  const shown = CALC.map((row, idx)=>({row, idx, it:ITEMS().find(x=>x.en===row.en)})).filter(x=>x.it);
  const filtered = shown.filter(({it})=>{
    if (CAT !== '全部' && it.cat !== CAT) return false;
    if (Q && !(it.cn.includes(Q) || it.en.toLowerCase().includes(Q.toLowerCase()))) return false;
    return true;
  }).filter(({it, row})=>{
    if (RESF === '全部') return true;
    for (const L of it.levels) if (L.lv > row.cur && L.lv <= row.tgt && rowResOf(it, L) === RESF) return true;
    return false;
  });

  let Tg=0,Te=0,Td=0,Tgem=0,Tt=0,Tlab=0,Tpet=0,maxReq=0,totalSteps=0;
  let TrawG=0,TrawE=0,TrawD=0,TrawT=0,TflexInG=0,TflexInE=0;
  const Tore = {shiny_ore:0,glowy_ore:0,starry_ore:0};
  const calcRows = filtered.map(x=>{
    const r = calcRowCalc(x.it, x.row);
    Tg+=r.g; Te+=r.e; Td+=r.d; Tgem+=r.gem; Tt+=r.t;
    TrawG+=r.rawG; TrawE+=r.rawE; TrawD+=r.rawD; TrawT+=r.rawT;
    TflexInG+=r.flexInG; TflexInE+=r.flexInE;
    Tlab+=r.lab; Tpet+=r.pet;
    Tore.shiny_ore+=r.ore.shiny_ore; Tore.glowy_ore+=r.ore.glowy_ore; Tore.starry_ore+=r.ore.starry_ore;
    maxReq = Math.max(maxReq, r.reqMax); totalSteps += r.steps;
    return Object.assign({}, x, {r});
  });
  const passOn = !!(passP(CALC_STORE.pass.b) || passP(CALC_STORE.pass.r));
  const saveSub = (cur, raw) => (raw !== cur) ? `原价 ${fmt(raw)} · 省 ${fmt(raw-cur)}` : '按清单逐级汇总';
  // 队列：与我的进度一致——建筑/陷阱/英雄占工人线，实验室与宠物小屋各自单线程
  const bT = Tt - Tlab - Tpet;
  const WB = curBuilders();
  const dW = bT / (1440 * WB);
  const rawLab = Tlab / 1440;
  const dL = NIGHT ? rawLab : labAfterPotions(Tlab, POTIONS) / 1440;
  const dP = Tpet / 1440;
  const eta = Math.max(dW, dL, dP);
  const bn = !eta ? '' : (eta === dL ? (NIGHT ? '星空实验室' : '实验室') : (eta === dW ? '工人线' : '宠物小屋'));
  const dt = new Date(Date.now() + eta * 86400000);
  const card = (k,v,s,ic)=>`<div class="card"><div class="k">${ic||''}${k}</div><div class="v">${v}</div><div class="s">${s}</div></div>`;
  const ric = r => RESURI[r] ? `<img class="i" src="${RESURI[r]}">` : (r === '宝石' && GEM_URI ? `<img class="i" src="${GEM_URI}">` : '');
  let sHtml = '';
  sHtml += card('金币合计', fmt(Tg), saveSub(Tg, TrawG) + (TflexInG ? `<br><span style="white-space:nowrap">城墙可改圣水 ${fmt(TflexInG)}</span>` : ''), ric('金币'));
  sHtml += card(NIGHT ? '圣水合计（夜世界）' : '圣水合计', fmt(Te), saveSub(Te, TrawE) + (TflexInE ? `<br><span style="white-space:nowrap">城墙圣水刷墙 ${fmt(TflexInE)}</span>` : ''), ric('圣水'));
  if (NIGHT){
    if (Tgem) sHtml += card('宝石合计', fmtNum(Tgem), '特殊项目消耗', ric('宝石'));
  } else {
    sHtml += card('暗黑重油合计', fmt(Td), saveSub(Td, TrawD), ric('暗重油'));
  }
  const hasOre = Tore.shiny_ore || Tore.glowy_ore || Tore.starry_ore;
  if (hasOre){
    const oTxt = [['shiny_ore','闪'],['glowy_ore','流'],['starry_ore','星']].filter(([k])=>Tore[k]>0)
      .map(([k,n])=>`${n} ${fmtNum(Tore[k])}`).join('<br>');
    sHtml += `<div class="card"><div class="k"><img class="i" src="${OREURI.shiny_ore}">矿石合计</div><div class="v" style="font-size:18px">${oTxt}</div><div class="s">${passOn?'令牌不打折<br>闪 / 流 / 星':'闪/流/星 = 闪耀/流光/星辉'}</div></div>`;
  }
  sHtml += card('总工时（未并行）', (Tt/1440).toFixed(1) + ' 天',
    (TrawT !== Tt ? `未折扣 ${fmtCalcT(TrawT)} · 省 ${fmtCalcT(TrawT-Tt)}` : (Tt ? fmtCalcT(Tt) + ' · 共 ' + totalSteps + ' 档次' : '暂无升级工时')));
  sHtml += card(NIGHT ? '工人线工时' : '工人线（含英雄）', (bT/1440).toFixed(1) + ' 天', `${WB} 工人并行 ≈ ${Math.ceil(dW)} 天`);
  if (!NIGHT) sHtml += card(POTIONS ? '实验室（含药水）' : '实验室工时', dL.toFixed(1) + ' 天', POTIONS ? `每周 ${POTIONS} 瓶 · 原 ${rawLab.toFixed(1)} 天` : '单线程 · 不占工人');
  sHtml += card('预计完工', eta ? ('≈ ' + Math.ceil(eta) + ' 天') : (filtered.length ? '已满 / 瞬时' : '0 天'),
    eta ? `${dt.getMonth()+1}月${dt.getDate()}日 · ${bn}` : '无排队工时');
  const overNow = maxReq > CAP;
  sHtml += card('最高所需大本营', maxReq ? `${UNIT}${maxReq}` : '—',
    maxReq ? (overNow ? `当前 ${UNIT}${CAP} 不足` : `当前 ${UNIT}${CAP} 可满足${filtered.length!==shown.length ? ' · 按筛选统计' : ''}`) : '暂无清单项目');
  sumEl.innerHTML = sHtml;

  let html = '';
  if (!shown.length){
    html = `<div class="empty">清单还是空的<br>用上方「分类 / 项目」选好建筑，填当前等级、目标等级和数量后点「＋ 加入计算」；<br>也可以去「数据表」点开任意一行明细，点「＋ 加入资源计算器」。</div>`;
    wrap.innerHTML = html;
    return;
  }
  html += `<div class="sec"><div class="sec-h"><h2>计算清单</h2><span>${filtered.length === shown.length ? shown.length + ' 行' : `筛选显示 ${filtered.length} / ${shown.length} 行`}</span>
    <div style="margin-left:auto;display:flex;gap:6px;flex-wrap:wrap">
    <button class="chip sm" id="calcSetMaxBtn">全部目标设为当前${UNIT}上限</button>
    <button class="chip sm" id="calcClearBtn">清空清单</button></div></div>`;
  if (!filtered.length){
    html += `<div class="empty">当前分类 / 资源 / 搜索筛选下没有清单行（清单本身还有 ${shown.length} 行，把分类调回「全部」即可看到）</div>`;
  } else {
    const rico = (r,v)=> v ? `${RESURI[r]?`<img class="g-ico" src="${RESURI[r]}">`:''}${fmtNum(v)}` : '<span class="dim">—</span>';
    let sg=0,se=0,sd=0,st=0;
    const trs = [];
    for (const {row, idx, it, r} of calcRows){
      sg+=r.g; se+=r.e; sd+=r.d; st+=r.t;
      const mx = itemMaxLv(it);
      const over = r.reqMax > CAP;
      const unitT = r.qty ? r.t / r.qty : 0;
      const reqTxt = r.reqMax ? `${UNIT}${r.reqMax}` : '—';
      const reqSub = r.reqMax ? (r.reqMin && r.reqMin !== r.reqMax ? `<div class="mini-note">${UNIT}${r.reqMin} → ${UNIT}${r.reqMax}</div>` : (it.cat === '大本营' ? `<div class="mini-note">升至 ${UNIT}${row.tgt} 的前置</div>` : '')) : '';
      const oreBits = [];
      for (const [k,cn] of [['shiny_ore','闪'],['glowy_ore','流'],['starry_ore','星']]) if (r.ore[k]) oreBits.push(`${cn}${fmtNum(r.ore[k])}`);
      if (r.gem) oreBits.push(`${GEM_URI?`<img class="g-ico" src="${GEM_URI}">`:''}${fmtNum(r.gem)}`);
      const darkCell = (r.d || !oreBits.length) ? rico('暗重油', r.d) : oreBits.join(' ');
      trs.push(`<tr class="calc-row" data-ci="${idx}" style="cursor:pointer" title="点击展开 / 收起逐级费用明细">
        <td><div class="nm"><img src="${pickIcon(it, row.tgt)}"><div class="t"><b>${it.cn}</b><i>${it.cat} · ${it.en}</i>${row.note?`<span class="note-tag">${row.note}</span>`:''}</div></div></td>
        <td class="c"><div class="inpw" style="gap:4px"><input class="calc-num sm" type="number" data-ci="${idx}" data-f="cur" min="0" max="${mx-1}" value="${row.cur}"><span class="arrow">→</span><input class="calc-num sm" type="number" data-ci="${idx}" data-f="tgt" min="1" max="${mx}" value="${row.tgt}"></div><div class="mini-note">满级 Lv${mx}</div></td>
        <td class="c"><input class="calc-num sm" type="number" data-ci="${idx}" data-f="qty" min="1" max="999" value="${row.qty}"></td>
        <td class="c">${r.steps}<div class="mini-note">${r.lvls.length} 级 × ${row.qty}</div></td>
        <td class="cost">${rico('金币', r.g)}</td>
        <td class="cost">${rico('圣水', r.e)}</td>
        <td class="cost">${darkCell}</td>
        <td>${fmtCalcT(r.t)}${r.qty > 1 ? `<div class="mini-note">单座 ${fmtCalcT(unitT)}</div>` : ''}${r.rawT !== r.t ? `<div class="mini-note">原 ${fmtCalcT(r.rawT)}</div>` : ''}</td>
        <td class="c th-req ${over?'over':''}">${reqTxt}${reqSub}</td>
        <td class="c"><button class="del-btn" data-del="${idx}">移除</button></td>
      </tr>`);
    }
    trs.push(`<tr class="sub"><td>清单小计（${filtered.length} 行）</td><td class="c"></td><td class="c"></td><td class="c">${calcRows.reduce((a,x)=>a+x.r.steps,0)}</td>
      <td>${rico('金币',sg)}</td><td>${rico('圣水',se)}</td><td>${rico('暗重油',sd)}</td><td>${fmtCalcT(st)}</td><td class="c">最高 ${maxReq?UNIT+maxReq:'—'}</td><td></td></tr>`);
    html += `<div class="tbl-wrap"><table class="vt" style="min-width:1180px"><colgroup><col><col style="width:160px"><col style="width:72px"><col style="width:84px"><col style="width:128px"><col style="width:128px"><col style="width:128px"><col style="width:130px"><col style="width:136px"><col style="width:70px"></colgroup>
      <thead><tr><th>项目</th><th class="c">当前 → 目标</th><th class="c">数量</th><th class="c">升级档数</th><th class="r">金币</th><th class="r">圣水</th><th class="r">${NIGHT?'黑水 / 其他':'暗黑重油'}</th><th class="r">总时间</th><th class="c">所需${UNIT}</th><th class="c">操作</th></tr></thead>
      <tbody>${trs.join('')}</tbody></table></div>`;
  }
  html += `</div><div class="prog-tip"><b>口径说明</b>：当前等级 0 表示未建造，会把 Lv1（建造费与建造时间）算到目标等级；当前 ≥1 时只算 <code>当前+1 … 目标</code> 这些级。<b>总时间</b>是未并行的工时总和，「预计完工」才按工人数并行折算（工人线 = 建筑/陷阱/英雄总工时 ÷ 工人数；实验室与宠物小屋各走各的单线程）。「所需${UNIT}」是该等级区间要求的最高${NIGHT ? ' BH' : '大本营'}等级，红色表示超过上方当前选择的 ${UNIT}${CAP}。同种建筑等级不一致时，用上方「按大本营跨度批量生成」或分多行各填当前等级与数量即可，小计自动合并。多行同项目不会自动合并，便于保留「存量 / 新增」来源标签，也可直接改行内「当前 → 目标」与「数量」。<br><b>城墙与跨本口径</b>：城墙 <b>Lv1 新建免费、瞬时</b>（计入 0 费 0 工时），Lv2–4 只能金币，<b>Lv5 起可金币或圣水 1:1 同价</b>（按上方「城墙 Lv5+ 费用」开关分配到对应桶，另在汇总卡标出可调换额度）；城墙升级本身不占升级工时。跨本自动拆行以官方可建数量差额为准；若起始本还有没摆出来的建筑，可直接改生成后的行数量，或填「另有未建数量」。<br><b>黄金令牌规则</b>：本页按上方所选「建筑工人 / 研究加成」档位折算每一级的费用与时间（费用逐级向上取整后乘数量；时间 &lt;30 分精确到秒、30 分–1 天向下取整 10 分钟、&gt;1 天向下取整到小时），实验室再叠加研究药水折算。真实对局里：① 升级<b>开工瞬间锁价格</b>，之后解锁更高档位不退已扣资源；② 解锁更高档位时，只有当「新折扣后的完整时长」短于「当前剩余时长」才会压缩剩余时间（可能看起来像进度条回退），否则不变；③ 月底令牌失效不会拉长已在跑的剩余时间，但失效后新开的升级恢复原价原时，且下月需重新解锁档位。因此跨档排队时，把已解锁的实际档位填进去，结果才是对后续新开工那一批的估算。</div>`;
  wrap.innerHTML = html;

  const maxBtn = document.getElementById('calcSetMaxBtn');
  if (maxBtn) maxBtn.onclick = ()=>{
    for (const row of CALC){
      const it = ITEMS().find(x=>x.en===row.en); if (!it) continue;
      const capMx = maxLvAt(it, capNow());
      if (capMx > row.cur) row.tgt = capMx;
      row.cur = Math.min(row.cur, row.tgt - 1);
    }
    saveCalc(); updateCalcResults();
  };
  const clrBtn = document.getElementById('calcClearBtn');
  if (clrBtn) clrBtn.onclick = ()=>{
    if (confirm('清空当前世界的资源计算清单？（不影响「我的进度」里填的等级）')){ CALC.length = 0; saveCalc(); updateCalcResults(); }
  };
  wrap.querySelectorAll('button[data-del]').forEach(b=>b.onclick = (e)=>{
    e.stopPropagation();
    CALC.splice(+b.dataset.del, 1); saveCalc(); updateCalcResults();
  });
  wrap.querySelectorAll('input[data-ci]').forEach(inp=>{
    inp.oninput = ()=>{
      const i = +inp.dataset.ci, f = inp.dataset.f, row = CALC[i];
      if (!row) return;
      const it = ITEMS().find(x=>x.en===row.en); if (!it) return;
      const mx = itemMaxLv(it);
      let v = parseInt(inp.value, 10);
      if (isNaN(v)) return;
      if (f === 'cur'){
        row.cur = Math.max(0, Math.min(mx - 1, v));
        if (row.tgt <= row.cur) row.tgt = Math.min(mx, row.cur + 1);
        if (row.tgt <= row.cur) row.cur = Math.max(0, mx - 1);
      } else if (f === 'tgt'){
        row.tgt = Math.max(1, Math.min(mx, v));
        if (row.cur >= row.tgt) row.cur = Math.max(0, row.tgt - 1);
      } else if (f === 'qty'){
        row.qty = Math.max(1, Math.min(999, v));
      }
      saveCalc();
      calcRefocus = {i, f};
      clearTimeout(deb);
      deb = setTimeout(()=>{ updateCalcResults(); restoreCalcFocus(); }, 450);
    };
  });
  wrap.querySelectorAll('tr.calc-row').forEach(tr=>{
    tr.onclick = (e)=>{
      if (e.target.closest('input,button')) return;
      const next = tr.nextElementSibling;
      if (next && next.classList.contains('detail')){ next.remove(); return; }
      const row = CALC[+tr.dataset.ci];
      const it = ITEMS().find(x=>x.en===row.en); if (!it) return;
      const lvls = it.levels.filter(L => L.lv > row.cur && L.lv <= row.tgt);
      const pk = passKind(it), bpct = pk ? passP(CALC_STORE.pass[pk]) : 0;
      let cg=0,ce=0,cd=0,ct=0;
      const lines = lvls.map(L=>{
        const rawC = L.cost||0, rawT = L.time||0, res = rowResOf(it, L);
        const c = (L.res==='金币'||L.res==='圣水'||L.res==='暗重油') ? boostCost(rawC, bpct) : rawC;
        const t = boostTime(rawT, bpct);
        if (res==='金币') cg+=c; else if (res==='圣水') ce+=c; else if (res==='暗重油') cd+=c;
        ct += t;
        const costHtml = L.ore ? Object.keys(L.ore).filter(k=>L.ore[k]>0).map(k=>`${OREURI[k]?`<img class="g-ico" src="${OREURI[k]}">`:''}${fmtNum(L.ore[k])}`).join(' ')
          : `${RESURI[res]?`<img class="g-ico" src="${RESURI[res]}">`:''}${L.cost==null?(it.cat==='城墙'&&L.lv===1?'免费':'—'):fmtNum(c)}${c!==rawC?`<span class="dim" style="text-decoration:line-through;margin-left:5px;font-size:11px">${fmtNum(rawC)}</span>`:''}${L.altRes?`<div class="mini-note">${res==='圣水'?'已按圣水计（也可选金币）':'可用圣水同价替代'}</div>`:''}`;
        const tHtml = `${fmtCalcT(t)}${t!==rawT?`<div class="mini-note">原 ${fmtCalcT(rawT)}</div>`:''}`;
        return `<tr><td>Lv${L.lv}</td><td>${NIGHT?'BH':'TH'}${L.th||'—'}</td><td>${costHtml}</td><td>${tHtml}</td></tr>`;
      }).join('');
      const d = document.createElement('tr');
      d.className = 'detail';
      d.innerHTML = `<td colspan="10"><div class="det">
        <h4>${it.cn}：Lv${row.cur} → Lv${row.tgt} · 单座逐级明细（${bpct ? `已按${pk==='r'?'研究':'建筑工人'}加成 ${bpct}% 折算，划线为原价` : '未计入令牌折扣'}；清单已按数量 × ${row.qty} 汇总。单座区间合计：金币 ${fmtNum(cg)}、圣水 ${fmtNum(ce)}、黑水 ${fmtNum(cd)}，用时 ${fmtCalcT(ct)}）</h4>
        <div class="tbl-scroll"><table class="mini"><thead><tr><th>升到等级</th><th>所需${NIGHT?' BH':'大本营'}</th><th>单座费用</th><th>单座时间</th></tr></thead><tbody>${lines || '<tr><td colspan="4">没有可升级的等级</td></tr>'}</tbody></table></div>
      </div></td>`;
      tr.after(d);
    };
  });
}
function restoreCalcFocus(){
  if (!calcRefocus) return;
  const el = document.querySelector(`input[data-ci="${calcRefocus.i}"][data-f="${calcRefocus.f}"]`);
  if (el){ el.focus(); if (el.setSelectionRange){ try{ el.setSelectionRange(el.value.length, el.value.length); }catch(e){} } }
  calcRefocus = null;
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
  const isTHView = PROG_MODE || MODE === 'th';
  const CAP = capNow(), UNIT = NIGHT ? 'BH' : 'TH';
  const maxAtTH = maxLvAt(it, CAP);
  const rows = lvs.map(L=>{
    // 数据表：当前大本营可升的等级段；我的进度：当前大本营下的最高等级
    const hit = isTHView && (PROG_MODE ? L.lv === maxAtTH : (FLEX_CATS.includes(it.cat) ? (L.th||0) <= CAP : L.th === CAP));
    const cur = hit ? ' class="cur"' : '';
    let costTxt;
    if (L.ore){
      costTxt = Object.keys(L.ore).filter(k=>L.ore[k]>0)
        .map(k=>`${OREURI[k]?`<img class="g-ico" src="${OREURI[k]}">`:''}${fmtNum(L.ore[k])}`).join(' ');
    } else {
      const ic = RESURI[L.res] ? `<img class="g-ico" src="${RESURI[L.res]}">` : '';
      costTxt = L.cost==null ? (it.cat==='城墙' && L.lv===1 ? '免费放置' : '—') : ic+fmtNum(L.cost) + (L.altRes ? `<div class="mini-note">或圣水同价</div>` : '');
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
  return `<div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:10px"><button class="chip sm" data-calc-add="${it.en}">＋ 加入资源计算器</button><span class="dim" style="font-size:11.5px">带入上方输入的当前等级、目标等级与数量直接计算</span></div>
    ${sInfo.length?`<div class="stat-chips">${sInfo.map(x=>`<span>${x}</span>`).join('')}</div>`:''}
    ${strip?`<h4>各级外观</h4><div class="strip">${strip}</div>`:''}
    <h4>逐级明细${isTHView ? (PROG_MODE ? '（金色行为当前' + (NIGHT ? 'BH' : '大本营') + '下的最高等级）' : '（金色行为当前' + (NIGHT ? 'BH' : '大本营') + '可升等级）') : ''}</h4>
    <div class="tbl-scroll"><table class="mini"><thead><tr><th>等级</th><th>所需${NIGHT ? 'BH' : '大本营'}</th><th>费用</th><th>时间</th>${head}</tr></thead><tbody>${rows}</tbody></table></div>`;
}

function bindRows(){
  const span = PROG_MODE ? 4 : 7;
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

function refreshAll(){
  applyResSet(); renderWorld(); renderMode(); applyModeUI(); renderTH(); renderBuilders(); renderPotions(); renderCat(); renderRes(); render();
}
function render(){
  if (typeof floatHeadEl !== 'undefined' && floatHeadEl){ floatHeadEl.remove(); floatHeadEl = null; floatHeadTblKey = ''; }
  document.getElementById('sum').classList.toggle('calc-sum', CALC_MODE);
  if (CALC_MODE) renderCalc();
  else if (PROG_MODE) renderProg();
  else renderBrowse();
  if (calcRefocus){
    const el = document.querySelector(`input[data-ci="${calcRefocus.i}"][data-f="${calcRefocus.f}"]`);
    if (el){ el.focus(); if (el.setSelectionRange){ try{ el.setSelectionRange(el.value.length, el.value.length); }catch(e){} } }
    calcRefocus = null;
  }
  if (refocus){
    const el = document.querySelector('input.lv-in[data-en="'+refocus.replace(/"/g,'')+'"]');
    if (el){ el.focus(); if (el.setSelectionRange){ try{ el.setSelectionRange(el.value.length, el.value.length); }catch(e){} } }
    refocus = null;
  }
  syncFloatHead();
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
document.getElementById('btnClearFilter').onclick = ()=>{
  CAT = '全部'; RESF = '全部'; Q = ''; document.getElementById('q').value = '';
  renderCat(); renderRes(); render();
};
/* 委托绑定：明细行是展开时才动态插入的，也能命中 */
document.addEventListener('click', e=>{
  const btn = e.target.closest('button[data-calc-add]');
  if (!btn) return;
  const it = ITEMS().find(x=>x.en === btn.dataset.calcAdd);
  if (!it) return;
  e.stopPropagation();
  addCalcItem(it, true);
  PROG_MODE = false; CALC_MODE = true; MODE = 'th';
  CAT = '全部'; RESF = '全部'; Q = ''; document.getElementById('q').value = '';
  renderMode(); applyModeUI(); renderCat(); renderRes(); render();
  window.scrollTo({top:0, behavior:'smooth'});
});
/* 不导入文件，但阻止浏览器把拖进来的文件当网页直接打开 */
window.addEventListener('dragover', e=> e.preventDefault());
window.addEventListener('drop', e=> e.preventDefault());
applyResSet(); renderWorld(); renderMode(); applyModeUI(); renderTH(); renderBuilders(); renderPotions(); renderCat(); renderRes(); render();
syncStickyOffsets();
window.addEventListener('resize', syncStickyOffsets);
if (window.ResizeObserver){ new ResizeObserver(syncStickyOffsets).observe(document.querySelector('.ctrl')); }
</script>
</body>
</html>
"""

html = HTML.replace('__CSS__', CSS).replace('__DATA__', DATA).replace('__LOGO__', 'data:' + D['logo']['m'] + ';base64,' + D['logo']['b'])
open('部落冲突_TH8-TH19_全数据.html', 'w', encoding='utf-8').write(html)
print('生成 %.2f MB' % (len(html.encode('utf-8')) / 1048576))
