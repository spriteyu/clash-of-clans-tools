import json, re
raw = json.load(open('raw_main.json'))

ATTR = re.compile(r'^[A-Za-z0-9_\-]+\s*=\s*"[^"]*"\s*\|')

def strip_attr(p):
    return ATTR.sub('', p).strip()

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
    s = s.replace('&nbsp;',' ')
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

def parse_table(tb):
    lines = tb.split('\n')
    headers=[]; hdr_raw=[]; rows=[]; cur=None
    for line in lines[1:]:
        s=line.rstrip()
        if s.startswith('!') and cur is None and not rows:
            for p in re.split(r'!!', s[1:]):
                p=strip_attr(p)
                hdr_raw.append(p)
                headers.append(clean(p))
            continue
        if s.startswith('|-'):
            if cur is not None: rows.append(cur)
            cur=[]; continue
        if s.startswith('|'):
            if cur is None: cur=[]
            for p in re.split(r'\|\|', s[1:]):
                cur.append(clean(strip_attr(p)))
    if cur: rows.append(cur)
    return headers, hdr_raw, rows

def find_table(page, need=('cost','time')):
    t=raw.get(page)
    if not t: return None
    for tb in tables(t):
        h,hr,rows=parse_table(tb)
        if not h or not rows: continue
        jl=' '.join(h).lower()
        if all(k in jl for k in need) and 'level' in jl:
            return h,hr,rows
    return None

def num(s):
    s=s.replace(',','').replace(' ','')
    s=re.sub(r'[^\d]','',s)
    return int(s) if s else None

def mins(s):
    s=s.strip().lower()
    if not s or 'n/a' in s or s=='none': return None
    tot=0; found=False
    for v,u in re.findall(r'(\d+(?:\.\d+)?)\s*(d|h|m|s)', s):
        found=True; v=float(v)
        tot += v*{'d':1440,'h':60,'m':1,'s':1/60}[u]
    if not found: return None
    return round(tot,2)

def res_from_header(hr, idx, default='Gold'):
    txt = hr[idx] if idx < len(hr) else ''
    m=re.search(r'Resources#([A-Za-z ]+?)\|', txt)
    if m: return m.group(1).strip()
    if 'Dark Elixir' in txt: return 'Dark Elixir'
    if 'Elixir' in txt: return 'Elixir'
    if 'Gold' in txt: return 'Gold'
    if 'Gems' in txt: return 'Gems'
    return default
