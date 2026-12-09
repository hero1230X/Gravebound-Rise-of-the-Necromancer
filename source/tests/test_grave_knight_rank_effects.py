import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RP = ROOT / "src" / "RP"
MODELS = RP / "models" / "entity"

class GraveKnightRankEffectTests(unittest.TestCase):
    def test_rank_and_doctrine_meshes_are_distinct_and_populated(self):
        names = [
            "grave_knight.geo.json", "grave_knight_elite.geo.json",
            "grave_knight_champion.geo.json", "grave_knight_legendary.geo.json",
            "grave_knight_champion_ravager.geo.json", "grave_knight_legendary_ravager.geo.json",
            "grave_knight_champion_oathbreaker.geo.json", "grave_knight_legendary_oathbreaker.geo.json",
        ]
        signatures = set()
        for name in names:
            data = json.loads((MODELS / name).read_text())
            geometry = data["minecraft:geometry"][0]
            cubes = sum(len(b.get("cubes", [])) for b in geometry["bones"])
            self.assertGreaterEqual(cubes, 70, name)
            signatures.add(tuple((b["name"], len(b.get("cubes", []))) for b in geometry["bones"]))
        self.assertEqual(len(signatures), len(names))

    def test_all_seven_evolution_overlays_exist(self):
        data = json.loads((MODELS / "grave_knight_evolution.geo.json").read_text())
        forms = data["minecraft:geometry"]
        self.assertEqual(len(forms), 7)
        self.assertEqual(len({g["description"]["identifier"] for g in forms}), 7)
        self.assertTrue(all(sum(len(b.get("cubes", [])) for b in g["bones"]) >= 10 for g in forms))

    def test_champion_and_legendary_effects_are_rank_gated(self):
        entity = json.loads((RP / "entity" / "grave_knight.entity.json").read_text())
        desc = entity["minecraft:client_entity"]["description"]
        self.assertIn("champion_aura", desc["animations"])
        self.assertIn("legendary_aura", desc["animations"])
        scripts = desc["scripts"]["animate"]
        self.assertTrue(any("query.variant == 2" in str(x) and "query.variant == 11" in str(x) for x in scripts))
        self.assertTrue(any("query.variant == 3" in str(x) and "query.variant == 31" in str(x) for x in scripts))
        animations = json.loads((RP / "animations" / "gravebound.animation.json").read_text())["animations"]
        self.assertIn("animation.gravebound.grave_knight.champion_aura", animations)
        self.assertIn("animation.gravebound.grave_knight.legendary_aura", animations)
        for name in ["grave_knight_champion_mote.particle.json", "grave_knight_legendary_flame.particle.json"]:
            self.assertTrue((RP / "particles" / name).is_file())

if __name__ == "__main__":
    unittest.main()
