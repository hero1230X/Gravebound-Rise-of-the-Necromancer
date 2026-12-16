"""Apply the Pass29 pelvis-to-thigh continuity repair to an extracted Pass27 source tree."""
import json, sys
from pathlib import Path
root=Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).resolve().parents[1])
paths=[root/'Blockbench_Source/Dread_Lord_Legendary_Base.geo.json',root/'RP/models/entity/dread_executioner/dread_lord_legendary_base.geo.json']
def cube(origin,size,uv,rotation=None,pivot=None):
    faces={f:{'uv':list(uv),'uv_size':[32,32]} for f in ('north','south','east','west','up','down')}
    c={'origin':list(map(float,origin)),'size':list(map(float,size)),'uv':faces}
    if rotation is not None:
        c['rotation']=[0,0,float(rotation)]; c['pivot']=list(map(float,pivot))
    return c
for p in paths:
    d=json.loads(p.read_text()); g=d['minecraft:geometry'][0]
    waist=next(b for b in g['bones'] if b['name']=='dl_sovereign_waist')
    expected=[[-2.55,16.35,-2.15],[-3.48,16.55,-1.92],[1.53,16.55,-1.92]]
    if any(c.get('origin')==o for c in waist.get('cubes',[]) for o in expected):
        raise SystemExit('Pass29 repair already applied; refusing to duplicate cubes')
    additions=[
      cube((-2.55,16.35,-2.15),(5.10,3.75,3.75),(2,226)),
      cube((-3.48,16.55,-1.92),(1.95,2.95,3.55),(66,290),-7,[-2.505,18.025,-0.145]),
      cube((1.53,16.55,-1.92),(1.95,2.95,3.55),(66,290),7,[2.505,18.025,-0.145]),
    ]
    waist['cubes'].extend(additions)
    g['description']['identifier']='geometry.gravebound.dread_lord_legendary_base_pass29'
    p.write_text(json.dumps(d,indent=2)+'\n')
rp_entity=root/'RP/entity/dread_lord_legendary_preview.entity.json'
e=json.loads(rp_entity.read_text()); e['minecraft:client_entity']['description']['geometry']['default']='geometry.gravebound.dread_lord_legendary_base_pass29'; rp_entity.write_text(json.dumps(e,indent=2)+'\n')
rp_manifest=json.loads((root/'RP/manifest.json').read_text())
for pack in ('BP','RP'):
    p=root/pack/'manifest.json'; m=json.loads(p.read_text())
    m['header']['name']=m['header']['name'].replace('Pass 27','Pass 29')
    m['header']['description']='Dread Lord Legendary base-body surgical repair candidate Pass29. Only pelvis-to-thigh continuity corrected; no equipment.'
    m['header']['version']=[1,0,34]; m['modules'][0]['version']=[1,0,34]
    if pack=='BP':
        for dep in m.get('dependencies',[]):
            if dep.get('uuid')==rp_manifest['header']['uuid']: dep['version']=[1,0,34]
    p.write_text(json.dumps(m,indent=2)+'\n')
print('Pass29 repair applied to geometry, RP entity reference and synchronized BP/RP manifests.')
