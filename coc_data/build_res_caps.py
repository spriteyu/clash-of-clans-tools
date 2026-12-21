# -*- coding: utf-8 -*-
"""为资源建筑补充逐级「容量 / 产量」数据（主世界 + 夜世界）。

来源：Clash of Clans Fandom Wiki 资源建筑条目（wiki_assets/*.json，2026-12-21 抓取）。
读取 page_data.json / bb_data.json，把容量 cap 与产量 prod（配合条目级 pu 单位：时/天）
写进每个等级；同时输出 res_caps.json 备查。
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda f: os.path.join(HERE, f)
WIKI = P('wiki_assets')

# 页面文件 -> 条目英文名
HOME_PAGES = {
    'Elixir_Collector_Home_Village.json': 'Elixir Collector',
    'Gold_Mine_Home_Village.json': 'Gold Mine',
    'Elixir_Storage_Home_Village.json': 'Elixir Storage',
    'Gold_Storage_Home_Village.json': 'Gold Storage',
    'Dark_Elixir_Drill.json': 'Dark Elixir Drill',
    'Dark_Elixir_Storage.json': 'Dark Elixir Storage',
}
BB_PAGES = {
    'Elixir_Collector_Builder_Base.json': 'Elixir Collector',
    'Gold_Mine_Builder_Base.json': 'Gold Mine',
    'Elixir_Storage_Builder_Base.json': 'Elixir Storage',
    'Gold_Storage_Builder_Base.json': 'Gold Storage',
    'Gem_Mine.json': 'Gem Mine',
}


def parse_wikitables(text):
    out = []
    for chunk in text.split('{|')[1:]:
        body = chunk.split('|}')[0]
        if 'wikitable' not in body and 'building-statistics' not in body:
            continue
        heads, rows, cur = [], [], None
        for raw in body.split('\n'):
            l = raw.strip()
            if not l:
                continue
            if l.startswith('!'):
                if cur is None:
                    heads.append(l)
                continue
            if l.startswith('|-'):
                if cur is not None:
                    rows.append(cur)
                cur = []
                continue
            if l.startswith('|'):
                if cur is None:
                    cur = []
                cur.append(l)
        if cur is not None:
            rows.append(cur)
        out.append((heads, rows))
    return out


def clean(cell):
    s = cell.strip()
    s = re.sub(r'^[|!]+', '', s).strip()
    while True:
        m = re.match(r'^(?:[a-zA-Z][\w-]*(?:\s*=\s*"[^"]*")?|"[^"]*")\s*\|', s)
        if not m:
            break
        s = s[m.end():].strip()
    s = re.sub(r'<ref[^>]*>.*?</ref>', '', s)
    s = re.sub(r'<ref[^>]*/>', '', s)
    s = re.sub(r'\[\[[^\]|]*\|([^\]]*)\]\]', r'\1', s)
    s = re.sub(r'\[\[([^\]]*)\]\]', r'\1', s)
    s = re.sub(r'\{\{[^{}]*\}\}', '', s)
    s = re.sub(r'<br\s*/?>', ' ', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = s.replace("''", '').replace(',', '').strip()
    return s


def row_cells(row):
    cells = []
    for c in row:
        if '||' in c and len(row) == 1:
            cells.extend(part for part in c.split('||'))
        else:
            cells.append(c)
    return [clean(c) for c in cells]


def num(s):
    if s is None:
        return None
    m = re.match(r'^(-?[\d.]+)', s.strip())
    if not m:
        return None
    v = float(m.group(1))
    return int(v) if v == int(v) else v


def prod_of(s):
    """'200/hr' -> (200, '时') ; '2.16/d' -> (2.16, '天')"""
    if not s:
        return None, None
    m = re.match(r'^([\d.]+)\s*/\s*(hr|h|d)', s.strip())
    if not m:
        return None, None
    v = float(m.group(1))
    if v == int(v):
        v = int(v)
    return v, ('天' if m.group(2) == 'd' else '时')


def parse_page(fname):
    j = json.load(open(os.path.join(WIKI, fname), encoding='utf-8'))
    wt = j['parse']['wikitext']
    for heads, rows in parse_wikitables(wt):
        hc = [clean(h) for h in heads]
        if not any('level' in x.lower() for x in hc):
            continue
        cap_idx = prod_idx = None
        for i, h in enumerate(hc):
            hl = h.lower()
            if cap_idx is None and 'capacity' in hl:
                cap_idx = i
            if prod_idx is None and hl.startswith('production rate'):
                prod_idx = i
            elif prod_idx is None and 'production per hour' in hl:
                prod_idx = i
        if cap_idx is None:
            continue
        out, unit = [], None
        for row in rows:
            cells = row_cells(row)
            if not cells or not re.match(r'^\d+$', cells[0]):
                continue
            lv = int(cells[0])
            cap = num(cells[cap_idx]) if cap_idx < len(cells) else None
            prod = None
            if prod_idx is not None and prod_idx < len(cells):
                prod, u = prod_of(cells[prod_idx])
                if u:
                    unit = u
            out.append({'lv': lv, 'cap': cap, 'prod': prod})
        return out, unit
    raise RuntimeError('未找到等级表: ' + fname)


def apply(data_file, pages):
    data = json.load(open(P(data_file), encoding='utf-8'))
    by_en = {it['en']: it for it in data['items']}
    caps_out = {}
    for fname, en in pages.items():
        rows, unit = parse_page(fname)
        it = by_en.get(en)
        if not it:
            print('  [跳过] %s 没有条目 %s' % (fname, en))
            continue
        lvs = it['levels']
        if len(rows) != len(lvs) or any(r['lv'] != L['lv'] for r, L in zip(rows, lvs)):
            print('  [警告] 等级数不一致 %s: wiki %d / 数据 %d，按等级号匹配' % (en, len(rows), len(lvs)))
        rmap = {r['lv']: r for r in rows}
        for L in lvs:
            r = rmap.get(L['lv'])
            if not r:
                continue
            if r['cap'] is not None:
                L['cap'] = r['cap']
            if r['prod'] is not None:
                L['prod'] = r['prod']
        if any(r['prod'] is not None for r in rows):
            it['pu'] = unit or '时'
        caps_out[en] = {str(r['lv']): {k: r[k] for k in ('cap', 'prod') if r[k] is not None} for r in rows}
        print('  %-20s %2d 级  Lv1 %s  ->  Lv%d %s%s' % (
            en, len(rows), caps_out[en]['1'],
            rows[-1]['lv'], caps_out[en][str(rows[-1]['lv'])],
            (' / ' + it.get('pu', '')) if it.get('pu') else ''))
    json.dump(data, open(P(data_file), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    return caps_out


if __name__ == '__main__':
    print('主世界:')
    home = apply('page_data.json', HOME_PAGES)
    print('夜世界:')
    bb = apply('bb_data.json', BB_PAGES)
    json.dump({'source': 'clashofclans.fandom.com 资源建筑页（2026-12-21 抓取）',
               'home': home, 'bb': bb}, open(P('res_caps.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, separators=(',', ':'))
    print('已写入 page_data.json / bb_data.json / res_caps.json')
