#!/usr/bin/env python3
"""Prepare v2.42.30: Crypt Guardian faction materials and rank-gated ward effects."""
from __future__ import annotations

import colorsys
import json
from pathlib import Path
from PIL import Image

VERSION = [2, 42, 30]
TEXTURE_DIR = Path("textures/entity/crypt_guardian_forms")

PALETTES = {
    "standard": {"metal": (67, 72, 76), "highlight": (111, 113, 109), "bronze": (111, 88, 60), "soul": (126, 78, 165)},
    "elite": {"metal": (62, 68, 73), "highlight": (125, 126, 119), "bronze": (124, 100, 67), "soul": (124, 79, 161)},
    "champion": {"metal": (61, 66, 73), "highlight": (132, 128, 119), "bronze": (132, 105, 70), "soul": (145, 91, 188)},
    "legendary": {"metal": (56, 59, 69), "highlight": (143, 132, 120), "bronze": (148, 117, 76), "soul": (166, 112, 207)},
    "spectral": {"metal": (53, 57, 70), "highlight": (113, 113, 125), "bronze": (94, 78, 77), "soul": (151, 106, 198)},
    "royal": {"metal": (62, 63, 67), "highlight": (133, 124, 108), "bronze": (151, 121, 79), "soul": (137, 88, 177)},
    "corrupted": {"metal": (43, 42, 51), "highlight": (104, 91, 105), "bronze": (91, 68, 58), "soul": (137, 70, 170)},
}

def read(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))

def write(path: Path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")

def shade(base, value: float, lift: float = 0.0):
    factor = max(0.28, min(1.18, 0.34 + value * 0.84 + lift))
    return tuple(max(0, min(255, int(channel * factor))) for channel in base)

def recolor_texture(source: Path, target: Path, style: str):
    palette = PALETTES[style]
    with Image.open(source) as original:
        image = original.convert("RGBA")
    if image.size != (256, 256):
        raise ValueError(f"{source}: expected 256x256 atlas, found {image.size}")
    pixels = []
    for red, green, blue, alpha in image.getdata():
        if alpha == 0:
            pixels.append((red, green, blue, alpha))
            continue
        hue, saturation, value = colorsys.rgb_to_hsv(red / 255, green / 255, blue / 255)
        if saturation < 0.20:
            mapped = shade(palette["metal"], value)
            if value > 0.72:
                mapped = tuple(int(mapped[i] * 0.72 + palette["highlight"][i] * 0.28) for i in range(3))
        elif 0.035 <= hue <= 0.19:
            mapped = shade(palette["bronze"], value)
        elif 0.39 <= hue <= 0.67 or 0.70 <= hue <= 0.91:
            mapped = shade(palette["soul"], value)
        else:
            mapped = shade(palette["metal"], value)
        pixels.append((*mapped, alpha))
    image.putdata(pixels)
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, format="PNG", optimize=True)

def prepare_textures(rp: Path):
    source_dir = rp / "textures" / "entity" / "remodel_low_tier"
    output = rp / TEXTURE_DIR
    mappings = {
        "crypt_guardian_standard.png": ("crypt_guardian_standard.png", "standard"),
        "crypt_guardian_elite.png": ("crypt_guardian_standard.png", "elite"),
        "crypt_guardian_champion.png": ("crypt_guardian_standard.png", "champion"),
        "crypt_guardian_legendary.png": ("crypt_guardian_standard.png", "legendary"),
        "crypt_guardian_spectral.png": ("crypt_guardian_spectral.png", "spectral"),
        "crypt_guardian_royal.png": ("crypt_guardian_royal.png", "royal"),
        "crypt_guardian_corrupted.png": ("crypt_guardian_corrupted.png", "corrupted"),
    }
    for target_name, (source_name, style) in mappings.items():
        source = source_dir / source_name
        if not source.is_file():
            raise FileNotFoundError(f"Crypt Guardian source atlas missing: {source}")
        recolor_texture(source, output / target_name, style)
    # These original atlas paths are no longer referenced by the Crypt Guardian client entity.
    # Keep the generated 256x256 rank/evolution variants as the only shipped Guardian atlases.
    for old_name in ("crypt_guardian_standard.png", "crypt_guardian_spectral.png", "crypt_guardian_royal.png", "crypt_guardian_corrupted.png"):
        (source_dir / old_name).unlink(missing_ok=True)
    # Remove older unreferenced atlases superseded by the active rank/evolution mapping.
    obsolete = (
        rp / "textures" / "entity" / "crypt_guardian.png",
        rp / "textures" / "entity" / "variants" / "crypt_guardian_elite.png",
        rp / "textures" / "entity" / "variants" / "crypt_guardian_champion.png",
        rp / "textures" / "entity" / "variants" / "crypt_guardian_legendary.png",
    )
    for path in obsolete:
        path.unlink(missing_ok=True)

def prepare_geometry(rp: Path):
    path = rp / "models" / "entity" / "crypt_guardian_approved.geo.json"
    data = read(path)
    geometries = data.get("minecraft:geometry", [])
    expected = {
        "geometry.gravebound.crypt_guardian_base",
        "geometry.gravebound.crypt_guardian_elite",
        "geometry.gravebound.crypt_guardian_champion",
        "geometry.gravebound.crypt_guardian_legendary",
        "geometry.gravebound.crypt_guardian_evolution_standard",
        "geometry.gravebound.crypt_guardian_evolution_spectral_ascendant",
        "geometry.gravebound.crypt_guardian_evolution_royal_ascendant",
        "geometry.gravebound.crypt_guardian_evolution_corrupted_ascendant",
        "geometry.gravebound.crypt_guardian_evolution_spectral_exalted",
        "geometry.gravebound.crypt_guardian_evolution_royal_exalted",
        "geometry.gravebound.crypt_guardian_evolution_corrupted_exalted",
    }
    actual = {g.get("description", {}).get("identifier") for g in geometries}
    if actual != expected:
        raise ValueError(f"Crypt Guardian geometry set mismatch; missing={sorted(expected-actual)}, extra={sorted(actual-expected)}")
    for geometry in geometries:
        core = next((bone for bone in geometry.get("bones", []) if bone.get("name") == "soul_core"), None)
        if core is None:
            raise ValueError(f"{geometry['description']['identifier']}: soul_core bone missing")
        core.setdefault("locators", {})["crypt_guardian_core"] = [0, 0, 0]
    write(path, data)

def particle_effect(identifier: str, texture: str, tint, count: int, radius: float, size: float, lifetime: float, speed: float):
    return {
        "format_version": "1.10.0",
        "particle_effect": {
            "description": {
                "identifier": identifier,
                "basic_render_parameters": {"material": "particles_alpha", "texture": texture}
            },
            "components": {
                "minecraft:emitter_rate_instant": {"num_particles": count},
                "minecraft:emitter_lifetime_once": {"active_time": 0.05},
                "minecraft:emitter_shape_sphere": {"offset": [0, 0, 0], "direction": "outwards", "radius": radius},
                "minecraft:particle_initial_speed": speed,
                "minecraft:particle_initial_spin": {
                    "rotation": "Math.random(0,360)",
                    "rotation_rate": "Math.random(-65,65)"
                },
                "minecraft:particle_lifetime_expression": {"max_lifetime": lifetime},
                "minecraft:particle_motion_dynamic": {
                    "linear_acceleration": [0, 0.08, 0],
                    "linear_drag_coefficient": 0.14
                },
                "minecraft:particle_appearance_billboard": {
                    "size": [size, size],
                    "facing_camera_mode": "lookat_xyz",
                    "uv": {"texture_width": 128, "texture_height": 128, "uv": [0, 0], "uv_size": [128, 128]}
                },
                "minecraft:particle_appearance_lighting": {},
                "minecraft:particle_appearance_tinting": {"color": [str(tint[0]), str(tint[1]), str(tint[2]), tint[3]]}
            }
        }
    }

def prepare_particles(rp: Path):
    particles = rp / "particles"
    write(particles / "crypt_guardian_champion_ward.particle.json",
          particle_effect("gravebound:crypt_guardian_champion_ward", "textures/particle/soul_mote",
                          (0.62, 0.42, 0.82, 0.92), 2, 0.13, 0.19, 0.95, 0.09))
    write(particles / "crypt_guardian_legendary_ward.particle.json",
          particle_effect("gravebound:crypt_guardian_legendary_ward", "textures/particle/wraith_flame",
                          (0.76, 0.57, 0.96, 0.96), 3, 0.18, 0.25, 1.1, 0.13))

def prepare_client_entity(rp: Path):
    path = rp / "entity" / "crypt_guardian.entity.json"
    data = read(path)
    description = data["minecraft:client_entity"]["description"]
    root = "textures/entity/crypt_guardian_forms/"
    description["textures"].update({
        "default": root + "crypt_guardian_standard",
        "elite": root + "crypt_guardian_elite",
        "champion": root + "crypt_guardian_champion",
        "legendary": root + "crypt_guardian_legendary",
        "evolution_standard": root + "crypt_guardian_standard",
        "evolution_spectral": root + "crypt_guardian_spectral",
        "evolution_royal": root + "crypt_guardian_royal",
        "evolution_corrupted": root + "crypt_guardian_corrupted",
    })
    description.setdefault("animations", {}).update({
        "champion_aura": "animation.gravebound.crypt_guardian.champion_aura",
        "legendary_aura": "animation.gravebound.crypt_guardian.legendary_aura",
    })
    animate = description.setdefault("scripts", {}).setdefault("animate", [])
    animate[:] = [entry for entry in animate if not (isinstance(entry, dict) and ("champion_aura" in entry or "legendary_aura" in entry))]
    animate.extend((
        {"champion_aura": "query.property('gravebound:champion_ward')"},
        {"legendary_aura": "query.property('gravebound:legendary_ward')"},
    ))
    write(path, data)

def prepare_animations(rp: Path):
    path = rp / "animations" / "gravebound.animation.json"
    data = read(path)
    animations = data.setdefault("animations", {})
    animations["animation.gravebound.crypt_guardian.champion_aura"] = {
        "loop": True, "animation_length": 1.2, "bones": {},
        "particle_effects": {
            "0.0": {"effect": "crypt_guardian_champion_ward", "locator": "crypt_guardian_core"},
            "0.6": {"effect": "crypt_guardian_champion_ward", "locator": "crypt_guardian_core"},
        }
    }
    animations["animation.gravebound.crypt_guardian.legendary_aura"] = {
        "loop": True, "animation_length": 1.2, "bones": {},
        "particle_effects": {
            "0.0": {"effect": "crypt_guardian_legendary_ward", "locator": "crypt_guardian_core"},
            "0.6": {"effect": "crypt_guardian_legendary_ward", "locator": "crypt_guardian_core"},
        }
    }
    write(path, data)

def prepare_rank_properties(bp: Path, rp: Path):
    path = bp / "entities" / "crypt_guardian.json"
    data = read(path)
    entity = data["minecraft:entity"]
    properties = entity["description"].setdefault("properties", {})
    properties.update({
        "gravebound:champion_ward": {"type": "bool", "default": False, "client_sync": True},
        "gravebound:legendary_ward": {"type": "bool", "default": False, "client_sync": True},
    })
    event_values = {
        "gravebound:set_elite": (False, False),
        "gravebound:set_champion": (True, False),
        "gravebound:set_legendary": (False, True),
        "gravebound:appearance_champion_bastion": (True, False),
        "gravebound:appearance_legendary_bastion": (False, True),
        "gravebound:appearance_champion_grave_sentinel": (True, False),
        "gravebound:appearance_legendary_grave_sentinel": (False, True),
    }
    events = entity.get("events", {})
    for name, (champion, legendary) in event_values.items():
        if name not in events:
            raise ValueError(f"Crypt Guardian rank event missing: {name}")
        events[name].setdefault("set_property", {}).update({
            "gravebound:champion_ward": champion,
            "gravebound:legendary_ward": legendary,
        })
    write(path, data)

    # Grave Knight was added in the previous batch and shares this package gate.
    # Its rank aura gates use the same synchronized-property approach as Crypt Guardian.
    knight_path = bp / "entities" / "grave_knight.json"
    knight_data = read(knight_path)
    knight_entity = knight_data["minecraft:entity"]
    knight_properties = knight_entity["description"].setdefault("properties", {})
    knight_properties.update({
        "gravebound:champion_ward": {"type": "bool", "default": False, "client_sync": True},
        "gravebound:legendary_ward": {"type": "bool", "default": False, "client_sync": True},
    })
    knight_events = {
        "gravebound:set_elite": (False, False),
        "gravebound:set_champion": (True, False),
        "gravebound:set_legendary": (False, True),
        "gravebound:appearance_champion_ravager": (True, False),
        "gravebound:appearance_legendary_ravager": (False, True),
        "gravebound:appearance_champion_oathbreaker": (True, False),
        "gravebound:appearance_legendary_oathbreaker": (False, True),
    }
    for event_name, (champion, legendary) in knight_events.items():
        if event_name not in knight_entity.get("events", {}):
            raise ValueError(f"Grave Knight rank event missing: {event_name}")
        knight_entity["events"][event_name].setdefault("set_property", {}).update({
            "gravebound:champion_ward": champion,
            "gravebound:legendary_ward": legendary,
        })
    write(knight_path, knight_data)

    knight_client_path = rp / "entity" / "grave_knight.entity.json"
    knight_client = read(knight_client_path)
    knight_description = knight_client["minecraft:client_entity"]["description"]
    knight_animate = knight_description.setdefault("scripts", {}).setdefault("animate", [])
    knight_animate[:] = [
        entry for entry in knight_animate
        if not (isinstance(entry, dict) and ("champion_aura" in entry or "legendary_aura" in entry))
    ]
    knight_animate.extend((
        {"champion_aura": "query.property('gravebound:champion_ward')"},
        {"legendary_aura": "query.property('gravebound:legendary_ward')"},
    ))
    write(knight_client_path, knight_client)

def prepare_behavior(root: Path):
    bp = root / "src" / "BP"
    path = bp / "scripts" / "main.js"
    source = path.read_text(encoding="utf-8")
    function_anchor = "function ascendedSpeciesPulse"
    function_start = source.find(function_anchor)
    guardian_start = source.find('}else if(id==="crypt_guardian"){', function_start)
    death_knight_start = source.find('}else if(id==="death_knight"){', guardian_start)
    if function_start < 0 or guardian_start < 0 or death_knight_start < 0:
        raise ValueError("Crypt Guardian ascended pulse section not found")
    guardian_section = source[guardian_start:death_knight_start]
    old_particle = 'particle(dim,"bone_shard",{x:pos.x,y:pos.y+1,z:pos.z});'
    new_particle = 'particle(dim,legendary?"void_rift":"soul_mote",{x:pos.x,y:pos.y+1.3,z:pos.z});'
    if old_particle in guardian_section:
        guardian_section = guardian_section.replace(old_particle, new_particle, 1)
    elif new_particle not in guardian_section:
        raise ValueError("Crypt Guardian bone-shard pulse anchor changed unexpectedly")
    source = source[:guardian_start] + guardian_section + source[death_knight_start:]
    old_banner = "Rise of the Necromancer v2.42.28 initialized."
    new_banner = "Rise of the Necromancer v2.42.30 initialized."
    if old_banner in source:
        source = source.replace(old_banner, new_banner, 1)
    elif new_banner not in source:
        raise ValueError("Expected v2.42.28 startup banner before v2.42.30 preparation")
    path.write_text(source, encoding="utf-8")

def prepare_manifests(root: Path):
    bp = root / "src" / "BP"
    rp = root / "src" / "RP"
    manifests = {}
    for pack in (bp, rp):
        path = pack / "manifest.json"
        data = read(path)
        data["header"]["version"] = VERSION
        for module in data.get("modules", []):
            if "version" in module:
                module["version"] = VERSION
        write(path, data)
        manifests[pack] = data
    behavior, resource = manifests[bp], manifests[rp]
    matches = 0
    for dependency in behavior.get("dependencies", []):
        if dependency.get("uuid") == resource["header"]["uuid"]:
            dependency["version"] = VERSION
            matches += 1
    if matches != 1:
        raise ValueError(f"Expected exactly one BP dependency on RP UUID; found {matches}")
    write(bp / "manifest.json", behavior)

def apply(root: Path):
    rp = root / "src" / "RP"
    prepare_textures(rp)
    prepare_geometry(rp)
    prepare_particles(rp)
    prepare_client_entity(rp)
    prepare_animations(rp)
    prepare_rank_properties(root / "src" / "BP", rp)
    prepare_behavior(root)
    gate_path = root / "tools" / "release_gate.py"
    gate_text = gate_path.read_text(encoding="utf-8")
    query_anchor = '    "modified_move_speed": "entity",'
    if '"property": "entity"' not in gate_text:
        if query_anchor not in gate_text:
            raise ValueError("Release-gate Molang property-query anchor not found")
        gate_text = gate_text.replace(query_anchor, query_anchor + '\n    "property": "entity",', 1)
        gate_path.write_text(gate_text, encoding="utf-8")
    prepare_manifests(root)
    # Keep version assertions synchronized with the prepared source.
    for test in (root / "tests").glob("*.py"):
        text = test.read_text(encoding="utf-8")
        updated = text.replace("[2,42,28]", "[2,42,30]")
        updated = updated.replace("(2, 42, 28)", "(2, 42, 30)")
        updated = updated.replace("Rise of the Necromancer v2.42.28 initialized.", "Rise of the Necromancer v2.42.30 initialized.")
        if updated != text:
            test.write_text(updated, encoding="utf-8")
    return {"version": VERSION, "rank_textures": 4, "evolution_textures": 3,
            "geometry_locators": 11, "rank_auras": ["Champion", "Legendary"],
            "standard_elite_aura": False}
if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    args = parser.parse_args()
    print("Prepared v2.42.30:", apply(args.root))
