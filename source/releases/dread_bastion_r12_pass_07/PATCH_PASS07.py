#!/usr/bin/env python3
"""Apply the Dread Bastion R12 Pass 07 presentation patch to an extracted Pass 05 source tree."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BP, RP = ROOT / "Behavior_Pack", ROOT / "Resource_Pack"

def read(p): return json.loads(p.read_text())
def write(p, d): p.write_text(json.dumps(d, indent=2) + "\\n")

# Tower shield: retain all original cubes and UVs; scale about the lowest edge.
p = RP / "models/entity/dread_bastion/dread_bastion_bulwark_shield.geo.json"
d = read(p); g = d["minecraft:geometry"][0]; mesh = g["bones"][0]
for c in mesh["cubes"]:
    ox, oy, oz = c["origin"]; wx, wy, wz = c["size"]
    c["origin"] = [round(-7.55 + (ox + 7.55) * 1.18, 6),
                   round(1.89 + (oy - 1.89) * 2.45, 6), oz]
    c["size"] = [round(wx * 1.18, 6), round(wy * 2.45, 6), wz]
    if "pivot" in c:
        px, py, pz = c["pivot"]
        c["pivot"] = [round(-7.55 + (px + 7.55) * 1.18, 6),
                      round(1.89 + (py - 1.89) * 2.45, 6), pz]
g["description"]["visible_bounds_width"] = 2.85
g["description"]["visible_bounds_height"] = 3.8
g["description"]["visible_bounds_offset"] = [0, 1.85, 0]
write(p, d)

# Decisive single plant, then a motionless planted hold.
p = RP / "animations/dread_bastion_presentation.animation.json"
a = read(p)["animations"]
a["animation.dread_bastion.maul_plant"] = {
 "animation_length": 0.72, "loop": False, "bones": {"rightItem": {
  "rotation": {"0.0":[0,0,166],"0.18":[0,0,171],"0.36":[0,0,176],"0.54":[0,0,179],"0.72":[0,0,180]},
  "position": {"0.0":[0,-0.72,0],"0.18":[0,-0.82,0],"0.36":[0,-0.94,0],"0.54":[0,-1.01,0],"0.72":[0,-1.03,0]}
 }}
}
a["animation.dread_bastion.idle_bastion_planted"] = {
 "animation_length": 2.0, "loop": True,
 "bones": {"rightItem": {"rotation":[0,0,180], "position":[0,-1.03,0]}}
}
write(p, {"format_version":"1.8.0", "animations":a})

# Visible but bounded full-body surface veil.
p = RP / "particles/bastion_ward_veil.particle.json"
d = read(p); c = d["particle_effect"]["components"]
c.pop("minecraft:emitter_lifetime_once", None); c.pop("minecraft:emitter_rate_instant", None)
c["minecraft:emitter_lifetime_loop"] = {"active_time":1.28,"sleep_time":0.0}
c["minecraft:emitter_rate_steady"] = {"spawn_rate":22,"max_particles":36}
c["minecraft:emitter_shape_entity_aabb"] = {"surface_only":True,"direction":"outwards"}
c["minecraft:particle_lifetime_expression"] = {"max_lifetime":1.35}
c["minecraft:particle_initial_speed"] = 0.006
c["minecraft:particle_motion_dynamic"] = {"linear_acceleration":[0,0.001,0],"linear_drag_coefficient":1.35}
c["minecraft:particle_appearance_billboard"]["size"] = [
 "0.052 + variable.particle_random_1*0.026",
 "0.052 + variable.particle_random_1*0.026"]
c["minecraft:particle_appearance_tinting"]["color"]["gradient"] = {
 "0.0":[0.35,0.78,0.68,0.0],"0.12":[0.42,0.88,0.77,0.38],
 "0.72":[0.35,0.78,0.68,0.28],"1.0":[0.35,0.78,0.68,0.0]}
write(p, d)

# Modestly strengthen the shield sigil pulse.
p = RP / "particles/bastion_shield_pulse.particle.json"
d = read(p); c = d["particle_effect"]["components"]
c["minecraft:particle_appearance_billboard"]["size"] = [0.09,0.12]
c["minecraft:particle_appearance_tinting"]["color"]["gradient"]["0.18"] = [0.4,0.88,0.78,0.46]
write(p, d)

# Synchronize pack versions and BP dependency.
for p in (BP/"manifest.json", RP/"manifest.json"):
    d = read(p); d["header"]["version"] = [1,0,5]
    for m in d["modules"]: m["version"] = [1,0,5]
    if p == BP/"manifest.json": d["dependencies"][0]["version"] = [1,0,5]
    write(p, d)

print("Pass 07 patch applied. Run the release validator and package builder before distribution.")
