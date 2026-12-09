from pathlib import Path
import json, math

ROOT=Path(__file__).resolve().parents[1]
MODELS=ROOT/"src/RP/models/entity"
ANIM=ROOT/"src/RP/animations/gravebound.animation.json"
MATERIALS={"bone":(2,2),"bone2":(66,2),"iron":(130,2),"black":(194,2),
"cloth":(2,66),"leather":(66,66),"gold":(130,66),"glow":(194,66),
"shadow":(2,130),"red":(66,130),"stone":(130,130),"silver":(194,130),
"wood":(2,194),"purple":(66,194),"teal":(130,194)}
def cube(o,s,m="bone",rot=None,pad=0):
    x={"origin":list(o),"size":list(s),"uv":list(MATERIALS[m])}
    if rot is not None:
        x["rotation"]=list(rot); x["pivot"]=[o[0]+s[0]/2,o[1]+s[1]/2,o[2]+s[2]/2]
    if pad:x["inflate"]=pad
    return x
def bone(name,pivot,parent=None,cubes=None):
    d={"name":name,"pivot":list(pivot),"cubes":cubes or []}
    if parent:d["parent"]=parent
    return d
def reshape(bones,sx=1.0,sy=1.0,sz=1.0):
    """Scale a complete creature rig around its root without breaking pivots."""
    for b in bones:
        b["pivot"]=[b["pivot"][0]*sx,b["pivot"][1]*sy,b["pivot"][2]*sz]
        for c in b.get("cubes",[]):
            x,y,z=c["origin"];w,h,d=c["size"]
            c["origin"]=[x*sx,y*sy,z*sz]
            c["size"]=[w*sx,h*sy,d*sz]
            if "pivot" in c:
                px,py,pz=c["pivot"];c["pivot"]=[px*sx,py*sy,pz*sz]
    return bones
def doc(entity,variant,bones,bounds=(4.6,5.6,1.2)):
    return {"description":{"identifier":f"geometry.gravebound.{entity}_{variant}",
      "texture_width":256,"texture_height":256,"visible_bounds_width":bounds[0],
      "visible_bounds_height":bounds[1],"visible_bounds_offset":[0,bounds[2],0]},"bones":bones}
def apply_bone_archer_palette(entity,bones):
    """Keep exposed bone as an accent; follow Bone Archer's dark cloth/armour language."""
    for b in bones:
        name=b["name"]
        for c in b.get("cubes",[]):
            u,v=c.get("uv",[2,2])
            material=next((k for k,xy in MATERIALS.items() if list(xy)==[u,v]),"bone")
            if entity=="warden":
                if name=="skull":
                    if material in ("bone","bone2"): material="bone"
                elif name=="torso":
                    if material in ("bone","bone2"): material="iron"
                    x,y,z=c["origin"];w,h,d=c["size"]
                    if material=="iron" and h<=2 and d<=2 and 13<=y<=20:
                        material="bone"
                elif name=="arm_left":
                    if material in ("bone","bone2"): material="leather"
                elif name in ("arm_right","cleaver","helmet_crest"):
                    if material in ("bone","bone2"): material="iron"
                elif name in ("leg_left","leg_right"):
                    if material in ("bone","bone2"): material="leather"
                elif name=="back_cloth":
                    if material in ("bone","bone2"): material="cloth"
            elif entity=="hunter":
                if name=="skull":
                    if material=="bone2": material="bone"
                elif name in ("thorax","abdomen"):
                    if material=="bone": material="black"
                    elif material=="bone2": material="iron"
                elif name.startswith("leg_"):
                    if material in ("bone","bone2"): material="iron"
                elif name=="dorsal_crown":
                    if material in ("bone","bone2"): material="silver"
            elif entity=="colossus":
                if name=="skull":
                    if material=="bone2": material="bone"
                elif name in ("spine","ossuary_arch","ribcage"):
                    if material=="bone": material="stone"
                    elif material=="bone2": material="iron"
                elif name=="soul_core":
                    if material in ("bone","bone2"): material="silver"
                elif name.startswith("arm_") or name.startswith("leg_"):
                    if material=="bone": material="stone"
                    elif material=="bone2": material="iron"
            c["uv"]=list(MATERIALS[material])
    return bones

def warden(rank=0,evo="standard"):
    # Gravebound Warden: a compact, asymmetrical burial infantryman.
    # Its identity is a sloped coffin-plate cuirass, wrapped left side,
    # oversized battered right pauldron, split tabard and a broad grave cleaver.
    # It deliberately does NOT inherit the Archer's mantle/shoulder silhouette.
    accent={"standard":"purple","spectral":"purple","royal":"gold","corrupted":"red"}[evo]
    bones=[
      bone("root",(0,0,0)),
      bone("torso",(0,19,0),"root",[
        cube((-4,12,-3),(8,13,5),"black"),
        cube((-4,19,-4),(8,7,2),"iron"),
        cube((-5,20,-5),(5,5,1),"silver",(0,0,-8)),
        cube((0,17,-5),(3,7,1),"black",(0,0,8)),
        cube((-4,13,-5),(8,2,1),"leather"),
        cube((-2,14,-6),(2,3,1),"gold"),
        cube((0,13,-6),(2,3,1),accent),
        cube((-5,11,-3),(10,2,5),"leather"),
        cube((-5,8,-4),(10,3,2),"black"),
        cube((-3,5,-4),(6,5,2),"cloth"),
        cube((-4,4,-5),(3,7,1),"cloth",(0,0,7)),
        cube((1,3,-5),(3,8,1),"cloth",(0,0,-11)),
        cube((-3,12,3),(6,10,2),"leather"),
        cube((-2,10,5),(4,8,1),"cloth")]),
      bone("skull",(0,31,-1),"torso",[
        cube((-2.5,28,-3),(5,7,4),"bone"),
        cube((-2,28,-4),(4,2,2),"bone2"),
        cube((-3,32,-5),(6,2,2),"black"),
        cube((-3,31,-6),(1,2,1),"shadow"),
        cube((2,31,-6),(1,2,1),"shadow"),
        cube((-3,31,-7),(1,1,1),accent),
        cube((2,31,-7),(1,1,1),accent),
        cube((-2,28,-5),(4,2,2),"bone"),
        cube((-3,29,-2),(1,3,3),"bone"),
        cube((2,29,-2),(1,3,3),"bone")]),
      bone("helmet_crest",(0,34,0),"skull",[
        cube((-3,33,-3),(6,2,4),"black"),
        cube((-4,34,-2),(3,3,3),"iron",(0,0,-18)),
        cube((1,35,-2),(3,2,3),"leather"),
        cube((-1,36,-2),(2,2,3),"silver")]),
      bone("arm_left",(5,23,0),"torso",[
        cube((4,18,-2),(3,6,4),"leather"),
        cube((5,14,-2),(2,5,3),"bone2"),
        cube((4,10,-2),(3,4,4),"leather"),
        cube((4,8,-3),(3,2,4),"bone"),
        cube((3,18,1),(4,5,2),"cloth",(0,0,9))]),
      bone("arm_right",(-5,23,0),"torso",[
        cube((-8,18,-3),(5,6,5),"iron",(0,0,-12)),
        cube((-9,14,-3),(4,5,5),"black"),
        cube((-9,10,-3),(4,4,5),"iron"),
        cube((-10,8,-4),(4,2,5),"silver"),
        cube((-8,20,1),(4,4,3),"leather")]),
      bone("cleaver",(-8,10,-1),"arm_right",[
        cube((-10,3,-2),(3,8,2),"leather"),
        cube((-11,1,-3),(5,3,3),"iron"),
        cube((-17,0,-3),(12,3,2),"silver"),
        cube((-18,1,-3),(2,6,2),"black"),
        cube((-12,6,-4),(2,2,1),"gold"),
        cube((-20,2,-2),(3,4,2),"iron")]),
      bone("leg_left",(3,11,0),"root",[
        cube((2,4,-2),(3,8,4),"black"),
        cube((1,1,-3),(5,4,6),"leather"),
        cube((1,7,-4),(4,4,2),"iron"),
        cube((0,0,-4),(6,2,7),"iron")]),
      bone("leg_right",(-3,11,0),"root",[
        cube((-5,4,-2),(3,8,4),"black"),
        cube((-6,1,-3),(5,4,6),"leather"),
        cube((-6,7,-4),(4,4,2),"leather"),
        cube((-7,0,-4),(6,2,7),"black")]),
      bone("back_cloth",(0,18,3),"torso",[
        cube((-3,9,3),(6,12,2),"cloth"),
        cube((-4,4,4),(3,8,2),"cloth",(0,0,9)),
        cube((1,3,4),(3,9,2),"leather",(0,0,-12)),
        cube((-4,18,4),(3,4,2),"black"),
        cube((2,17,4),(3,5,2),"cloth")]),
      bone("coffin_pauldron",(-5,23,0),"torso",[
        cube((-9,21,-3),(6,5,5),"black",(0,0,-12)),
        cube((-10,20,-4),(5,3,5),"iron",(0,0,-10)),
        cube((-9,24,-4),(4,2,5),"silver"),
        cube((-8,22,-5),(2,2,1),"gold")]),
      bone("wrapped_shoulder",(5,23,0),"torso",[
        cube((4,21,-2),(4,3,4),"leather",(0,0,12)),
        cube((5,20,-3),(3,2,4),"cloth"),
        cube((4,24,-1),(4,1,3),"bone2")]),
      bone("belt_hardware",(0,10,0),"torso",[
        cube((-4,9,-5),(8,2,2),"black"),
        cube((-1,9,-6),(2,2,1),"gold"),
        cube((-4,7,-4),(2,3,2),"iron"),
        cube((3,7,-4),(2,3,2),"iron")]),
      bone("left_tasset",(3,9,0),"torso",[
        cube((1,4,-5),(3,6,1),"leather",(0,0,7)),
        cube((1,5,-6),(2,4,1),"cloth"),
        cube((2,3,-5),(2,2,1),"iron")]),
      bone("right_tasset",(-3,9,0),"torso",[
        cube((-4,4,-5),(3,7,1),"cloth",(0,0,-10)),
        cube((-4,5,-6),(2,5,1),"leather"),
        cube((-5,3,-5),(2,2,1),"silver")]),
      bone("left_greave",(3,8,0),"leg_left",[
        cube((1,5,-4),(4,4,2),"iron"),
        cube((1,2,-4),(4,3,2),"leather"),
        cube((0,1,-5),(5,2,2),"silver")]),
      bone("right_greave",(-3,8,0),"leg_right",[
        cube((-5,5,-4),(4,4,2),"leather"),
        cube((-5,2,-4),(4,3,2),"black"),
        cube((-6,1,-5),(5,2,2),"iron")]),
      bone("weapon_bracer",(-8,15,0),"arm_right",[
        cube((-9,15,-5),(4,3,2),"iron"),
        cube((-10,12,-5),(2,3,2),"silver"),
        cube((-8,12,-5),(2,3,2),"black"),
        cube((-9,11,-5),(3,1,2),"gold")]),
      bone("neck_wrap",(0,27,-2),"torso",[
        cube((-3,25,-3),(6,3,3),"leather"),
        cube((-2,27,-4),(4,2,2),"black"),
        cube((-3,24,-3),(2,2,3),"cloth")])]
    # Rank growth adds fitted plate and weight, not a recoloured copy.
    if rank>=1:
        bones[1]["cubes"] += [cube((-4,20,-5),(3,5,2),"silver"),cube((1,19,-5),(3,5,2),"iron")]
        bones[10]["cubes"] += [cube((-10,23,-4),(6,2,5),"silver")]
    if rank>=2:
        bones[1]["cubes"] += [cube((-4,14,-5),(8,3,2),"iron"),cube((-4,12,3),(8,3,2),"black")]
        bones[11]["cubes"] += [cube((4,22,-3),(5,2,4),"silver")]
    if rank>=3:
        bones[1]["cubes"] += [cube((-5,21,-5),(10,3,2),"gold")]
        bones[2]["cubes"] += [cube((-4,35,-2),(8,2,4),"iron")]
        bones[10]["cubes"] += [cube((-11,22,-3),(7,2,5),"gold")]
    if evo=="spectral":
        bones[1]["cubes"] += [cube((-1,14,-6),(2,5,1),"glow")]
        bones[9]["cubes"] += [cube((-4,8,5),(2,13,2),"glow"),cube((2,6,5),(2,15,2),"glow")]
    elif evo=="royal":
        bones[1]["cubes"] += [cube((-4,13,-5),(8,9,2),"gold")]
        bones[2]["cubes"] += [cube((-1,36,-2),(2,3,2),"glow")]
    elif evo=="corrupted":
        bones[1]["cubes"] += [cube((-5,13,-5),(3,9,2),"red",(0,0,-14)),cube((2,14,3),(3,9,2),"red",(0,0,14))]
        bones[9]["cubes"] += [cube((-4,10,5),(2,10,2),"red")]
    return reshape(apply_bone_archer_palette("warden",bones),1.12,1.12,0.96)
def hunter(rank=0,evo="standard"):
    accent={"standard":"purple","spectral":"purple","royal":"gold","corrupted":"red"}[evo]
    bones=[bone("root",(0,0,0)),
      bone("thorax",(0,13,0),"root",[
        cube((-5,10,-8),(10,7,17),"black"),cube((-4,12,-9),(8,4,18),"bone"),
        cube((-6,15,-5),(12,4,11),"iron"),cube((-3,16,-7),(6,2,14),accent),
        cube((-3,9,8),(6,5,7),"leather"),cube((-5,13,1),(10,3,8),"bone2")]),
      bone("skull",(0,15,-9),"thorax",[
        cube((-3,12,-14),(6,5,7),"bone"),cube((-2,15,-15),(4,2,4),"iron"),
        cube((-4,15,-15),(2,2,2),accent),cube((2,15,-15),(2,2,2),accent),
        cube((-1,11,-17),(2,3,4),"black"),cube((-5,16,-13),(2,5,2),"bone2",(0,0,-20)),
        cube((3,16,-13),(2,5,2),"bone2",(0,0,20))]),
      bone("abdomen",(0,12,7),"thorax",[
        cube((-4,8,5),(8,6,8),"black"),cube((-5,10,8),(10,4,7),"bone"),
        cube((-3,11,13),(6,3,4),"iron")]),
      bone("dorsal_crown",(0,18,2),"thorax",[
        cube((-2,17,-1),(4,6,9),"bone2"),cube((-5,18,3),(3,5,8),"iron",(0,0,-18)),
        cube((2,18,3),(3,5,8),"iron",(0,0,18))])]
    for n,piv,side,z,limb in [
      ("front_l",(5,12,-6),1,-6,"hook"),("front_r",(-5,12,-6),-1,-6,"hook"),
      ("mid_l",(6,12,0),1,0,"brace"),("mid_r",(-6,12,0),-1,0,"brace"),
      ("rear_l",(5,12,7),1,7,"jump"),("rear_r",(-5,12,7),-1,7,"jump")]:
        x=side
        bones.append(bone("leg_"+n,piv,"root",[
          cube((x*4-1,5,z),(2,8,3),"black",(0,0,side*22)),
          cube((x*5-1,2,z-1),(2,4,5),"bone2",(0,0,side*12)),
          cube((x*6-1,1,z-3),(2,3,4),"iron",(0,0,side*10))]))
    bones += [bone("soul_sensors",(0,17,-8),"skull",[cube((-5,17,-13),(2,2,2),accent),cube((3,17,-13),(2,2,2),accent)])]
    # Ossuary Hunter: differentiated six-limb anatomy. Foreclaws hook forward,
    # middle limbs brace the ribbed thorax, and rear limbs carry the spring mass.
    for b in bones:
        n=b["name"]
        if n=="leg_front_l":
            b["cubes"] += [cube((5,4,-10),(3,5,3),"bone2",(0,0,-28)),
                           cube((7,2,-13),(2,4,3),"iron",(0,0,-35)),
                           cube((4,10,-7),(3,3,4),"silver")]
        elif n=="leg_front_r":
            b["cubes"] += [cube((-8,4,-10),(3,5,3),"bone2",(0,0,28)),
                           cube((-9,2,-13),(2,4,3),"iron",(0,0,35)),
                           cube((-7,10,-7),(3,3,4),"silver")]
        elif n=="leg_mid_l":
            b["cubes"] += [cube((5,7,-1),(4,5,4),"bone2"),
                           cube((7,3,-1),(3,3,5),"iron",(0,0,-12)),
                           cube((8,1,-2),(3,2,6),"silver")]
        elif n=="leg_mid_r":
            b["cubes"] += [cube((-9,7,-1),(4,5,4),"bone2"),
                           cube((-10,3,-1),(3,3,5),"iron",(0,0,12)),
                           cube((-11,1,-2),(3,2,6),"silver")]
        elif n=="leg_rear_l":
            b["cubes"] += [cube((4,8,7),(4,6,5),"leather"),
                           cube((5,4,10),(4,5,5),"bone2",(0,0,-18)),
                           cube((6,1,13),(3,3,5),"iron",(0,0,-12))]
        elif n=="leg_rear_r":
            b["cubes"] += [cube((-8,8,7),(4,6,5),"leather"),
                           cube((-9,4,10),(4,5,5),"bone2",(0,0,18)),
                           cube((-9,1,13),(3,3,5),"iron",(0,0,12))]
    bones[1]["cubes"] += [
      cube((-6,14,-8),(3,3,12),"bone2",(0,0,-12)),
      cube((3,14,-8),(3,3,12),"bone2",(0,0,12)),
      cube((-5,18,-6),(10,2,9),"silver"),
      cube((-4,8,10),(8,3,4),"leather")]
    bones[2]["cubes"] += [
      cube((-3,12,-18),(6,2,3),"bone2"),
      cube((-4,13,-18),(2,2,2),"glow"),cube((2,13,-18),(2,2,2),"glow"),
      cube((-2,10,-19),(4,2,3),"iron")]
    bones[4]["cubes"] += [
      cube((-7,20,1),(3,7,9),"bone2",(0,0,-22)),
      cube((4,20,1),(3,7,9),"bone2",(0,0,22))]
    # Predator skull: split lower jaw, needle teeth and swept-back horn blades.
    bones[2]["cubes"] += [cube((-3,10,-17),(6,2,4),"bone2"),cube((-2,9,-19),(1,2,2),"bone"),cube((1,9,-19),(1,2,2),"bone"),cube((-4,11,-18),(2,2,2),"bone2"),cube((2,11,-18),(2,2,2),"bone2"),cube((-5,18,-12),(2,3,6),"bone2",(0,0,-32)),cube((3,18,-12),(2,3,6),"bone2",(0,0,32))]
    # Distinct dorsal vertebrae and open rib arcs along the thorax.
    bones[1]["cubes"] += [cube((-6,14,-3),(2,5,9),"bone2",(0,0,-18)),cube((4,14,-3),(2,5,9),"bone2",(0,0,18)),cube((-5,11,3),(2,4,8),"bone2",(0,0,-20)),cube((3,11,3),(2,4,8),"bone2",(0,0,20)),cube((-2,17,1),(4,2,11),"silver")]
    bones[3]["cubes"] += [cube((-3,8,12),(2,4,5),"bone2",(0,0,-18)),cube((1,8,12),(2,4,5),"bone2",(0,0,18)),cube((-2,9,15),(4,2,3),"bone")]
    bones[1]["cubes"] += [cube((-6,16,-5),(3,2,2),"glow"),cube((3,16,-5),(3,2,2),"glow")]
    if rank>=1:bones[1]["cubes"] += [cube((-6,16,-4),(12,4,9),"silver")]
    if rank>=2:bones[4]["cubes"] += [cube((-7,19,0),(14,4,12),"gold")]
    if rank>=3:bones[1]["cubes"] += [cube((-7,12,-7),(14,3,15),"gold")]
    if evo=="spectral":
        bones[4]["cubes"] += [cube((-8,18,0),(3,8,14),"glow"),cube((5,18,0),(3,8,14),"glow")]
        bones[1]["cubes"] += [cube((-2,14,-9),(4,3,17),"glow")]
    elif evo=="royal":
        bones[4]["cubes"] += [cube((-8,20,0),(16,5,14),"gold")]
        bones[1]["cubes"] += [cube((-6,17,-6),(12,3,14),"gold")]
    elif evo=="corrupted":
        bones[4]["cubes"] += [cube((-8,17,1),(4,9,13),"red",(0,0,-16)),cube((4,15,1),(4,11,13),"red",(0,0,18))]
        bones[3]["cubes"] += [cube((-3,9,12),(6,5,7),"red")]
    # Stretch the predator along its spine and reduce the solid thorax mass.
    bones[1]["cubes"][0]={"origin":[-3,11,-9],"size":[6,4,19],"uv":list(MATERIALS["black"])}
    bones[1]["cubes"][1]={"origin":[-3,12,-10],"size":[6,2,20],"uv":list(MATERIALS["bone"])}
    bones[1]["cubes"][2]={"origin":[-4,15,-6],"size":[8,2,13],"uv":list(MATERIALS["iron"])}
    bones[3]["cubes"][0]={"origin":[-3,9,6],"size":[6,4,11],"uv":list(MATERIALS["black"])}
    bones[3]["cubes"][1]={"origin":[-3,10,8],"size":[6,2,9],"uv":list(MATERIALS["bone"])}
    # Additional narrow vertebrae keep the thorax skeletal instead of a solid dog-like block.
    bones[1]["cubes"] += [cube((-1,18,-5),(2,2,5),"silver"),cube((-1,17,1),(2,2,5),"bone2"),
                          cube((-1,15,7),(2,2,5),"silver"),cube((-1,13,13),(2,2,4),"bone2")]
    bones[2]["cubes"] += [cube((-5,14,-18),(2,2,3),"bone2"),cube((3,14,-18),(2,2,3),"bone2")]
    # Six legs use broad overlapping hip sockets and three continuous segments.
    # Front hooks angle toward the prey, middle legs brace wide, and rear legs
    # sweep backward to give the hunter a low, insect-predator stance.
    for name,side in (("leg_front_l",1),("leg_front_r",-1),
                      ("leg_mid_l",1),("leg_mid_r",-1),
                      ("leg_rear_l",1),("leg_rear_r",-1)):
        limb=next(b for b in bones if b["name"]==name)
        if "front" in name:
            limb["cubes"]=[
              cube((side*3-2,9,-10),(5,5,5),"iron"),
              cube((side*4-1,7,-14),(4,4,10),"bone2",(0,side*8,side*12)),
              cube((side*5-1,5,-20),(4,4,10),"iron",(0,side*10,side*10)),
              cube((side*7-1,2,-25),(3,3,7),"silver",(0,side*12,side*10)),
              cube((side*8-1,1,-28),(2,2,4),"bone2",(0,side*8,side*6))]
        elif "mid" in name:
            limb["cubes"]=[
              cube((side*3-2,9,-1),(5,5,5),"iron"),
              cube((side*4-1,7,0),(9,4,4),"bone2",(0,side*4,0)),
              cube((side*9-1,5,0),(9,4,4),"iron",(0,side*5,side*4)),
              cube((side*13-1,3,-1),(7,4,5),"silver")]
        else:
            limb["cubes"]=[
              cube((side*3-2,9,9),(5,5,5),"iron"),
              cube((side*4-1,7,11),(4,4,9),"bone2",(0,-side*8,-side*10)),
              cube((side*5-1,5,18),(4,4,10),"iron",(0,-side*10,-side*10)),
              cube((side*7-1,2,24),(4,4,7),"silver",(0,-side*10,-side*8))]
    # Exposed sockets visibly join each appendage to the segmented thorax.
    bones[1]["cubes"] += [
      cube((-7,9,-12),(6,6,7),"bone2"),cube((1,9,-12),(6,6,7),"bone2"),
      cube((-7,9,-3),(6,6,7),"iron"),cube((1,9,-3),(6,6,7),"iron"),
      cube((-7,9,6),(6,6,7),"bone2"),cube((1,9,6),(6,6,7),"bone2")]
    # Thin dark-teal membranes sit behind the ribbed thorax, not over its bones.
    bones[1]["cubes"] += [
      cube((-5,12,-4),(2,1,10),"teal"),cube((3,12,-4),(2,1,10),"teal"),
      cube((-5,11,6),(2,1,8),"shadow"),cube((3,11,6),(2,1,8),"shadow")]
    return reshape(apply_bone_archer_palette("hunter",bones),0.82,0.90,1.52)
def colossus(rank=0,evo="standard"):
    accent={"standard":"purple","spectral":"purple","royal":"gold","corrupted":"red"}[evo]
    bones=[bone("root",(0,0,0)),
      bone("spine",(0,20,0),"root",[cube((-2,8,-2),(4,27,4),"bone"),cube((-3,25,1),(6,8,2),"iron")]),
      bone("ossuary_arch",(0,29,0),"spine",[cube((-8,27,2),(3,17,3),"stone"),cube((5,27,2),(3,17,3),"stone"),cube((-8,42,2),(16,3,3),"stone"),cube((-10,39,1),(3,6,3),"bone2"),cube((7,39,1),(3,6,3),"bone2")]),
      bone("skull",(0,31,-2),"ossuary_arch",[cube((-3,29,-5),(6,7,5),"bone"),cube((-4,35,-4),(8,2,5),"iron"),cube((-4,31,-7),(2,2,2),"shadow"),cube((2,31,-7),(2,2,2),"shadow"),cube((-3,32,-8),(1,1,1),accent),cube((2,32,-8),(1,1,1),accent),cube((-1,28,-6),(2,2,2),"bone2")]),
      bone("ribcage",(0,25,-1),"spine",[cube((-7,19,-4),(3,14,2),"bone2"),cube((4,19,-4),(3,14,2),"bone2"),cube((-6,30,-4),(12,2,2),"bone"),cube((-5,19,-3),(10,2,2),"bone"),cube((-5,22,-5),(10,2,2),"iron"),cube((-2,24,-7),(4,5,2),accent)]),
      bone("soul_core",(0,25,-6),"ribcage",[cube((-3,23,-8),(6,6,3),accent),cube((-2,24,-9),(4,4,2),"bone2")]),
      bone("arm_l",(10,31,0),"spine",[cube((8,21,-3),(5,12,5),"stone"),cube((8,17,-4),(5,6,6),"bone2"),cube((7,14,-5),(7,5,7),"iron"),cube((6,10,-6),(9,5,9),"bone"),cube((6,6,-7),(2,5,2),"bone2"),cube((8,6,-7),(2,5,2),"bone2"),cube((10,6,-7),(2,5,2),"bone2")]),
      bone("arm_r",(-10,31,0),"spine",[cube((-13,21,-3),(5,12,5),"stone"),cube((-13,17,-4),(5,6,6),"bone2"),cube((-14,14,-5),(7,5,7),"iron"),cube((-15,10,-6),(9,5,9),"bone"),cube((-14,6,-7),(2,5,2),"bone2"),cube((-12,6,-7),(2,5,2),"bone2"),cube((-10,6,-7),(2,5,2),"bone2")]),
      bone("leg_l",(4,13,0),"root",[cube((2,6,-3),(5,9,6),"stone"),cube((1,1,-4),(7,6,8),"iron"),cube((0,0,-6),(9,3,11),"stone")]),
      bone("leg_r",(-4,13,0),"root",[cube((-7,6,-3),(5,9,6),"stone"),cube((-8,1,-4),(7,6,8),"iron"),cube((-9,0,-6),(9,3,11),"stone")]),
      bone("chains",(0,30,4),"ossuary_arch",[cube((-10,23,5),(2,17,2),"gold"),cube((8,23,5),(2,17,2),"gold")])]
    # Tombbound Colossus: layered grave-architecture, segmented rib vault,
    # massive unequal pauldrons, articulated gauntlets and hanging chain hardware.
    bones[1]["cubes"] += [
      cube((-4,17,-4),(8,3,3),"bone2"),
      cube((-5,12,-4),(2,8,2),"bone2"),cube((3,12,-4),(2,8,2),"bone2"),
      cube((-6,20,2),(12,3,3),"stone"),
      cube((-3,9,-3),(6,3,3),"iron")]
    bones[2]["cubes"] += [
      cube((-11,31,1),(3,12,3),"stone",(0,0,-12)),
      cube((8,31,1),(3,12,3),"stone",(0,0,12)),
      cube((-12,44,1),(5,3,4),"bone2"),cube((7,44,1),(5,3,4),"bone2"),
      cube((-7,47,1),(14,2,3),"iron"),
      cube((-10,35,-1),(3,5,3),"silver"),cube((7,35,-1),(3,5,3),"silver")]
    bones[3]["cubes"] += [
      cube((-5,31,-6),(3,4,2),"bone2",(0,0,-12)),
      cube((2,31,-6),(3,4,2),"bone2",(0,0,12)),
      cube((-2,28,-8),(4,2,2),"iron"),
      cube((-5,34,-6),(3,2,2),"stone")]
    bones[4]["cubes"] += [
      cube((-8,27,-6),(3,3,3),"bone2"),cube((5,27,-6),(3,3,3),"bone2"),
      cube((-7,23,-6),(2,4,2),"bone2"),cube((5,23,-6),(2,4,2),"bone2"),
      cube((-6,19,-6),(2,3,2),"bone2"),cube((4,19,-6),(2,3,2),"bone2"),
      cube((-2,20,-8),(4,3,2),"glow")]
    bones[6]["cubes"] += [
      cube((7,27,-4),(7,4,7),"stone"),cube((6,24,-5),(8,3,8),"iron"),
      cube((5,18,-5),(3,3,7),"bone2"),cube((11,18,-5),(3,3,7),"bone2"),
      cube((6,14,-6),(9,3,9),"stone")]
    bones[7]["cubes"] += [
      cube((-14,27,-4),(7,4,7),"stone"),cube((-14,24,-5),(8,3,8),"iron"),
      cube((-13,18,-5),(3,3,7),"bone2"),cube((-7,18,-5),(3,3,7),"bone2"),
      cube((-14,14,-6),(9,3,9),"stone")]
    bones[8]["cubes"] += [
      cube((1,9,-4),(7,3,7),"bone2"),cube((0,4,-5),(8,3,8),"stone"),
      cube((0,1,-7),(9,2,11),"iron")]
    bones[9]["cubes"] += [
      cube((-8,9,-4),(7,3,7),"bone2"),cube((-8,4,-5),(8,3,8),"stone"),
      cube((-9,1,-7),(9,2,11),"iron")]
    bones[10]["cubes"] += [
      cube((-11,19,5),(2,2,2),"gold"),cube((-11,15,5),(2,2,2),"gold"),
      cube((-11,11,5),(2,2,2),"gold"),cube((-11,7,5),(2,2,2),"gold"),
      cube((9,19,5),(2,2,2),"gold"),cube((9,15,5),(2,2,2),"gold"),
      cube((9,11,5),(2,2,2),"gold"),cube((9,7,5),(2,2,2),"gold")]
    # Colossus: the suspended skull and heart sit inside a true rib vault;
    # stone-bone buttresses, layered masonry and dangling chain links define scale.
    bones[2]["cubes"] += [cube((-11,28,2),(3,17,4),"stone",(0,0,-8)),cube((8,28,2),(3,17,4),"stone",(0,0,8)),cube((-9,45,0),(18,3,5),"stone"),cube((-7,47,-1),(14,2,4),"bone2")]
    bones[4]["cubes"] += [cube((-8,27,-5),(2,10,3),"bone2",(0,0,-22)),cube((6,27,-5),(2,10,3),"bone2",(0,0,22)),cube((-7,20,-5),(2,8,3),"bone2",(0,0,-18)),cube((5,20,-5),(2,8,3),"bone2",(0,0,18)),cube((-5,32,-4),(2,7,3),"bone2",(0,0,-14)),cube((3,32,-4),(2,7,3),"bone2",(0,0,14))]
    bones[5]["cubes"] += [cube((-2,22,-10),(4,3,3),"glow"),cube((-1,25,-10),(2,2,3),"silver")]
    bones[6]["cubes"] += [cube((9,31,-5),(6,5,7),"stone"),cube((10,27,-6),(5,4,7),"bone2"),cube((11,8,-8),(2,4,2),"gold"),cube((14,8,-8),(2,4,2),"gold"),cube((11,4,-8),(2,3,2),"gold")]
    bones[7]["cubes"] += [cube((-15,31,-5),(6,5,7),"stone"),cube((-14,27,-6),(5,4,7),"bone2"),cube((-15,8,-8),(2,4,2),"gold"),cube((-18,8,-8),(2,4,2),"gold"),cube((-15,4,-8),(2,3,2),"gold")]
    # Replace hidden bars with unmistakable front-facing hanging chain links.
    # Two outer chains run the full vault height; a short pair suspends the core.
    bones[10]["cubes"] = []
    for side in (-1,1):
        for index,y in enumerate(range(8,47,4)):
            tilt=26 if index%2==0 else -26
            x=side*17-0.5
            bones[10]["cubes"].append(cube((x,y,-9),(1,3,2),"gold",(tilt,0,side*tilt)))
            bones[10]["cubes"].append(cube((x-1,y+1,-9),(3,1,2),"silver",(0,0,side*16)))
        for index,y in enumerate((36,32,28)):
            bones[10]["cubes"].append(cube((side*4-0.5,y,-10),(1,3,2),"gold",(26 if index%2==0 else -26,0,side*18)))
    if rank>=1:
        bones[2]["cubes"] += [cube((-10,43,1),(20,3,4),"silver")]
        bones[4]["cubes"] += [cube((-8,18,-5),(3,16,2),"silver"),cube((5,18,-5),(3,16,2),"silver")]
    if rank>=2:
        bones[2]["cubes"] += [cube((-11,42,0),(3,8,4),"bone2"),cube((8,42,0),(3,8,4),"bone2")]
        bones[4]["cubes"] += [cube((-9,29,-5),(18,3,3),"gold")]
    if rank>=3:
        bones[2]["cubes"] += [cube((-12,45,0),(24,4,4),"gold")]
        bones[3]["cubes"] += [cube((-6,44,-2),(12,3,4),"gold")]
    if evo=="spectral":
        bones[4]["cubes"] += [cube((-10,18,-6),(3,16,2),"glow"),cube((7,18,-6),(3,16,2),"glow")]
        bones[2]["cubes"] += [cube((-12,45,0),(24,3,4),"glow")]
    elif evo=="royal":
        bones[2]["cubes"] += [cube((-12,45,0),(24,5,5),"gold"),cube((-14,40,0),(3,9,4),"gold"),cube((11,40,0),(3,9,4),"gold")]
        bones[4]["cubes"] += [cube((-9,31,-6),(18,3,3),"gold")]
    elif evo=="corrupted":
        bones[5]["cubes"] += [cube((-5,22,-9),(4,10,3),"red"),cube((1,24,-9),(4,8,3),"red")]
        bones[2]["cubes"] += [cube((-12,38,0),(4,13,4),"red",(0,0,-15)),cube((8,38,0),(4,13,4),"red",(0,0,15))]
    # Build a taller ossuary vault with layered buttresses and visible chain links.
    bones[2]["cubes"] += [cube((-13,14,2),(3,34,4),"stone"),cube((10,14,2),(3,34,4),"stone"),
                          cube((-12,43,1),(24,3,5),"bone2"),cube((-9,48,0),(18,3,5),"stone"),
                          cube((-12,45,0),(4,10,3),"stone",(0,0,-18)),
                          cube((8,45,0),(4,10,3),"stone",(0,0,18)),
                          cube((-7,52,0),(14,2,4),"silver")]
    bones[4]["cubes"] += [cube((-8,29,-6),(2,6,3),"bone2",(0,0,-20)),
                          cube((6,29,-6),(2,6,3),"bone2",(0,0,20)),
                          cube((-9,24,-7),(2,5,3),"bone2",(0,0,-16)),
                          cube((7,24,-7),(2,5,3),"bone2",(0,0,16)),
                          cube((-8,19,-7),(2,5,3),"bone2",(0,0,-12)),
                          cube((6,19,-7),(2,5,3),"bone2",(0,0,12)),
                          cube((-6,15,-5),(2,4,3),"bone2",(0,0,-8)),
                          cube((4,15,-5),(2,4,3),"bone2",(0,0,8))]
    bones[5]["cubes"] += [cube((-1,21,-11),(2,2,2),"glow"),cube((-2,27,-10),(4,2,2),"silver")]
    # Extra masonry courses break up the gauntlets without turning the arms into single blocks.
    bones[6]["cubes"] += [cube((8,20,-7),(5,2,7),"stone"),cube((9,10,-8),(3,3,3),"bone2")]
    bones[7]["cubes"] += [cube((-13,20,-7),(5,2,7),"stone"),cube((-13,10,-8),(3,3,3),"bone2")]
    return reshape(apply_bone_archer_palette("colossus",bones),1.06,1.26,1.0)
ENTITIES={"skeletal_thrall":warden,"crypt_stalker":hunter,"crypt_guardian":colossus}
RANKS=["default","elite","champion","legendary"]
EVOS=["standard","spectral_ascendant","royal_ascendant","corrupted_ascendant","spectral_exalted","royal_exalted","corrupted_exalted"]
def main():
    for entity,build in ENTITIES.items():
        geos=[]
        for rank,name in enumerate(RANKS):
            variant= "base" if name=="default" else name
            bones=build(rank,"standard")
            bounds={"skeletal_thrall":(4.8,7.0,1.25),"crypt_stalker":(5.2,5.8,0.95),"crypt_guardian":(6.2,8.8,1.55)}[entity]
            geos.append(doc(entity,variant,bones,bounds))
        for evo in EVOS:
            style="standard" if evo=="standard" else evo.split("_")[0]
            rank=0 if evo=="standard" or evo.endswith("ascendant") else 3
            bounds={"skeletal_thrall":(4.8,7.0,1.25),"crypt_stalker":(5.2,5.8,0.95),"crypt_guardian":(6.2,8.8,1.55)}[entity]
            geos.append(doc(entity,"evolution_"+evo,build(rank,style),bounds))
        (MODELS/f"{entity}_approved.geo.json").write_text(json.dumps({"format_version":"1.12.0","minecraft:geometry":geos},indent=2)+"\n")
    # Approved full-body rigs now own every rank and evolution geometry for
    # these three entities. Remove legacy files that publish the same geometry
    # identifiers with older skeletons; duplicate identifiers make Bedrock
    # resolve the wrong rig and leave the new animation tracks inert.
    for entity in ("skeletal_thrall","crypt_stalker","crypt_guardian"):
        for form in ("elite","champion","legendary","evolution"):
            legacy=MODELS/f"{entity}_{form}.geo.json"
            if legacy.exists():
                legacy.unlink()

    data=json.loads(ANIM.read_text()); animations=data.setdefault("animations",{})
    specs={
    "skeletal_thrall":{
      "idle":{"loop":True,"bones":{
        "root":{"position":[0,"math.sin(query.anim_time * 2) * 0.06",0]},
        "torso":{"position":[0,"math.sin(query.anim_time * 2) * 0.18",0],"rotation":[0,"math.sin(query.anim_time * 1.3) * 1.1",0]},
        "skull":{"rotation":["math.sin(query.anim_time * 1.1) * 1.2","math.sin(query.anim_time * 0.8) * 2.4",0]},
        "helmet_crest":{"rotation":[0,0,"math.sin(query.anim_time * 1.5) * 1.2"]},
        "back_cloth":{"rotation":[2,0,"math.sin(query.anim_time * 1.8) * 2.2"]},
        "coffin_pauldron":{"rotation":[0,0,"math.sin(query.anim_time * 1.4) * 1.0"]},
        "wrapped_shoulder":{"rotation":[0,0,"math.sin(query.anim_time * 1.6) * 1.2"]},
        "cleaver":{"rotation":[0,0,"math.sin(query.anim_time * 1.5) * 2.0"]}}},
      "move":{"loop":True,"bones":{
        "arm_left":"move":{"loop":True,"bones":{
        "root":{"position":[0,"math.sin(query.anim_time * 1.8) * 0.04",0]},
        "arm_left":{"rotation":["math.sin(query.anim_time * 9) * 22",0,0]},
        "arm_right":{"rotation":["math.sin(query.anim_time * 9 + 3.14) * 30",0,0]},
        "leg_left":{"rotation":["math.sin(query.anim_time * 9) * 27",0,0]},
        "leg_right":{"rotation":["math.sin(query.anim_time * 9 + 3.14) * 27",0,0]},
        "torso":{"position":[0,"math.abs(math.sin(query.anim_time * 9)) * 0.32",0],"rotation":[0,0,"math.sin(query.anim_time * 9) * 2.5"]},
        "back_cloth":{"rotation":[8,0,"math.sin(query.anim_time * 9) * 7"]},
        "cleaver":{"rotation":[0,0,"-8 + math.sin(query.anim_time * 9 + 3.14) * 8"]}}},
      "attack":{"loop":False,"animation_length":0.72,"bones":{
        "torso":"attack":{"loop":False,"animation_length":0.72,"bones":{
        "root":{"position":[0,"math.sin(query.anim_time * 1.8) * 0.04",0]},
        "torso":{"rotation":{"0":[0,0,0],"0.18":[-12,0,-5],"0.36":[18,0,8],"0.52":[-8,0,0],"0.72":[0,0,0]}},
        "arm_right":{"rotation":{"0":[0,0,0],"0.18":[-38,0,-12],"0.36":[-112,0,-8],"0.52":[18,0,5],"0.72":[0,0,0]}},
        "cleaver":{"rotation":{"0":[0,0,0],"0.18":[0,0,-18],"0.36":[0,0,42],"0.52":[0,0,-12],"0.72":[0,0,0]}},
        "skull":{"rotation":{"0":[0,0,0],"0.36":[-8,0,0],"0.72":[0,0,0]}},
        "back_cloth":{"rotation":{"0":[0,0,0],"0.36":[0,0,12],"0.72":[0,0,0]}}}},
      "hurt":{"loop":False,"animation_length":0.34,"bones":{
        "torso":"hurt":{"loop":False,"animation_length":0.34,"bones":{
        "root":{"position":[0,"math.sin(query.anim_time * 1.8) * 0.04",0]},
        "torso":{"rotation":{"0":[0,0,0],"0.08":[14,0,8],"0.2":[-5,0,-3],"0.34":[0,0,0]}},
        "skull":{"rotation":{"0":[0,0,0],"0.08":[8,0,14],"0.2":[-4,0,-5],"0.34":[0,0,0]}},
        "arm_left":{"rotation":{"0":[0,0,0],"0.08":[-16,0,8],"0.34":[0,0,0]}},
        "arm_right":{"rotation":{"0":[0,0,0],"0.08":[12,0,-8],"0.34":[0,0,0]}}}}
    },
    "crypt_stalker":{
      "idle":{"loop":True,"bones":{
        "root":{"position":[0,"math.sin(query.anim_time * 2.4) * 0.08",0]},
        "thorax":{"position":[0,"math.sin(query.anim_time * 2.4) * 0.28",0],"rotation":[0,"math.sin(query.anim_time * 1.2) * 1.8",0]},
        "abdomen":{"rotation":[0,"math.sin(query.anim_time * 1.3) * 3.2",0]},
        "skull":{"rotation":["math.sin(query.anim_time * 1.7) * 2.5","math.sin(query.anim_time * 1.1) * 3.5",0]},
        "soul_sensors":{"scale":[1,"1 + math.sin(query.anim_time * 3) * 0.08",1]},
        "dorsal_crown":{"rotation":[0,0,"math.sin(query.anim_time * 1.8) * 2.0"]}}},
      "move":{"loop":True,"bones":{
        "leg_front_l":"move":{"loop":True,"bones":{
        "root":{"position":[0,"math.sin(query.anim_time * 1.8) * 0.05",0]},
        "leg_front_l":{"rotation":["math.sin(query.anim_time * 12) * 34",0,18]},
        "leg_front_r":{"rotation":["math.sin(query.anim_time * 12 + 3.14) * 34",0,-18]},
        "leg_mid_l":{"rotation":["math.sin(query.anim_time * 12 + 3.14) * 24",0,12]},
        "leg_mid_r":{"rotation":["math.sin(query.anim_time * 12) * 24",0,-12]},
        "leg_rear_l":{"rotation":["math.sin(query.anim_time * 12) * 38",0,18]},
        "leg_rear_r":{"rotation":["math.sin(query.anim_time * 12 + 3.14) * 38",0,-18]},
        "thorax":{"position":[0,"math.abs(math.sin(query.anim_time * 12)) * 0.42",0],"rotation":[0,0,"math.sin(query.anim_time * 12) * 3"]},
        "abdomen":{"rotation":[0,"math.sin(query.anim_time * 12 + 1.2) * 5",0]},
        "dorsal_crown":{"rotation":[0,0,"math.sin(query.anim_time * 12) * 3"]}}},
      "attack":{"loop":False,"animation_length":0.52,"bones":{
        "thorax":"attack":{"loop":False,"animation_length":0.52,"bones":{
        "root":{"position":[0,"math.sin(query.anim_time * 1.8) * 0.05",0]},
        "thorax":{"rotation":{"0":[0,0,0],"0.16":[-8,0,0],"0.3":[24,0,0],"0.52":[0,0,0]}},
        "skull":{"rotation":{"0":[0,0,0],"0.16":[-10,0,0],"0.3":[32,0,0],"0.52":[0,0,0]}},
        "abdomen":{"rotation":{"0":[0,0,0],"0.3":[-12,0,0],"0.52":[0,0,0]}},
        "leg_front_l":{"rotation":{"0":[0,0,18],"0.16":[-24,0,18],"0.3":[-48,0,18],"0.52":[0,0,18]}},
        "leg_front_r":{"rotation":{"0":[0,0,-18],"0.16":[-24,0,-18],"0.3":[-48,0,-18],"0.52":[0,0,-18]}}}},
      "hurt":{"loop":False,"animation_length":0.3,"bones":{
        "thorax":"hurt":{"loop":False,"animation_length":0.3,"bones":{
        "root":{"position":[0,"math.sin(query.anim_time * 1.8) * 0.05",0]},
        "thorax":{"rotation":{"0":[0,0,0],"0.07":[0,0,15],"0.18":[0,0,-8],"0.3":[0,0,0]}},
        "abdomen":{"rotation":{"0":[0,0,0],"0.07":[0,0,-12],"0.3":[0,0,0]}},
        "skull":{"rotation":{"0":[0,0,0],"0.07":[12,0,0],"0.3":[0,0,0]}},
        "dorsal_crown":{"rotation":{"0":[0,0,0],"0.07":[0,0,-10],"0.3":[0,0,0]}}}}
    },
    "crypt_guardian":{
      "idle":{"loop":True,"bones":{
        "root":{"position":[0,"math.sin(query.anim_time * 1.4) * 0.08",0]},
        "spine":{"position":[0,"math.sin(query.anim_time * 1.4) * 0.22",0],"rotation":[0,"math.sin(query.anim_time * 0.8) * 1.1",0]},
        "ossuary_arch":{"rotation":[0,0,"math.sin(query.anim_time * 0.9) * 1.0"]},
        "soul_core":{"scale":["1 + math.sin(query.anim_time * 2) * 0.08","1 + math.sin(query.anim_time * 2) * 0.08",1]},
        "chains":{"rotation":[0,0,"math.sin(query.anim_time * 1.4) * 2.5"]},
        "skull":{"rotation":["math.sin(query.anim_time * 0.8) * 1.5","math.sin(query.anim_time * 0.6) * 1.8",0]}}},
      "move":{"loop":True,"bones":{
        "root":{"position":[0,"math.sin(query.anim_time * 1.5) * 0.06",0]},
        "arm_l":{"rotation":["math.sin(query.anim_time * 5.5) * 12",0,0]},
        "arm_r":{"rotation":["math.sin(query.anim_time * 5.5 + 3.14) * 12",0,0]},
        "leg_l":{"rotation":["math.sin(query.anim_time * 5.5) * 18",0,0]},
        "leg_r":{"rotation":["math.sin(query.anim_time * 5.5 + 3.14) * 18",0,0]},
        "spine":{"position":[0,"math.abs(math.sin(query.anim_time * 5.5)) * 0.2",0],"rotation":[0,0,"math.sin(query.anim_time * 5.5) * 1.5"]},
        "chains":{"rotation":[0,0,"math.sin(query.anim_time * 5.5) * 4"]},
        "ossuary_arch":{"rotation":[0,0,"math.sin(query.anim_time * 5.5) * 1.2"]}}},
      "attack":{"loop":False,"animation_length":0.9,"bones":{
        "root":{"position":{"0":[0,0,0],"0.5":[0,-0.08,0],"0.9":[0,0,0]}},
        "spine":{"rotation":{"0":[0,0,0],"0.22":[-8,0,0],"0.5":[20,0,0],"0.72":[-6,0,0],"0.9":[0,0,0]}},
        "arm_l":{"rotation":{"0":[0,0,0],"0.22":[-24,0,-8],"0.5":[-96,0,-18],"0.72":[18,0,4],"0.9":[0,0,0]}},
        "arm_r":{"rotation":{"0":[0,0,0],"0.22":[-24,0,8],"0.5":[-96,0,18],"0.72":[18,0,-4],"0.9":[0,0,0]}},
        "skull":{"rotation":{"0":[0,0,0],"0.5":[-18,0,0],"0.9":[0,0,0]}},
        "chains":{"rotation":{"0":[0,0,0],"0.5":[0,0,12],"0.9":[0,0,0]}}}},
      "hurt":{"loop":False,"animation_length":0.4,"bones":{
        "root":{"position":{"0":[0,0,0],"0.08":[0,-0.06,0],"0.4":[0,0,0]}},
        "spine":{"rotation":{"0":[0,0,0],"0.08":[0,0,10],"0.22":[0,0,-5],"0.4":[0,0,0]}},
        "skull":{"rotation":{"0":[0,0,0],"0.08":[10,0,0],"0.4":[0,0,0]}},
        "chains":{"rotation":{"0":[0,0,0],"0.08":[0,0,-12],"0.4":[0,0,0]}},
        "soul_core":{"scale":{"0":[1,1,1],"0.08":[0.8,0.8,1],"0.22":[1.1,1.1,1],"0.4":[1,1,1]}}}}
    }}
    for entity,acts in specs.items():
        for action,spec in acts.items():
            name=f"animation.gravebound.{entity}.{action}"
            if entity in ("crypt_stalker","crypt_guardian") and action in ("attack","hurt"):
                bones={k:v for k,v in spec.items() if k not in ("loop","animation_length")}
            else:bones=spec.get("bones",{})
            entry={"loop":spec.get("loop",False)}
            if "animation_length" in spec:entry["animation_length"]=spec["animation_length"]
            entry["bones"]=bones
            animations[name]=entry
    ANIM.write_text(json.dumps(data,indent=2)+"\n")
    # Wire all tier and evolution selectors to the new, explicit geometry identifiers.
    for entity in ENTITIES:
        p=ROOT/f"src/RP/entity/{entity}.entity.json"
        client=json.loads(p.read_text()); desc=client["minecraft:client_entity"]["description"]
        desc["geometry"]["default"]=f"geometry.gravebound.{entity}_base"
        for rank in ("elite","champion","legendary"):
            desc["geometry"][rank]=f"geometry.gravebound.{entity}_{rank}"
        for key in list(desc["geometry"]):
            if key.startswith(("champion_","legendary_")):
                desc["geometry"][key]=f"geometry.gravebound.{entity}_"+("champion" if key.startswith("champion_") else "legendary")
        for evo in EVOS:
            desc["geometry"]["evolution_"+evo]=f"geometry.gravebound.{entity}_evolution_{evo}"
        # These three evolution meshes are complete replacement bodies, not legacy overlays.
        # Hide the rank body while an evolution is active and hide evolution slot 0 otherwise.
        desc["textures"]["invisible"]="textures/entity/bone_archer_forms/invisible"
        desc["render_controllers"]=["controller.render.gravebound_full_body_base","controller.render.gravebound_full_body_evolution"]
        p.write_text(json.dumps(client,indent=2)+"\n")
if __name__=="__main__":main()

