import json, os, subprocess, base64, time
from concurrent.futures import ThreadPoolExecutor

NULL=os.devnull
def code(url):
    for _ in range(3):
        r=subprocess.run(['curl','-sS','-m','12','-r','0-0','-o',NULL,'-w','%{http_code}',url],capture_output=True,text=True)
        c=r.stdout.strip()
        if c in ('200','206'): return True
        if c!='000': return False
        time.sleep(0.3)
    return False

def get(url):
    for _ in range(4):
        r=subprocess.run(['curl','-sS','-L','-m','25','-o','_tmp.bin','-w','%{http_code}',url],capture_output=True,text=True)
        if r.stdout.strip()=='200' and os.path.exists('_tmp.bin') and os.path.getsize('_tmp.bin')>200:
            return open('_tmp.bin','rb').read()
        time.sleep(0.3)
    return None

def sniff(b):
    if b[:4]==b'RIFF': return 'image/webp'
    if b[:8]==b'\x89PNG\r\n\x1a\n': return 'image/png'
    return 'image/png'

# 只处理建筑类（traps 已用低等级，保持）
BLD={
 'Cannon':'cannon','Archer Tower':'archer_tower','Mortar':'mortar','Air Defense':'air_defense',
 'Wizard Tower':'wizard_tower','Air Sweeper':'air_sweeper','Hidden Tesla':'hidden_tesla',
 'Bomb Tower':'bomb_tower','X-Bow':'x-bow','Inferno Tower':'inferno_tower','Eagle Artillery':'eagle_artillery',
 'Gold Mine':'gold_mine','Elixir Collector':'elixir_collector','Gold Storage':'gold_storage',
 'Elixir Storage':'elixir_storage','Dark Elixir Drill':'dark_elixir_drill','Dark Elixir Storage':'dark_elixir_storage',
 'Barracks':'barracks','Dark Barracks':'dark_barracks','Army Camp':'army_camp','Laboratory':'laboratory',
 'Spell Factory':'spell_factory','Dark Spell Factory':'dark_spell_factory','Clan Castle':'clan_castle',
 'Town Hall':'town_hall','Wall':'wall',
}
PREF=[8,7,9,6,10,5,4,3,2,1]

def work(item):
    name,slug=item
    for l in PREF:
        p=f'buildings/home-village/{slug}/level_{l}.webp'
        if code('https://assets.clashk.ing/'+p):
            return name,p
    return name,None

res={}
with ThreadPoolExecutor(max_workers=10) as ex:
    for name,p in ex.map(work, list(BLD.items())):
        res[name]=p
        print(('OK  ' if p else 'MISS'), name, p or '', flush=True)

icons=json.load(open('icons.json',encoding='utf-8'))
for name,p in res.items():
    if not p: continue
    d=get('https://assets.clashk.ing/'+p)
    if d: icons[name]={'m':sniff(d),'b':base64.b64encode(d).decode()}
    else: print(' DLFAIL',name)
if os.path.exists('_tmp.bin'): os.remove('_tmp.bin')
json.dump(icons,open('icons.json','w'),ensure_ascii=False,separators=(',',':'))
print('total icons',len(icons),'b64',sum(len(v['b']) for v in icons.values()))
