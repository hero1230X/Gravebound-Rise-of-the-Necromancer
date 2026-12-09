import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RP = ROOT / "src" / "RP"
MODELS = RP / "models" / "entity"

class CryptGuardianVisualTests(unittest.TestCase):
    def test_rank_textures_are_distinct_and_present(self):
        entity = json.loads((RP / "entity" / "crypt_guardian.entity.json").read_text())
        textures = entity["minecraft:client_entity"]["description"]["textures"]
        expected = {
            "default": "textures/entity/remodel_low_tier/crypt_guardian_standard",
            "elite": "textures/entity/variants/crypt_guardian_elite",
            "champion": "textures/entity/variants/crypt_guardian_champion",
            "legendary": "textures/entity/variants/crypt_guardian_legendary",
        }
        for rank, path in expected.items():
            self.assertEqual(textures[rank], path)
            self.assertTrue((RP / (path + ".png")).is_file(), path)

    def test_all_seven_evolution_geometry_ids_exist(self):
        data = json.loads((MODELS / "crypt_guardian_approved.geo.json").read_text())
        ids = {g["description"]["identifier"] for g in data["minecraft:geometry"]}
        self.assertEqual(len(data["minecraft:geometry"]), 11)
        for suffix in [
            "evolution_standard", "evolution_spectral_ascendant",
            "evolution_royal_ascendant", "evolution_corrupted_ascendant",
            "evolution_spectral_exalted", "evolution_royal_exalted",
            "evolution_corrupted_exalted"
        ]:
            self.assertIn("geometry.gravebound.crypt_guardian_" + suffix, ids)

    def test_doctrine_variants_use_their_own_meshes(self):
        entity = json.loads((RP / "entity" / "crypt_guardian.entity.json").read_text())
        geometry = entity["minecraft:client_entity"]["description"]["geometry"]
        for key in [
            "champion_bastion", "legendary_bastion",
            "champion_grave_sentinel", "legendary_grave_sentinel"
        ]:
            model_id = geometry[key]
            base = geometry["champion"] if key.startswith("champion") else geometry["legendary"]
            self.assertNotEqual(model_id, base)
            found = False
            for file in MODELS.glob("crypt_guardian_*.geo.json"):
                parsed = json.loads(file.read_text())
                if any(g["description"]["identifier"] == model_id for g in parsed["minecraft:geometry"]):
                    found = True
                    break
            self.assertTrue(found, model_id)

    def test_animation_bones_match_approved_rig(self):
        model = json.loads((MODELS / "crypt_guardian_approved.geo.json").read_text())
        bones = {b["name"] for b in model["minecraft:geometry"][0]["bones"]}
        animations = json.loads((RP / "animations" / "gravebound.animation.json").read_text())["animations"]
        for name in [
            "animation.gravebound.crypt_guardian.idle",
            "animation.gravebound.crypt_guardian.move",
            "animation.gravebound.crypt_guardian.attack",
            "animation.gravebound.crypt_guardian.hurt"
        ]:
            self.assertIn(name, animations)
            self.assertTrue(set(animations[name]["bones"]).issubset(bones), name)

if __name__ == "__main__":
    unittest.main()
