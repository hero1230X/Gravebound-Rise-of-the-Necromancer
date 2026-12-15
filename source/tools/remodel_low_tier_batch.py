from pathlib import Path
import json, random
from PIL import Image, ImageDraw
ROOT=Path(__file__).resolve().parents[1]
RP=ROOT/'src/RP'; MODELS=RP/'models/entity'; TEX=RP/'textures/entity'
STYLES={
 'standard': {'bone':(191,187,168),'bone2':(226,219,196),'iron':(65,72,82),'black':(24,27,35),'cloth':(53,34,45),'leather':(93,62,43),'gold':(132,95,48),'glow':(70,190,166),'shadow':(13,17,24),'red':(119,47,51),'stone':(75,77,77),'silver':(148,151,147),'wood':(83,56,38),'purple':(85,55,111),'teal':(37,96,93)},
 'spectral': {'bone':(150,210,216),'bone2':(222,247,244),'iron':(39,103,124),'black':(10,29,39),'cloth':(22,62,78),'leather':(35,79,92),'gold':(45,124,140),'glow':(70,230,240),'shadow':(7,19,29),'red':(48,104,119),'stone':(42,91,104),'silver':(142,212,218),'wood':(29,75,91),'purple':(43,109,140),'teal':(25,147,153)},
 'royal': {'bone':(207,195,160),'bone2':(242,224,179),'iron':(57,50,55),'black':(25,20,30),'cloth':(49,24,54),'leather':(89,49,37),'gold':(174,123,43),'glow':(170,91,194),'shadow':(17,13,22),'red':(133,45,62),'stone':(71,58,66),'silver':(181,159,125),'wood':(81,43,34),'purple':(113,58,151),'teal':(92,46,123)},
 'corrupted': {'bone':(122,111,109),'bone2':(177,148,144),'iron':(49,39,49),'black':(17,12,21),'cloth':(39,18,31),'leather':(71,37,40),'gold':(104,49,54),'glow':(211,47,71),'shadow':(10,7,14),'red':(211,40,57),'stone':(59,42,49),'silver':(107,88,96),'wood':(57,30,34),'purple':(91,29,63),'teal':(117,24,48)}
}
MATS=list(next(iter(STYLES.values())).keys()); MID={m:i for i,m in enumerate(MATS)}
def make_atlas(entity,style):
    colors=STYLES[style]; im=Image.new('RGBA',(256,256),(0,0,0,0)); d=ImageDraw.Draw(im); rng=random.Random(sum(map(ord,entity+style)))
    for m,i in MID.items():
        x=(i%4)*64; y=(i//4)*64; c=colors[m]
        for yy in range(64):
            for xx in range(64):
                edge=min(xx,yy,63-xx,63-yy); v=rng.randint(-13,13); shade=.72 if edge<2 else (.88 if edge<5 else 1)
                if (xx//4+yy//4)%8==0:v-=8
                if yy%13==0 and 4<xx<60:v+=6
                im.putpixel((x+xx,y+yy),tuple(max(0,min(255,int((z+v)*shade))) for z in c)+(255,))
        if m in ('glow','gold','purple','teal','red'):
            d.line((x+5,y+8,x+58,y+8),fill=(*c,255),width=2); d.line((x+6,y+55,x+57,y+55),fill=(*[int(z*.55) for z in c],255),width=2)
        else:
            for k in range(5): d.line((x+7+k*11,y+14,x+11+k*9,y+43),fill=(*[min(255,int(z*1.12)) for z in c],255),width=1)
    folder=TEX/'remodel_low_tier'; folder.mkdir(parents=True,exist_ok=True); im.save(folder/f'{entity}_{style}.png')

def cube(origin,size,mat,rotation=None):
    c={'origin':list(origin),'size':list(size),'uv':[(MID[mat]%4)*64+2,(MID[mat]//4)*64+2]}
    if rotation: c['rotation']=list(rotation); c['pivot']=[origin[0]+size[0]/2,origin[1]+size[1]/2,origin[2]+size[2]/2]
    return c

def doc(identifier,bones,bounds=(4.2,4.8,0.9)):
    return {'format_version':'1.12.0','minecraft:geometry':[{'description':{'identifier':identifier,'texture_width':256,'texture_height':256,'visible_bounds_width':bounds[0],'visible_bounds_height':bounds[1],'visible_bounds_offset':[0,bounds[2],0]},'bones':bones}]}

def b(name,pivot,parent=None,cubes=None):
    x={'name':name,'pivot':list(pivot),'cubes':cubes or []}
    if parent:x['parent']=parent
    return x

def humanoid(entity,style,rank=0,evo=None):
    C=lambda o,s,m,r=None:cube(o,s,m,r)
    bones=[b('root',(0,0,0)),b('vertebral_sled',(0,18,0),'root'),b('skull_maw',(0,30,-1),'vertebral_sled'),b('forelimb_left',(6,23,0),'vertebral_sled'),b('forelimb_right',(-6,23,0),'vertebral_sled'),b('hindlimb_left',(3,10,0),'root'),b('hindlimb_right',(-3,10,0),'root'),b('spine_hooks',(0,22,3),'vertebral_sled'),b('tail_spine',(0,7,2),'root')]
    torso=bones[1]['cubes']; head=bones[2]['cubes']; la=bones[3]['cubes']; ra=bones[4]['cubes']; ll=bones[5]['cubes']; rl=bones[6]['cubes']; back=bones[7]['cubes']; belt=bones[8]['cubes']
    # The thrall is a compact humanoid foot soldier: iron cuirass, cloth split-tabard and a visible skull, not a skeleton pile.
    torso += [C((-5,12,-3),(10,13,6),'black'),C((-4,15,-4),(8,8,2),'bone'),C((-5,23,-3),(10,3,6),'iron'),C((-6,22,-4),(5,5,6),'iron',(-8,0,-12)),C((1,22,-4),(5,4,6),'leather',(0,0,8)),C((-4,11,-4),(8,3,8),'leather'),C((-2,15,-6),(4,5,2),'glow'),C((-1,16,-7),(2,2,1),'bone2'),C((-5,8,3),(10,10,2),'cloth'),C((-5,4,4),(4,7,2),'cloth',(0,0,4)),C((1,4,4),(4,7,2),'cloth',(0,0,-4))]
    head += [C((-3,31,-3),(6,5,5),'bone'),C((-2,28,-4),(4,3,5),'bone'),C((-4,34,-3),(8,2,6),'iron'),C((-4,31,-6),(2,3,2),'shadow'),C((2,31,-6),(2,3,2),'shadow'),C((-3,32,-7),(1,1,1),'glow'),C((2,32,-7),(1,1,1),'glow'),C((-1,30,-7),(2,2,1),'black'),C((-3,28,-6),(6,2,3),'bone2'),C((-5,30,-2),(2,4,4),'bone'),C((3,30,-2),(2,4,4),'bone')]
    la += [C((3,17,-3),(4,9,5),'iron'),C((4,14,-3),(3,5,5),'bone'),C((4,10,-3),(3,5,4),'bone')]
    ra += [C((-7,17,-3),(4,9,5),'leather'),C((-7,14,-3),(3,5,5),'bone'),C((-7,10,-3),(3,5,4),'bone')]
    ll += [C((1,5,-2),(4,8,5),'black'),C((0,1,-3),(5,4,7),'iron'),C((1,9,-3),(4,4,6),'leather')]
    rl += [C((-5,5,-2),(4,8,5),'black'),C((-5,1,-3),(5,4,7),'iron'),C((-5,9,-3),(4,4,6),'leather')]
    back += [C((-5,19,3),(10,7,2),'cloth'),C((-6,22,4),(3,5,2),'bone'),C((3,22,4),(3,5,2),'bone')]
    belt += [C((-2,5,1),(4,3,4),'iron'),C((-1,6,-2),(2,2,1),'glow')]
    if rank>=1:
        torso += [C((-7,23,-2),(5,6,6),'silver'),C((2,23,-2),(5,6,6),'silver'),C((-6,10,0),(12,3,5),'iron')]
        head += [C((-5,35,-2),(10,2,5),'gold')]
    if rank>=2:
        torso += [C((-7,14,-6),(14,5,2),'iron'),C((-8,21,-3),(4,7,7),'bone'),C((4,21,-3),(4,7,7),'bone')]
        back += [C((-7,15,4),(14,13,2),'cloth')]
    if rank>=3:
        head += [C((-6,35,-2),(12,3,6),'gold'),C((-8,33,-1),(2,7,3),'bone2'),C((6,33,-1),(2,7,3),'bone2')]
        torso += [C((-2,15,-8),(4,6,2),'glow'),C((-7,24,-4),(14,2,8),'gold')]
    if evo:
        # Evolved branches retain the humanoid identity but gain unique material and silhouette elements.
        if evo=='spectral':
            back += [C((-7,12,5),(14,18,2),'glow'),C((-9,14,5),(3,12,2),'bone2'),C((6,14,5),(3,12,2),'bone2')]
            head += [C((-4,36,-1),(8,4,4),'glow')]
        elif evo=='royal':
            torso += [C((-7,12,-5),(14,14,2),'gold'),C((-8,24,-3),(16,3,7),'gold')]
            head += [C((-6,36,-2),(12,4,5),'gold'),C((-1,38,-2),(2,5,3),'glow')]
        elif evo=='corrupted':
            back += [C((-8,18,3),(4,15,4),'red',(-12,0,-16)),C((4,16,3),(5,17,4),'red',(12,0,18))]
            torso += [C((-2,14,-8),(4,8,2),'red')]
        if rank>=2: torso += [C((-8,13,-6),(3,9,3),'glow' if evo=='spectral' else ('gold' if evo=='royal' else 'red'))]
    return doc('geometry.gravebound.'+entity,bones)

def beast(entity,style,rank=0,evo=None):
    C=lambda o,s,m,r=None:cube(o,s,m,r)
    # Stalker = low, elongated six-limbed hunter; Guardian = broad plated quadruped with a shield-like shell.
    if entity=='crypt_stalker':
        bones=[b('root',(0,0,0)),b('carapace',(0,13,0),'root'),b('split_mandible',(0,15,-9),'carapace'),b('stalker_eye_l',(5,16,-6),'carapace'),b('stalker_eye_r',(-5,16,-6),'carapace')]
        for n,p in [('leg_front_l',(6,12,-6)),('leg_front_r',(-6,12,-6)),('leg_midfront_l',(6,12,-2)),('leg_midfront_r',(-6,12,-2)),('leg_midrear_l',(6,12,3)),('leg_midrear_r',(-6,12,3)),('leg_rear_l',(5,12,7)),('leg_rear_r',(-5,12,7))]:bones.append(b(n,p,'root'))
        bones += [b('dorsal_spikes',(0,18,3),'carapace')]
        bones[1]['cubes'] += [C((-6,10,-9),(12,8,19),'black'),C((-5,12,-10),(10,5,18),'leather'),C((-4,13,-11),(8,3,15),'bone'),C((-7,15,-5),(14,5,11),'iron'),C((-4,16,-7),(8,3,13),'glow'),C((-3,11,8),(6,5,8),'iron')]
        bones[2]['cubes'] += [C((-4,12,-14),(8,5,8),'bone'),C((-3,14,-16),(6,2,4),'iron'),C((-5,12,-15),(2,2,2),'glow'),C((3,12,-15),(2,2,2),'glow'),C((-2,10,-18),(4,3,4),'black')]
        bones[3]['cubes'] += [C((3,15,-7),(3,2,2),'glow')];bones[4]['cubes'] += [C((-6,15,-7),(3,2,2),'glow')]
        for i,bn in enumerate(bones[5:13]):
            side=1 if i%2==0 else -1; front=i<4; z=(-7 if front else (0 if i<6 else 7)); bn['cubes'] += [C((3 if side>0 else -6,5,z),(3,8,3),'black',(0,0,side*18)),C((3 if side>0 else -6,2,z-1),(3,3,5),'bone'),C((4 if side>0 else -7,1,z-3),(2,3,3),'iron')]
        bones[13]['cubes'] += [C((-2,17,1),(4,5,10),'bone'),C((-5,19,4),(3,4,7),'iron',(-15,0,-12)),C((2,19,4),(3,4,7),'iron',(-15,0,12))]
        if rank>=1: bones[1]['cubes'] += [C((-7,16,-3),(14,4,9),'silver')]
        if rank>=2: bones[13]['cubes'] += [C((-7,18,1),(14,4,12),'gold')]
        if rank>=3: bones[1]['cubes'] += [C((-8,12,-5),(16,3,14),'gold')]
    else:
        bones=[b('root',(0,0,0)),b('shell_keel',(0,11,0),'root'),b('ram_skull',(0,14,-10),'shell_keel')]
        for n,p in [('leg_front_l',(8,9,-6)),('leg_front_r',(-8,9,-6)),('leg_mid_l',(8,9,0)),('leg_mid_r',(-8,9,0)),('leg_rear_l',(7,9,7)),('leg_rear_r',(-7,9,7))]:bones.append(b(n,p,'root'))
        bones += [b('tail_mace',(0,12,10),'root')]
        bones[1]['cubes'] += [C((-9,8,-8),(18,9,19),'black'),C((-10,13,-6),(20,5,15),'iron'),C((-8,16,-4),(16,4,13),'stone'),C((-6,18,-2),(12,3,10),'bone'),C((-3,18,-8),(6,4,3),'glow'),C((-11,10,3),(22,5,10),'leather')]
        bones[2]['cubes'] += [C((-5,13,-15),(10,5,8),'bone'),C((-4,17,-13),(8,2,6),'bone2'),C((-7,14,-17),(3,3,3),'shadow'),C((4,14,-17),(3,3,3),'shadow'),C((-6,15,-18),(2,2,1),'glow'),C((4,15,-18),(2,2,1),'glow'),C((-2,11,-18),(4,3,3),'black'),C((-9,15,-10),(3,5,5),'bone2'),C((6,15,-10),(3,5,5),'bone2'),C((-2,10,-14),(4,2,5),'bone')]
        for i,bn in enumerate(bones[3:9]):
            side=1 if i%2==0 else -1; z=(-6 if i<2 else (0 if i<4 else 7)); bn['cubes'] += [C((4 if side>0 else -8,4,z),(4,7,4),'black',(0,0,side*12)),C((4 if side>0 else -8,1,z-1),(4,3,6),'iron'),C((5 if side>0 else -9,0,z-3),(3,2,4),'bone')]
        bones[9]['cubes'] += [C((-3,10,8),(6,5,8),'iron'),C((-4,8,14),(8,5,6),'bone'),C((-5,7,18),(10,4,5),'silver')]
        if rank>=1: bones[1]['cubes'] += [C((-11,15,-5),(22,4,13),'silver')]
        if rank>=2: bones[1]['cubes'] += [C((-12,13,-4),(24,3,15),'gold')]
        if rank>=3: bones[2]['cubes'] += [C((-8,17,-11),(16,4,8),'gold')]
    if evo:
        accent={'spectral':'glow','royal':'gold','corrupted':'red'}[evo]
        if entity=='crypt_stalker': bones[13]['cubes'] += [C((-3,19,2),(6,7,12),accent),C((-6,18,8),(3,7,9),accent),C((3,18,8),(3,7,9),accent)]
        else: bones[1]['cubes'] += [C((-12,17,-3),(24,3,14),accent),C((-3,20,-7),(6,3,6),accent)]
    return doc('geometry.gravebound.'+entity,bones,(4.8,4.8,0.8))

ENTITIES=['skeletal_thrall','crypt_stalker','crypt_guardian']
for entity in ENTITIES:
    for style in STYLES: make_atlas(entity,style)
    base=humanoid(entity,'standard') if entity=='skeletal_thrall' else beast(entity,'standard')
    (MODELS/f'{entity}.geo.json').write_text(json.dumps(base,indent=2)+'\n')
    for key,rank in [('elite',1),('champion',2),('legendary',3)]:
        d=humanoid(entity,'standard',rank) if entity=='skeletal_thrall' else beast(entity,'standard',rank)
        # Distinct identifiers are mandatory for every geometry entry.
        d['minecraft:geometry'][0]['description']['identifier']=f'geometry.gravebound.{entity}_{key}'
        (MODELS/f'{entity}_{key}.geo.json').write_text(json.dumps(d,indent=2)+'\n')
    evo=[]
    forms=[('standard','standard',0),('spectral_ascendant','spectral',1),('royal_ascendant','royal',1),('corrupted_ascendant','corrupted',1),('spectral_exalted','spectral',3),('royal_exalted','royal',3),('corrupted_exalted','corrupted',3)]
    for form,style,rank in forms:
        d=humanoid(entity,style,rank,style if style!='standard' else None) if entity=='skeletal_thrall' else beast(entity,style,rank,style if style!='standard' else None)
        ident=f'geometry.gravebound.{entity}_evolution_{form}'
        d['minecraft:geometry'][0]['description']['identifier']=ident
        evo.append(d['minecraft:geometry'][0])
    (MODELS/f'{entity}_evolution.geo.json').write_text(json.dumps({'format_version':'1.12.0','minecraft:geometry':evo},indent=2)+'\n')
    cp=RP/'entity'/f'{entity}.entity.json'; client=json.loads(cp.read_text()); desc=client['minecraft:client_entity']['description']
    # Use the rebuilt species-specific atlas for every rank; evolution paths have their own atlases.
    desc['textures']['default']=f'textures/entity/remodel_low_tier/{entity}_standard'
    for k in ('elite','champion','legendary'): desc['textures'][k]=f'textures/entity/remodel_low_tier/{entity}_standard'
    for s in ('standard','spectral','royal','corrupted'): desc['textures']['evolution_'+s]=f'textures/entity/remodel_low_tier/{entity}_{s}'
    desc['geometry']['default']=f'geometry.gravebound.{entity}'
    for k in ('elite','champion','legendary'): desc['geometry'][k]=f'geometry.gravebound.{entity}_{k}'
    # All pre-existing doctrine aliases now resolve to the new model family rather than legacy silhouettes.
    for k in list(desc['geometry']):
        if k.startswith(('champion_','legendary_')): desc['geometry'][k]=f"geometry.gravebound.{entity}_"+('champion' if k.startswith('champion_') else 'legendary')
    desc['geometry']['evolution_standard']=f'geometry.gravebound.{entity}_evolution_standard'
    for form,style,rank in forms[1:]: desc['geometry']['evolution_'+form]=f'geometry.gravebound.{entity}_evolution_{form}'
    cp.write_text(json.dumps(client,indent=2)+'\n')
print('REMODELED',','.join(ENTITIES))
