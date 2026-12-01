import json, re

raw = json.load(open('raw_main.json'))

def clean(s):
    s = s.replace('<br/>',' ').replace('<br />',' ').replace('<br>',' ')
    s = re.sub(r'<ref[^>]*>.*?</ref>','',s,flags=re.S)
    s = re.sub(r'<ref[^>]*/>','',s)
    s = re.sub(r'\{\{[^{}]*\}\}','',s)
    s = re.sub(r'\[\[[^\]|]*\|([^\]]*)\]\]',r'\1',s)
    s = re.sub(r'\[\[([^\]]*)\]\]',r'\1',s)
    s = s.replace("'''",'').replace("''",'')
    s = re.sub(r'<[^>]+>','',s)
    return s.strip()

def split_tables(t):
    out=[]
    i=0
    while True:
        a=t.find('{|',i)
        if a<0: break
        b=t.find('\n|}',a)
        if b<0: break
        out.append(t[a:b])
        i=b+3
    return out

def parse_table(tb):
    # returns (headers, rows) rows = list of list of cell strings
    lines = tb.split('\n')
    headers=[]; rows=[]; cur=None
    for line in lines[1:]:
        s=line.rstrip()
        if s.startswith('!') and cur is None:
            parts = re.split(r'!!', s[1:])
            for p in parts:
                headers.append(clean(p.split('|')[-1] if '|' in p else p))
            continue
        if s.startswith('|-'):
            if cur is not None: rows.append(cur)
            cur=[]
            continue
        if s.startswith('|'):
            if cur is None: cur=[]
            for p in re.split(r'\|\|', s[1:]):
                val = p.split('|')[-1] if p.count('|')>0 else p
                cur.append(clean(val))
    if cur is not None: rows.append(cur)
    return headers, rows

def pick(headers, *keys):
    for i,h in enumerate(headers):
        for k in keys:
            if k.lower() in h.lower(): return i
    return None

def resource_of_headers(headers):
    joined=' '.join(headers)
    m=re.search(r'Resources#(\w+)',joined)
    return m.group(1) if m else ''

def get_table(page, costkey=('Cost',), timekey=('Time',)):
    t = raw.get(page)
    if not t: return None
    for tb in split_tables(t):
        h,rows = parse_table(tb)
        if not h: continue
        ci = pick(h,*costkey); ti = pick(h,*timekey)
        if ci is not None and ti is not None and pick(h,'Level') is not None:
            return h,rows
    return None

def dump(page, limit=6):
    r=get_table(page)
    if not r: return print(page,'NO TABLE')
    h,rows=r
    print('==',page)
    print('  H:',h)
    for row in rows[:limit]: print('  R:',row)

for p in ['Cannon/Home Village','Wall/Home Village','Barbarian King','Barbarian/Home Village','Bomb','Builder\'s Hut','Town Hall']:
    dump(p)
