import subprocess, json, os
from concurrent.futures import ThreadPoolExecutor
BASE='https://assets.clashk.ing/'
NULL=os.devnull
def head(url):
    r=subprocess.run(['curl','-sS','-m','10','-r','0-0','-o',NULL,'-w','%{http_code}',url],
                     capture_output=True,text=True)
    c=r.stdout.strip()
    return '200' if c in ('200','206') else c

def try_paths(paths):
    for p in paths:
        if head(BASE+p)=='200': return p
    return None

CAND = {
 # name: (kind, [slug variants])
 'Cannon':('b',['cannon']),
 'Archer Tower':('b',['archer_tower']),
 'Mortar':('b',['mortar']),
 'Air Defense':('b',['air_defense','air_defence']),
 'Wizard Tower':('b',['wizard_tower']),
 'Air Sweeper':('b',['air_sweeper']),
 'Hidden Tesla':('b',['hidden_tesla']),
 'Bomb Tower':('b',['bomb_tower']),
 'X-Bow':('b',['x_bow','xbow']),
 'Inferno Tower':('b',['inferno_tower']),
 'Eagle Artillery':('b',['eagle_artillery']),
 'Bomb':('t',['bomb']),
 'Spring Trap':('t',['spring_trap']),
 'Air Bomb':('t',['air_bomb']),
 'Giant Bomb':('t',['giant_bomb']),
 'Seeking Air Mine':('t',['seeking_air_mine']),
 'Skeleton Trap':('t',['skeleton_trap']),
 'Tornado Trap':('t',['tornado_trap']),
 'Gold Mine':('b',['gold_mine']),
 'Elixir Collector':('b',['elixir_collector']),
 'Gold Storage':('b',['gold_storage']),
 'Elixir Storage':('b',['elixir_storage']),
 'Dark Elixir Drill':('b',['dark_elixir_drill']),
 'Dark Elixir Storage':('b',['dark_elixir_storage']),
 'Barracks':('b',['army_barracks','barracks']),
 'Dark Barracks':('b',['dark_barracks']),
 'Army Camp':('b',['army_camp']),
 'Laboratory':('b',['laboratory']),
 'Spell Factory':('b',['spell_factory']),
 'Dark Spell Factory':('b',['dark_spell_factory']),
 'Clan Castle':('b',['clan_castle']),
 'Town Hall':('b',['town_hall']),
 'Wall':('b',['wall']),
 'Barbarian King':('h',['barbarian_king']),
 'Archer Queen':('h',['archer_queen']),
 'Grand Warden':('h',['grand_warden']),
 'Barbarian':('u',['barbarian']),
 'Archer':('u',['archer']),
 'Giant':('u',['giant']),
 'Goblin':('u',['goblin']),
 'Wall Breaker':('u',['wall_breaker']),
 'Balloon':('u',['balloon']),
 'Wizard':('u',['wizard']),
 'Healer':('u',['healer']),
 'Dragon':('u',['dragon']),
 'P.E.K.K.A':('u',['pekka','p_e_k_k_a']),
 'Baby Dragon':('u',['baby_dragon']),
 'Miner':('u',['miner']),
 'Electro Dragon':('u',['electro_dragon']),
 'Minion':('u',['minion']),
 'Hog Rider':('u',['hog_rider']),
 'Valkyrie':('u',['valkyrie']),
 'Golem':('u',['golem']),
 'Witch':('u',['witch']),
 'Lava Hound':('u',['lava_hound']),
 'Bowler':('u',['bowler']),
 'Ice Golem':('u',['ice_golem']),
 'Lightning Spell':('s',['lightning']),
 'Healing Spell':('s',['healing']),
 'Rage Spell':('s',['rage']),
 'Jump Spell':('s',['jump']),
 'Freeze Spell':('s',['freeze']),
 'Clone Spell':('s',['clone']),
 'Poison Spell':('s',['poison']),
 'Earthquake Spell':('s',['earthquake']),
 'Haste Spell':('s',['haste']),
 'Skeleton Spell':('s',['skeleton']),
 'Bat Spell':('s',['bat']),
}

LEVELS=[12,10,8,6,4,2,1]
def probe_item(item):
    name,(kind,slugs)=item
    got=None
    for s in slugs:
        if kind=='b':
            for l in LEVELS:
                p=f'buildings/home-village/{s}/level_{l}.webp'
                if head(BASE+p)=='200': got=p; break
        elif kind=='t':
            for l in [1,2,3,4,5,6]:
                p=f'traps/home-village/{s}/level_{l}.webp'
                if head(BASE+p)=='200': got=p; break
        elif kind=='u':
            p=f'troops/{s}/icon.webp'; got = p if head(BASE+p)=='200' else None
        elif kind=='h':
            p=f'heroes/{s}/icon.webp'; got = p if head(BASE+p)=='200' else None
        else:
            p=f'spells/{s}_spell/icon.webp'; got = p if head(BASE+p)=='200' else None
        if got: break
    return name, got

out={}
with ThreadPoolExecutor(max_workers=16) as ex:
    for name,got in ex.map(probe_item, list(CAND.items())):
        out[name]=got
        print(('OK  ' if got else 'MISS'), name, got or '', flush=True)

if False:
 for name,(kind,slugs) in CAND.items():
    got=None
    for s in slugs:
        if kind=='b':
            cands=[f'buildings/home-village/{s}/level_{l}.webp' for l in LEVELS]
            # probe 12,10,8 first for speed
            for l in LEVELS:
                if head(BASE+f'buildings/home-village/{s}/level_{l}.webp')=='200':
                    got=f'buildings/home-village/{s}/level_{l}.webp'; break
        elif kind=='t':
            for l in [1,2,3,4,5,6]:
                if head(BASE+f'traps/home-village/{s}/level_{l}.webp')=='200':
                    got=f'traps/home-village/{s}/level_{l}.webp'; break
        elif kind=='u':
            p=f'troops/{s}/icon.webp'
            if head(BASE+p)=='200': got=p
        elif kind=='h':
            p=f'heroes/{s}/icon.webp'
            if head(BASE+p)=='200': got=p
        else:
            p=f'spells/{s}_spell/icon.webp'
            if head(BASE+p)=='200': got=p
        if got: break
    out[name]=got
    print(('OK  ' if got else 'MISS'), name, got or '')

json.dump(out,open('assets.json','w'),ensure_ascii=False,indent=1)
print('total', sum(1 for v in out.values() if v), '/', len(out))
