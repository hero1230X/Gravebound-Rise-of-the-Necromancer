#!/usr/bin/env python3
"""Prepare v2.42.29: Wraith Soul Executioner model, materials, animations and ranged combat."""
from __future__ import annotations
import copy, json, math
from pathlib import Path
from PIL import Image, ImageDraw

VERSION=[2,42,29]
GEO_SPECS={
 "wraith_elite.geo.json":("geometry.gravebound.wraith_elite",1,"elite"),
 "wraith_champion.geo.json":("geometry.gravebound.wraith_champion",3,"champion"),
 "wraith_legendary.geo.json":("geometry.gravebound.wraith_legendary",5,"legendary"),
 "wraith_champion_soul_sniper.geo.json":("geometry.gravebound.wraith_champion_soul_sniper",2,"soul_sniper"),
 "wraith_legendary_soul_sniper.geo.json":("geometry.gravebound.wraith_legendary_soul_sniper",4,"soul_sniper_legendary"),
 "wraith_champion_bone_ballista.geo.json":("geometry.gravebound.wraith_champion_bone_ballista",3,"bone_ballista"),
 "wraith_legendary_bone_ballista.geo.json":("geometry.gravebound.wraith_legendary_bone_ballista",5,"bone_ballista_legendary")
}
EVOLUTIONS=[
 ("geometry.gravebound.wraith_evolution_standard",0,"standard"),
 ("geometry.gravebound.wraith_evolution_spectral_ascendant",2,"spectral"),
 ("geometry.gravebound.wraith_evolution_royal_ascendant",4,"royal"),
 ("geometry.gravebound.wraith_evolution_corrupted_ascendant",6,"corrupted"),
 ("geometry.gravebound.wraith_evolution_spectral_exalted",3,"spectral_exalted"),
 ("geometry.gravebound.wraith_evolution_royal_exalted",5,"royal_exalted"),
 ("geometry.gravebound.wraith_evolution_corrupted_exalted",7,"corrupted_exalted")
]
PALETTES=[
 [(19,24,34),(42,52,67),(24,36,46),(20,176,175),(130,103,69),(64,74,87),(78,238,222),(48,33,43)],
 [(29,35,48),(64,76,94),(32,48,61),(39,202,194),(166,137,91),(86,98,112),(109,255,239),(68,43,55)],
 [(14,32,48),(29,67,89),(16,48,65),(52,177,211),(99,155,179),(54,86,107),(99,239,255),(40,61,78)],
 [(26,45,61),(63,104,124),(38,76,92),(118,218,231),(168,205,211),(90,135,151),(195,255,252),(72,105,119)],
 [(35,23,53),(68,45,91),(43,32,66),(161,117,228),(193,155,99),(98,71,127),(214,164,255),(84,48,83)],
 [(51,36,70),(94,67,122),(62,43,85),(218,173,244),(234,203,140),(129,101,154),(242,219,255),(119,73,122)],
 [(35,17,30),(73,29,47),(47,21,39),(206,55,90),(142,73,62),(103,42,61),(255,85,126),(112,25,55)],
 [(54,22,43),(107,35,65),(75,25,53),(255,91,132),(193,112,95),(144,50,85),(255,147,173),(164,38,82)]
]
def read(path): return json.loads(path.read_text(encoding="utf-8"))
def write(path,data): path.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")

def paint_wraith_atlas(path:Path)->None:
    image=Image.new("RGBA",(128,128),(0,0,0,255));draw=ImageDraw.Draw(image)
    for row,palette in enumerate(PALETTES):
        for col,color in enumerate(palette):
            x,y=col*16,row*16
            shade=tuple(int(v*.58) for v in color)
            hi=tuple(min(255,int(v*1.22+15)) for v in color)
            draw.rectangle((x,y,x+15,y+15),fill=(*color,255))
            draw.rectangle((x,y,x+1,y+15),fill=(*shade,255))
            draw.rectangle((x+14,y,x+15,y+15),fill=(*shade,255))
            draw.line((x+2,y+2,x+13,y+2),fill=(*hi,255))
            draw.line((x+2,y+13,x+13,y+13),fill=(*shade,255))
            if col in (0,1,4,5,7):
                draw.line((x+4,y+5,x+11,y+5),fill=(*hi,255))
                draw.line((x+4,y+10,x+11,y+10),fill=(*shade,255))
            if col==3:
                draw.rectangle((x+4,y+4,x+11,y+11),fill=(*shade,255))
                draw.rectangle((x+6,y+6,x+9,y+9),fill=(*hi,255))
            if col==6:
                draw.rectangle((x+5,y+5,x+10,y+10),fill=(*hi,255))
                draw.point((x+7,y+7),fill=(255,255,255,255))
    path.parent.mkdir(parents=True,exist_ok=True)
    image.save(path,format="PNG",optimize=True)

def uv_faces(col:int,row:int)->dict:
    origin=[col*16,row*16]
    return {face:{"uv":origin[:],"uv_size":[16,16]} for face in ("north","south","east","west","up","down")}

def material_tile(bone:str,index:int)->int:
    if bone=="soul_lantern": return [0,1,5,3][index] if index<4 else 0
    if bone=="veil_mask": return 5 if index<2 else 6
    if bone in ("reaper_claw_l","reaper_claw_r"): return 1 if index==0 else 3
    if bone in ("veil_tail","veil_left","veil_right"): return 2
    if bone=="executioner_pauldron": return 0 if index==0 else 4
    if bone=="soul_core_cage": return 3 if index==0 else 6
    if bone=="caster_gauntlet": return (1,3,6)[min(index,2)]
    if bone=="mantle_spines": return 1 if index==0 else 4
    return 0

def add_cube(geometry:dict,bone_name:str,origin:list,size:list,col:int,row:int)->None:
    bone=next((b for b in geometry["bones"] if b["name"]==bone_name),None)
    if bone is not None:
        bone.setdefault("cubes",[]).append({"origin":origin,"size":size,"uv":uv_faces(col,row)})

def base_geometry(base:dict,row:int,identifier:str)->dict:
    geometry=copy.deepcopy(base)
    desc=geometry["description"]
    desc["identifier"]=identifier
    desc["texture_width"]=128
    desc["texture_height"]=128
    desc["visible_bounds_width"]=4.8
    desc["visible_bounds_height"]=5.2
    desc["visible_bounds_offset"]=[0,1.0,0]
    for bone in geometry["bones"]:
        for index,cube in enumerate(bone.get("cubes",[])):
            cube["uv"]=uv_faces(material_tile(bone["name"],index),row)
    return geometry

def decorate(geometry:dict,kind:str,row:int)->dict:
    if kind=="elite":
        add_cube(geometry,"executioner_pauldron",[-13,18,-2],[7,4,7],4,row)
        add_cube(geometry,"caster_gauntlet",[6,13,-5],[6,3,6],4,row)
    elif kind=="champion":
        add_cube(geometry,"veil_mask",[-1,33,-3],[2,5,2],4,row)
        add_cube(geometry,"mantle_spines",[-8,19,3],[3,11,2],1,row)
        add_cube(geometry,"mantle_spines",[5,19,3],[3,10,2],1,row)
    elif kind=="legendary":
        add_cube(geometry,"executioner_pauldron",[-14,19,-2],[9,6,8],4,row)
        add_cube(geometry,"mantle_spines",[-9,20,3],[3,14,2],1,row)
        add_cube(geometry,"mantle_spines",[6,21,3],[3,13,2],1,row)
        add_cube(geometry,"soul_core_cage",[-1,15,-8],[2,9,1],6,row)
    elif kind=="veil":
        add_cube(geometry,"veil_tail",[-7,-2,8],[3,12,3],2,row)
        add_cube(geometry,"veil_tail",[4,-5,10],[3,10,3],2,row)
    elif kind=="veil_legendary":
        add_cube(geometry,"veil_tail",[-8,-2,8],[3,15,3],2,row)
        add_cube(geometry,"veil_tail",[5,-7,11],[3,14,3],2,row)
        add_cube(geometry,"mantle_spines",[-8,20,3],[2,11,2],4,row)
    elif kind=="rift":
        add_cube(geometry,"caster_gauntlet",[8,11,-6],[2,8,2],3,row)
        add_cube(geometry,"caster_gauntlet",[6,17,-6],[6,2,2],6,row)
    elif kind=="rift_legendary":
        add_cube(geometry,"caster_gauntlet",[8,10,-6],[2,11,2],3,row)
        add_cube(geometry,"caster_gauntlet",[5,18,-6],[7,2,2],6,row)
        add_cube(geometry,"executioner_pauldron",[-13,17,-2],[7,5,7],4,row)
    elif kind=="soul_sniper":
        add_cube(geometry,"caster_gauntlet",[7,9,-8],[2,12,2],6,row)
        add_cube(geometry,"soul_core_cage",[-2,14,-9],[4,4,1],3,row)
        add_cube(geometry,"mantle_spines",[5,22,2],[2,7,2],6,row)
    elif kind=="soul_sniper_legendary":
        add_cube(geometry,"caster_gauntlet",[7,8,-10],[2,15,2],6,row)
        add_cube(geometry,"soul_core_cage",[-3,13,-10],[6,5,1],3,row)
        add_cube(geometry,"mantle_spines",[5,21,2],[2,9,2],6,row)
        add_cube(geometry,"executioner_pauldron",[-13,17,-2],[7,5,7],4,row)
    elif kind=="bone_ballista":
        add_cube(geometry,"caster_gauntlet",[-6,17,-7],[14,2,2],4,row)
        add_cube(geometry,"caster_gauntlet",[-6,12,-7],[2,7,2],1,row)
        add_cube(geometry,"caster_gauntlet",[6,12,-7],[2,7,2],1,row)
    elif kind=="bone_ballista_legendary":
        add_cube(geometry,"caster_gauntlet",[-8,18,-8],[18,2,2],4,row)
        add_cube(geometry,"caster_gauntlet",[-8,11,-8],[2,9,2],1,row)
        add_cube(geometry,"caster_gauntlet",[8,11,-8],[2,9,2],1,row)
        add_cube(geometry,"soul_core_cage",[-3,14,-10],[6,4,1],6,row)
    return geometry

def evolution_overlay(base:dict,row:int,identifier:str)->dict:
    """Build a render-only evolution layer: preserve the base rig, never redraw its body."""
    geometry=base_geometry(base,row,identifier)
    for bone in geometry["bones"]:
        bone["cubes"]=[]
    geometry["bones"].extend([
        {"name":"evolution_regalia","parent":"soul_lantern","pivot":[0,18,-7],"cubes":[]},
        {"name":"evolution_crest","parent":"veil_mask","pivot":[0,33,-4],"cubes":[]},
        {"name":"evolution_spines","parent":"soul_lantern","pivot":[0,20,3],"cubes":[]}
    ])
    return geometry

def prepare_geometries(rp:Path)->int:
    model_dir=rp/"models"/"entity"
    base_doc=read(model_dir/"wraith.geo.json")
    base=base_doc["minecraft:geometry"][0]
    base_doc["minecraft:geometry"]=[base_geometry(base,0,"geometry.gravebound.wraith")]
    write(model_dir/"wraith.geo.json",base_doc)
    for filename,(identifier,row,kind) in GEO_SPECS.items():
        doc={"format_version":"1.12.0","minecraft:geometry":[decorate(base_geometry(base,row,identifier),kind,row)]}
        write(model_dir/filename,doc)
    evolution=[]
    for identifier,row,kind in EVOLUTIONS:
        geometry=evolution_overlay(base,row,identifier)
        if kind=="standard":
            add_cube(geometry,"evolution_regalia",[-2,18,-8],[4,4,1],3,row)
            add_cube(geometry,"evolution_crest",[-1,34,-4],[2,3,2],6,row)
        elif kind=="spectral":
            add_cube(geometry,"evolution_regalia",[-5,18,-8],[2,7,1],3,row)
            add_cube(geometry,"evolution_regalia",[3,18,-8],[2,7,1],3,row)
            add_cube(geometry,"evolution_crest",[-1,34,-4],[2,6,2],6,row)
        elif kind=="royal":
            add_cube(geometry,"evolution_regalia",[-4,18,-8],[8,3,1],4,row)
            add_cube(geometry,"evolution_crest",[-5,34,-4],[3,4,2],4,row)
            add_cube(geometry,"evolution_crest",[2,34,-4],[3,4,2],4,row)
        elif kind=="corrupted":
            add_cube(geometry,"evolution_regalia",[-4,16,-8],[3,8,1],7,row)
            add_cube(geometry,"evolution_regalia",[2,19,-8],[3,5,1],7,row)
            add_cube(geometry,"evolution_spines",[-8,18,3],[3,9,2],7,row)
        elif kind=="spectral_exalted":
            add_cube(geometry,"evolution_regalia",[-5,17,-8],[10,2,1],6,row)
            add_cube(geometry,"evolution_regalia",[-1,14,-8],[2,8,1],3,row)
            add_cube(geometry,"evolution_spines",[-9,19,3],[3,13,2],3,row)
            add_cube(geometry,"evolution_spines",[6,20,3],[3,12,2],3,row)
        elif kind=="royal_exalted":
            add_cube(geometry,"evolution_regalia",[-5,17,-8],[10,5,1],4,row)
            add_cube(geometry,"evolution_crest",[-7,32,-4],[3,8,2],6,row)
            add_cube(geometry,"evolution_crest",[4,32,-4],[3,8,2],6,row)
            add_cube(geometry,"evolution_spines",[-8,20,3],[3,14,2],4,row)
        elif kind=="corrupted_exalted":
            add_cube(geometry,"evolution_regalia",[-4,17,-8],[3,7,1],7,row)
            add_cube(geometry,"evolution_regalia",[1,15,-8],[4,9,1],7,row)
            add_cube(geometry,"evolution_crest",[-5,31,-4],[3,9,2],7,row)
            add_cube(geometry,"evolution_crest",[3,34,-4],[4,6,2],7,row)
            add_cube(geometry,"evolution_spines",[-9,18,3],[4,15,2],7,row)
        evolution.append(geometry)
    write(model_dir/"wraith_evolution.geo.json",{"format_version":"1.12.0","minecraft:geometry":evolution})
    return 1+len(GEO_SPECS)+len(EVOLUTIONS)

def prepare_entity(bp:Path,rp:Path)->None:
    path=bp/"entities"/"wraith.json";doc=read(path);entity=doc["minecraft:entity"]
    props=entity["description"].setdefault("properties",{})
    props.update({
      "gravebound:aiming":{"type":"bool","default":False,"client_sync":True},
      "gravebound:charging":{"type":"bool","default":False,"client_sync":True},
      "gravebound:firing":{"type":"bool","default":False,"client_sync":True}
    })
    entity.setdefault("components",{}).pop("minecraft:behavior.melee_attack",None)
    for group in entity.get("component_groups",{}).values():
        group.pop("minecraft:behavior.melee_attack",None)
    # Migrate the former skirmisher forms to the ranged Soul Executioner
    # Artillery doctrines. This transform is idempotent for prepared trees.
    doctrine_map={
      "gravebound:champion_veil_stalker":("gravebound:champion_soul_sniper",16),
      "gravebound:legendary_veil_stalker":("gravebound:legendary_soul_sniper",36),
      "gravebound:champion_riftblade":("gravebound:champion_bone_ballista",17),
      "gravebound:legendary_riftblade":("gravebound:legendary_bone_ballista",37)
    }
    groups=entity.setdefault("component_groups",{});events=entity.setdefault("events",{})
    for old_id,(new_id,variant) in doctrine_map.items():
        group=groups.pop(old_id,None) or groups.get(new_id)
        if group is None:raise ValueError(f"Missing Wraith doctrine group {old_id}")
        group.setdefault("minecraft:variant",{})["value"]=variant
        groups[new_id]=group
        old_event=old_id.replace("gravebound:","gravebound:appearance_")
        new_event=new_id.replace("gravebound:","gravebound:appearance_")
        event=events.pop(old_event,None) or events.get(new_event)
        if event is None:raise ValueError(f"Missing Wraith doctrine event {old_event}")
        events[new_event]=event
    for event in events.values():
        for side in ("add","remove"):
            component_groups=event.get(side,{}).get("component_groups",[])
            if component_groups:
                event[side]["component_groups"]=[
                  doctrine_map.get(item,(item,None))[0] for item in component_groups
                ]
    write(path,doc)
    client_path=rp/"entity"/"wraith.entity.json";client=read(client_path)
    desc=client["minecraft:client_entity"]["description"]
    for key in list(desc.get("textures",{})):
        desc["textures"][key]="textures/entity/wraith"
    geometry=desc.setdefault("geometry",{})
    geometry.update({
      "champion_soul_sniper":"geometry.gravebound.wraith_champion_soul_sniper",
      "legendary_soul_sniper":"geometry.gravebound.wraith_legendary_soul_sniper",
      "champion_bone_ballista":"geometry.gravebound.wraith_champion_bone_ballista",
      "legendary_bone_ballista":"geometry.gravebound.wraith_legendary_bone_ballista",
      # Safe aliases for saved entities that still carry former variant IDs.
      "champion_veil_stalker":geometry.get("champion","geometry.gravebound.wraith_champion"),
      "legendary_veil_stalker":geometry.get("legendary","geometry.gravebound.wraith_legendary"),
      "champion_riftblade":geometry.get("champion","geometry.gravebound.wraith_champion"),
      "legendary_riftblade":geometry.get("legendary","geometry.gravebound.wraith_legendary")
    })
    desc.setdefault("animations",{}).update({
      "aim":"animation.gravebound.wraith.aim",
      "charge":"animation.gravebound.wraith.charge",
      "fire":"animation.gravebound.wraith.fire"
    })
    desc["scripts"]["animate"]=[
      {"idle":"query.modified_move_speed <= 0.02 && variable.attack_time <= 0.0 && !query.property('gravebound:aiming') && !query.property('gravebound:charging') && !query.property('gravebound:firing')"},
      {"move":"query.modified_move_speed > 0.02 && variable.attack_time <= 0.0 && !query.property('gravebound:aiming') && !query.property('gravebound:charging') && !query.property('gravebound:firing')"},
      {"aim":"query.property('gravebound:aiming')"},
      {"charge":"query.property('gravebound:charging')"},
      {"fire":"query.property('gravebound:firing')"},
      {"attack":"variable.attack_time > 0.0"},
      {"hurt":"query.hurt_time > 0.0"}
    ]
    write(client_path,client)

def prepare_animations(rp:Path)->None:
    path=rp/"animations"/"gravebound.animation.json";doc=read(path);animations=doc["animations"]
    animations["animation.gravebound.wraith.idle"]={
      "loop":True,"animation_length":2.8,"bones":{
       "soul_lantern":{"position":{"0":[0,0,0],"0.7":[0,0.35,0],"1.4":[0,0,0],"2.1":[0,-0.18,0],"2.8":[0,0,0]},"rotation":{"0":[0,0,0],"1.4":[0,1.2,0],"2.8":[0,0,0]}},
       "soul_core_cage":{"rotation":{"0":[0,0,0],"1.4":[0,0,4],"2.8":[0,0,0]}},
       "veil_tail":{"rotation":{"0":[0,0,0],"0.7":[0,0,7],"1.4":[0,0,0],"2.1":[0,0,-7],"2.8":[0,0,0]}},
       "veil_left":{"rotation":{"0":[0,0,0],"0.7":[0,0,-8],"1.4":[0,0,2],"2.1":[0,0,8],"2.8":[0,0,0]}},
       "veil_right":{"rotation":{"0":[0,0,0],"0.7":[0,0,8],"1.4":[0,0,-2],"2.1":[0,0,-8],"2.8":[0,0,0]}},
       "mantle_spines":{"rotation":{"0":[0,0,0],"1.4":[0,2,0],"2.8":[0,0,0]}}
      }
    }
    animations["animation.gravebound.wraith.move"]={
      "loop":True,"animation_length":1.2,"bones":{
       "soul_lantern":{"position":{"0":[0,0,0],"0.3":[0,0.35,0],"0.6":[0,0,0],"0.9":[0,0.35,0],"1.2":[0,0,0]},"rotation":{"0":[0,0,0],"0.3":[1,0,0],"0.6":[0,0,0],"0.9":[-1,0,0],"1.2":[0,0,0]}},
       "veil_tail":{"rotation":{"0":[0,0,0],"0.3":[0,0,-11],"0.6":[0,0,0],"0.9":[0,0,11],"1.2":[0,0,0]}},
       "veil_left":{"rotation":{"0":[0,0,-12],"0.3":[0,0,6],"0.6":[0,0,12],"0.9":[0,0,-6],"1.2":[0,0,-12]}},
       "veil_right":{"rotation":{"0":[0,0,12],"0.3":[0,0,-6],"0.6":[0,0,-12],"0.9":[0,0,6],"1.2":[0,0,12]}},
       "mantle_spines":{"rotation":{"0":[0,0,0],"0.6":[0,-5,0],"1.2":[0,0,0]}}
      }
    }
    animations["animation.gravebound.wraith.aim"]={
      "loop":False,"animation_length":0.28,"bones":{
       "reaper_claw_r":{"rotation":{"0":[0,0,0],"0.12":[-8,0,12],"0.28":[-12,0,18]}},
       "caster_gauntlet":{"rotation":{"0":[0,0,0],"0.12":[-10,0,5],"0.28":[-13,0,7]}},
       "veil_mask":{"rotation":{"0":[0,0,0],"0.28":[-2,0,0]}}
      }
    }
    animations["animation.gravebound.wraith.charge"]={
      "loop":False,"animation_length":0.42,"bones":{
       "reaper_claw_r":{"rotation":{"0":[-12,0,18],"0.18":[-22,0,23],"0.42":[-27,0,26]}},
       "caster_gauntlet":{"rotation":{"0":[-13,0,7],"0.2":[-26,0,8],"0.42":[-31,0,10]}},
       "soul_core_cage":{"rotation":{"0":[0,0,0],"0.2":[0,0,8],"0.42":[0,0,14]}},
       "soul_lantern":{"position":{"0":[0,0,0],"0.2":[0,0.18,0],"0.42":[0,0.28,0]}}
      }
    }
    animations["animation.gravebound.wraith.fire"]={
      "loop":False,"animation_length":0.32,"bones":{
       "reaper_claw_r":{"rotation":{"0":[-27,0,26],"0.08":[15,0,-7],"0.18":[-8,0,3],"0.32":[0,0,0]}},
       "caster_gauntlet":{"rotation":{"0":[-31,0,10],"0.08":[20,0,-6],"0.18":[-8,0,2],"0.32":[0,0,0]}},
       "soul_core_cage":{"rotation":{"0":[0,0,14],"0.08":[0,0,-9],"0.2":[0,0,3],"0.32":[0,0,0]}},
       "soul_lantern":{"position":{"0":[0,0.28,0],"0.08":[0,-0.22,0],"0.2":[0,0.08,0],"0.32":[0,0,0]}}
      }
    }
    animations["animation.gravebound.wraith.attack"]=copy.deepcopy(animations["animation.gravebound.wraith.fire"])
    write(path,doc)

def prepare_script(bp:Path)->None:
    path=bp/"scripts"/"main.js";source=path.read_text(encoding="utf-8")
    old_role='  if(["wraith","crypt_stalker","void_revenant"].includes(id))return "skirmisher";'
    new_role='  if(id==="wraith")return "artillery";\n  if(["crypt_stalker","void_revenant"].includes(id))return "skirmisher";'
    if old_role in source:source=source.replace(old_role,new_role,1)
    elif new_role not in source:raise ValueError("Wraith tactical role mapping not found")
    old_pulse='''}else if(id==="wraith"){
      entity.addEffect("speed",70,{amplifier:rank>=2?2:1,showParticles:false});particle(entity.dimension,"wraith_flame",{x:entity.location.x,y:entity.location.y+1,z:entity.location.z});
      if(rank>=2){const t=hostileNear(entity,5)[0];if(t){t.applyDamage(Math.round(9*scale),{cause:"magic",damagingEntity:entity});t.addEffect("weakness",45,{amplifier:0,showParticles:false});}}
    }else if(id==="crypt_guardian"){'''
    new_pulse='''}else if(id==="wraith"){
      entity.addEffect("speed",70,{amplifier:rank>=2?2:1,showParticles:false});
      particle(entity.dimension,"wraith_flame",{x:entity.location.x,y:entity.location.y+1,z:entity.location.z});
    }else if(id==="crypt_guardian"){'''
    if old_pulse in source:source=source.replace(old_pulse,new_pulse,1)
    elif 'if(rank>=2){const t=hostileNear(entity,5)[0]' in source:raise ValueError("Wraith close-range pulse damage was not removed")
    if "function updateWraithSoulRayEntity(" not in source:
        anchor="system.runInterval(updateLegion,40);"
        if anchor not in source:raise ValueError("Could not locate main script interval registration")
        ray_code=RAY_CODE
        source=source.replace(anchor,ray_code+"\n"+anchor+"\nsystem.runInterval(updateWraithSoulRay,4);",1)
    path.write_text(source,encoding="utf-8")

RAY_CODE = r'''
function setWraithRayPose(entity,pose){
 try{entity.setProperty("gravebound:aiming",pose==="aim");entity.setProperty("gravebound:charging",pose==="charge");entity.setProperty("gravebound:firing",pose==="fire");}catch{}
}
function wraithRayCycleValid(entity,cycle,dimensionId){
 try{return !!entity&&entity.isValid&&entity.dimension.id===dimensionId&&Number(entity.getDynamicProperty("gravebound:wraith_ray_cycle")||0)===cycle;}catch{return false;}
}
function wraithSoulRayCanTarget(entity,target){
 try{
  if(!entity||!target||!target.isValid||target.typeId==="minecraft:player"||target.hasTag("gb_owned"))return false;
  if(isHostileEntity(target))return true;
  const owner=String(entity.getDynamicProperty("gravebound:owner")||""),now=world.getAbsoluteTime();
  if(target.hasTag("gb_player_marked_prey")&&hostileFocusPriority(owner,target,now)>0)return true;
  return entity.getDynamicProperty("gravebound:hunting_active")===true&&target.hasTag("gb_hunt_prey")&&hostileFocusPriority(owner,target,now)>0;
 }catch{return false;}
}
function updateWraithSoulRayEntity(entity){
 try{
  if(!entity||!entity.isValid||entity.typeId!=="gravebound:wraith")return;
  const now=world.getAbsoluteTime(),targets=hostileNear(entity,30);
  if(!targets.length){if(!entity.getDynamicProperty("gravebound:wraith_ray_busy"))setWraithRayPose(entity,"idle");return;}
  const target=targets[0];if(!target||!target.isValid||target.dimension.id!==entity.dimension.id)return;
  const dx=target.location.x-entity.location.x,dy=target.location.y+0.65-entity.location.y-1.25,dz=target.location.z-entity.location.z;
  const horizontal=Math.max(0.01,Math.hypot(dx,dz)),yaw=Math.atan2(-dx,dz)*180/Math.PI,pitch=-Math.atan2(dy,horizontal)*180/Math.PI;
  try{entity.setRotation({x:pitch,y:yaw});}catch{}
  if(horizontal<8)entity.applyImpulse({x:-dx/horizontal*0.075,y:0.012,z:-dz/horizontal*0.075});
  else if(horizontal>23)entity.applyImpulse({x:dx/horizontal*0.026,y:Math.max(-0.025,Math.min(0.025,dy*0.012)),z:dz/horizontal*0.026});
  if(now<Number(entity.getDynamicProperty("gravebound:wraith_ray_next")||0))return;
  const rank=Math.max(0,Math.min(3,Number(entity.getDynamicProperty("gravebound:rank")||0)));
  entity.setDynamicProperty("gravebound:wraith_ray_next",now+Math.max(34,62-rank*7));
  const cycle=Number(entity.getDynamicProperty("gravebound:wraith_ray_cycle")||0)+1;
  entity.setDynamicProperty("gravebound:wraith_ray_cycle",cycle);entity.setDynamicProperty("gravebound:wraith_ray_busy",true);
  const dimensionId=entity.dimension.id,targetId=String(target.id);
  setWraithRayPose(entity,"aim");
  particle(entity.dimension,"soul_mote",{x:entity.location.x+0.25,y:entity.location.y+1.45,z:entity.location.z});
  particle(entity.dimension,"soul_arc",{x:entity.location.x,y:entity.location.y+1.2,z:entity.location.z});
  system.runTimeout(()=>{
   if(!wraithRayCycleValid(entity,cycle,dimensionId))return;
   setWraithRayPose(entity,"charge");
   particle(entity.dimension,"soul_arc",{x:entity.location.x,y:entity.location.y+1.25,z:entity.location.z});
   particle(entity.dimension,"soul_mote",{x:entity.location.x+0.2,y:entity.location.y+1.4,z:entity.location.z});
   system.runTimeout(()=>{
    if(!wraithRayCycleValid(entity,cycle,dimensionId))return;
    try{
     const dim=entity.dimension,live=dim.getEntities({location:entity.location,maxDistance:32}).find(e=>String(e.id)===targetId&&e.isValid);
     if(!live||!wraithSoulRayCanTarget(entity,live)||distance(live.location,entity.location)>30){
      setWraithRayPose(entity,"idle");entity.setDynamicProperty("gravebound:wraith_ray_busy",false);return;
     }
     const vx=live.location.x-entity.location.x,vy=live.location.y+0.65-entity.location.y-1.25,vz=live.location.z-entity.location.z;
     const length=Math.max(0.01,Math.sqrt(vx*vx+vy*vy+vz*vz)),dir={x:vx/length,y:vy/length,z:vz/length};
     const yawRad=yaw*Math.PI/180,origin={x:entity.location.x-Math.sin(yawRad)*0.38,y:entity.location.y+1.28,z:entity.location.z+Math.cos(yawRad)*0.38};
     let blockHit=null,entityHits=[];
     try{blockHit=dim.getBlockFromRay(origin,dir,{maxDistance:length,includeLiquidBlocks:false,includePassableBlocks:false});}catch{}
     try{entityHits=dim.getEntitiesFromRay(origin,dir,{maxDistance:length});}catch{}
     entityHits.sort((a,b)=>(Number(a.distance)||0)-(Number(b.distance)||0));
     const first=entityHits.find(h=>h.entity&&h.entity.id!==entity.id&&h.entity.typeId!=="minecraft:player"&&!h.entity.hasTag("gb_owned"));
     let blockDistance=Infinity,blockPoint=null;
     if(blockHit?.block?.location){
      const b=blockHit.block.location,f=blockHit.faceLocation;
      blockPoint=f?{x:b.x+f.x,y:b.y+f.y,z:b.z+f.z}:{x:b.x+0.5,y:b.y+0.5,z:b.z+0.5};
      blockDistance=distance(origin,blockPoint);
     }
     setWraithRayPose(entity,"fire");
     const firstDistance=first?(Number(first.distance)||Infinity):Infinity;
     const blockedByBlock=!!blockPoint&&blockDistance<=firstDistance+0.05;
     const canDamage=!!first&&wraithSoulRayCanTarget(entity,first.entity)&&blockDistance>firstDistance+0.05;
     const beamEnd=blockedByBlock
      ?blockPoint
      :first?.entity?.location
       ?{x:first.entity.location.x,y:first.entity.location.y+0.8,z:first.entity.location.z}
       :{x:live.location.x,y:live.location.y+0.8,z:live.location.z};
     lineFX(dim,origin,beamEnd,16);particle(dim,"soul_arc",beamEnd);
     particle(dim,"soul_mote",{x:(origin.x+beamEnd.x)/2,y:(origin.y+beamEnd.y)/2,z:(origin.z+beamEnd.z)/2});
     if(canDamage){
      const hit=first.entity;
      hit.applyDamage(9+rank*2+(rank===3?2:0),{cause:"magic",damagingEntity:entity});
      hit.addEffect("slowness",32,{amplifier:0,showParticles:false});soundFX(dim,"spell_impact",beamEnd,0.62,0.84);
     }else if(blockedByBlock)soundFX(dim,"spell_impact",beamEnd,0.42,0.68);
     system.runTimeout(()=>{
      if(wraithRayCycleValid(entity,cycle,dimensionId)){setWraithRayPose(entity,"idle");entity.setDynamicProperty("gravebound:wraith_ray_busy",false);}
     },5);
    }catch(e){try{setWraithRayPose(entity,"idle");entity.setDynamicProperty("gravebound:wraith_ray_busy",false);}catch{}console.warn("[Gravebound] Wraith Soul Ray failed: "+e);}
   },8);
  },4);
 }catch(e){console.warn("[Gravebound] Wraith targeting failed: "+e);}
}
function updateWraithSoulRay(){
 const seen=new Set();
 for(const player of world.getAllPlayers()){
  try{for(const entity of player.dimension.getEntities({type:"gravebound:wraith",location:player.location,maxDistance:64})){if(!seen.has(entity.id)){seen.add(entity.id);updateWraithSoulRayEntity(entity);}}}catch{}
 }
}
'''

def apply(root:Path)->dict:
    bp=root/"src"/"BP";rp=root/"src"/"RP"
    prepare_entity(bp,rp)
    prepare_animations(rp)
    geometry_count=prepare_geometries(rp)
    paint_wraith_atlas(rp/"textures"/"entity"/"wraith.png")
    prepare_script(bp)
    # The animation queries read synced BP entity properties.
    gate=root/"tools"/"release_gate.py";gate_text=gate.read_text(encoding="utf-8")
    anchor='    "modified_move_speed": "entity",'
    if '"property": "entity"' not in gate_text:
        if anchor not in gate_text:raise ValueError("Release-gate Molang allowlist anchor not found")
        gate_text=gate_text.replace(anchor,anchor+'\n    "property": "entity",',1)
        gate.write_text(gate_text,encoding="utf-8")
    manifests={}
    for pack in (bp,rp):
        path=pack/"manifest.json";data=read(path);data["header"]["version"]=VERSION
        for module in data.get("modules",[]):
            if "version" in module:module["version"]=VERSION
        write(path,data);manifests[pack]=data
    bm,rm=manifests[bp],manifests[rp];matches=0
    for dependency in bm.get("dependencies",[]):
        if dependency.get("uuid")==rm["header"]["uuid"]:
            dependency["version"]=VERSION;matches+=1
    if matches!=1:raise ValueError(f"Expected exactly one Behavior Pack dependency on Resource Pack UUID; found {matches}")
    write(bp/"manifest.json",bm)
    main=bp/"scripts"/"main.js";source=main.read_text(encoding="utf-8")
    old="Rise of the Necromancer v2.42.28 initialized.";new="Rise of the Necromancer v2.42.29 initialized."
    if old in source:source=source.replace(old,new,1)
    elif new not in source:raise ValueError("Expected v2.42.28 startup banner before v2.42.29 preparation")
    main.write_text(source,encoding="utf-8")
    # Align the manifest-version regression with this release.
    version_test=root/"tests"/"test_visual_evolution_models.py"
    if version_test.exists():
        test_source=version_test.read_text(encoding="utf-8")
        test_source=test_source.replace("[2,42,28]","[2,42,29]")
        version_test.write_text(test_source,encoding="utf-8")
    # Fail closed on entity, atlas, client mapping and generated geometry references.
    wraith=read(bp/"entities"/"wraith.json")["minecraft:entity"]
    if "minecraft:behavior.melee_attack" in wraith.get("components",{}):raise ValueError("Wraith melee AI component still present")
    for prop in ("gravebound:aiming","gravebound:charging","gravebound:firing"):
        if prop not in wraith["description"].get("properties",{}):raise ValueError(f"Missing Wraith sync property {prop}")
    client=read(rp/"entity"/"wraith.entity.json")["minecraft:client_entity"]["description"]
    if any(texture!="textures/entity/wraith" for texture in client.get("textures",{}).values()):raise ValueError("Wraith texture alias not mapped to new atlas")
    required_groups={
      "gravebound:champion_soul_sniper":16,"gravebound:champion_bone_ballista":17,
      "gravebound:legendary_soul_sniper":36,"gravebound:legendary_bone_ballista":37
    }
    for group,variant in required_groups.items():
        actual=wraith.get("component_groups",{}).get(group,{}).get("minecraft:variant",{}).get("value")
        if actual!=variant:raise ValueError(f"Wraith Artillery doctrine mismatch: {group}={actual}")
        if group.split(":",1)[1] not in client.get("geometry",{}):raise ValueError(f"Missing Wraith Artillery geometry selector: {group}")
    available=set()
    for model in (rp/"models"/"entity").glob("*.json"):
        for geometry in read(model).get("minecraft:geometry",[]):available.add(geometry.get("description",{}).get("identifier"))
    expected={ "geometry.gravebound.wraith" }|{spec[0] for spec in GEO_SPECS.values()}|{spec[0] for spec in EVOLUTIONS}
    missing=expected-available
    if missing:raise ValueError(f"Missing Wraith model IDs: {sorted(missing)}")
    return {"version":VERSION,"wraith_geometries":geometry_count,"atlas":"128x128 RGBA","soul_ray":"charged hitscan with block occlusion","melee_ai":"removed"}
if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument("--root",type=Path,required=True);args=parser.parse_args()
    print("Prepared v2.42.29:",apply(args.root))
