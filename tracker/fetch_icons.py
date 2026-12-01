import json, os, subprocess, hashlib, base64, time

A=json.load(open('assets.json',encoding='utf-8'))
A['X-Bow']='buildings/home-village/x-bow/level_12.webp'
A['Baby Dragon']='troops/baby_dragon/icon.webp'
A['Bowler']='troops/bowler/icon.webp'

SPELL={'Lightning Spell':'Lightning_SpellC_info.png','Healing Spell':'Healing_SpellC_info.png',
'Rage Spell':'Rage_SpellC_info.png','Jump Spell':'Jump_SpellC_info.png','Freeze Spell':'Freeze_Spell_info.png',
'Clone Spell':'Clone_Spell_info.png','Poison Spell':'Poison_Spell_info.png','Earthquake Spell':'Earthquake_Spell_info.png',
'Haste Spell':'Haste_Spell_info.png','Skeleton Spell':'Skeleton_Spell_info.png','Bat Spell':'Bat_Spell_info.png'}

NULL=os.devnull
def get(url, tries=4):
    for i in range(tries):
        r=subprocess.run(['curl','-sS','-L','-m','25','-A','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36','-o','_tmp.bin','-w','%{http_code}',url],
                         capture_output=True,text=True)
        c=r.stdout.strip()
        if c=='200' and os.path.exists('_tmp.bin') and os.path.getsize('_tmp.bin')>200:
            return open('_tmp.bin','rb').read()
        time.sleep(0.4)
    return None

out=json.load(open('icons.json',encoding='utf-8')) if os.path.exists('icons.json') else {}
fails=[]
for name,path in []:  # skip, already done
    if not path: fails.append(name); continue
    data=get('https://assets.clashk.ing/'+path)
    if data: out[name]={'m':'image/webp','b':base64.b64encode(data).decode()}
    else: fails.append(name)

for name,fn in SPELL.items():
    if name in out: continue
    h=hashlib.md5(fn.encode()).hexdigest()
    url=f'https://static.wikia.nocookie.net/clashofclans/images/{h[0]}/{h[:2]}/{fn}'
    data=get(url)
    if data: out[name]={'m':'image/png','b':base64.b64encode(data).decode()}
    else: fails.append(name)

if os.path.exists('_tmp.bin'): os.remove('_tmp.bin')
json.dump(out,open('icons.json','w'),ensure_ascii=False,separators=(',',':'))
tot=sum(len(v['b']) for v in out.values())
print('icons',len(out),'fails',fails,'b64 bytes',tot)
