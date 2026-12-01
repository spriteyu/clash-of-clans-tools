import json, re
from collections import Counter
raw = json.load(open('raw_main.json'))

def clean(s):
    s = s.replace('<br/>',' ').replace('<br />',' ').replace('<br>',' ')
    s = re.sub(r'<!--.*?-->','',s,flags=re.S)
    s = re.sub(r'<ref[^>]*>.*?</ref>','',s,flags=re.S)
    s = re.sub(r'<ref[^>]*/>','',s)
    s = re.sub(r'\{\{[^{}]*\}\}','',s)
    s = re.sub(r'\[\[[^\]|]*\|([^\]]*)\]\]',r'\1',s)
    s = re.sub(r'\[\[([^\]]*)\]\]',r'\1',s)
    s = s.replace("'''",'').replace("''",'')
    s = re.sub(r'<[^>]+>','',s)
    s = s.replace('&nbsp;',' ').replace('&#8224;','').replace('&amp;','&')
    return s.strip()

def tables(t):
    out=[];i=0
    while True:
        a=t.find('{|',i)
        if a<0: break
        b=t.find('\n|}',a)
        if b<0: break
        out.append(t[a:b]); i=b+3
    return out

def split_cell(p):
    p=p.strip(); attrs={}
    while True:
        m=re.match(r'^([A-Za-z0-9_\-]+)\s*=\s*"([^"]*)"\s*',p)
        if m: attrs[m.group(1).lower()]=m.group(2); p=p[m.end():]; continue
        m=re.match(r'^([A-Za-z0-9_\-]+)\s*=\s*([^\s|"]+)\s*',p)
        if m: attrs[m.group(1).lower()]=m.group(2); p=p[m.end():]; continue
        break
    if p.startswith('|'): p=p[1:]
    return attrs, p

def parse_table(tb):
    lines=tb.split('\n')
    hdr=[]; hdr_raw=[]; rows=[]; cur=None; in_header=True
    for line in lines[1:]:
        s=line.rstrip()
        if s.startswith('!') and in_header:
            for p in re.split(r'!!', s[1:]):
                a,val=split_cell(p)
                hdr_raw.append(val); hdr.append(clean(val))
            continue
        if s.startswith('|-'):
            if cur is not None: rows.append(cur)
            cur=[]; continue
        if s.startswith('|'):
            in_header=False
            if cur is None: cur=[]
            for p in re.split(r'\|\|', s[1:]):
                cur.append(split_cell(p))
    if cur: rows.append(cur)
    rows=[r for r in rows if any(c[1].strip() for c in r)]
    return hdr, hdr_raw, rows

def expand(rows):
    grid=[]; pending={}
    for cells in rows:
        out=[]; ci=0; idx=0
        while True:
            if ci in pending and pending[ci][0]>0:
                out.append(pending[ci][1]); pending[ci][0]-=1; ci+=1; continue
            if idx>=len(cells): break
            attrs,val=cells[idx]; idx+=1
            try: rs=int(attrs.get('rowspan',1))
            except: rs=1
            out.append(val)
            if rs>1: pending[ci]=[rs-1,val]
            ci+=1
        while ci in pending and pending[ci][0]>0:
            out.append(pending[ci][1]); pending[ci][0]-=1; ci+=1
        grid.append(out)
    return grid

def num(s):
    if s is None: return None
    s=str(s).replace(',','').replace(' ','')
    m=re.search(r'\d+', s)
    return int(m.group(0)) if m else None

def mins(s):
    s=(s or '').strip().lower()
    if not s or 'n/a' in s or s=='none' or 'varies' in s: return None
    tot=0; found=False
    for v,u in re.findall(r'(\d+(?:\.\d+)?)\s*(d|h|m|s)\b', s):
        found=True; v=float(v)
        tot += v*{'d':1440,'h':60,'m':1,'s':1/60}[u]
    if not found: return None
    return round(tot,1)

RESMAP={'Dark Elixir':'暗重油','Elixir':'圣水','Gold':'金币','Gems':'宝石','DarkElixir':'暗重油'}
def res_of(hdr_raw,i,default):
    txt=hdr_raw[i] if i<len(hdr_raw) else ''
    m=re.search(r'Resources#([A-Za-z ]+?)\|', txt+'|')
    if m: return RESMAP.get(m.group(1).strip(), m.group(1).strip())
    m=re.search(r'RES=([A-Za-z ]+?)\}\}', txt+'|')
    if m: return RESMAP.get(m.group(1).strip(), m.group(1).strip())
    if 'Dark Elixir' in txt: return '暗重油'
    if 'Elixir' in txt: return '圣水'
    if 'Gold' in txt: return '金币'
    if 'Gems' in txt: return '宝石'
    return default

def pick_col(h, prefs, exclude=()):
    for p in prefs:
        for i,x in enumerate(h):
            xl=x.lower()
            if xl==p.lower() and not any(e in xl for e in exclude): return i
    for p in prefs:
        for i,x in enumerate(h):
            xl=x.lower()
            if p.lower() in xl and not any(e in xl for e in exclude): return i
    return None

def cand_tables(page):
    t=raw.get(page)
    if not t: return []
    out=[]
    for tb in tables(t):
        h,hr,rows=parse_table(tb)
        if not h or not rows: continue
        g=expand(rows)
        ml=Counter(len(r) for r in g).most_common(1)[0][0]
        g=[r for r in g if len(r)==ml]
        if not g: continue
        if len(h)>ml: h=h[:ml]; hr=hr[:ml]
        if len(h)<ml: continue
        jl=' '.join(h).lower()
        if not('town hall' in jl or 'th level' in jl or 'laboratory' in jl or 'hero hall' in jl
               or 'pet house' in jl or 'workshop' in jl or 'blacksmith' in jl): continue
        if not all(re.match(r'^\d+$', r[0].strip() or 'x') for r in g): continue
        out.append((h,hr,g))
    return out

def table_for(page, exact_level=True):
    cands=cand_tables(page)
    if exact_level:
        c2=[c for c in cands if c[0][0].strip().lower() in ('level','th level')]
        if c2: cands=c2
    if not cands: return None
    cands.sort(key=lambda x:(len(x[0]), -len(x[2])))
    return cands[0]
