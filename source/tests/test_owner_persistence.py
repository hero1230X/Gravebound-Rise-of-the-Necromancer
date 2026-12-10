import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
BP=ROOT/"src"/"BP"
DESPAWNABLE=("ashen_revenant","crypt_stalker","soul_devourer","void_revenant")

def test_naturally_despawning_allies_become_persistent_only_when_owner_bound():
    for name in DESPAWNABLE:
        entity=json.loads((BP/"entities"/f"{name}.json").read_text(encoding="utf-8"))["minecraft:entity"]
        assert "minecraft:despawn" in entity["components"], name
        assert "minecraft:persistent" not in entity["components"], name
        assert entity["component_groups"]["gravebound:owner_persistent"]=={"minecraft:persistent":{}}, name
        assert entity["events"]["gravebound:enable_owner_persistence"]["add"]["component_groups"]==["gravebound:owner_persistent"], name
    script=(BP/"scripts"/"main.js").read_text(encoding="utf-8")
    assert "const GRAVEBOUND_DESPAWNABLE_OWNER_TYPES=new Set([" in script
    assert 'e.triggerEvent("gravebound:enable_owner_persistence")' in script
    for name in DESPAWNABLE:
        assert f'"gravebound:{name}"' in script

def test_owner_persistence_preparation_is_repeatable_and_preserves_wild_despawn():
    prep=(ROOT/"tools"/"prepare_v2_42_18.py").read_text(encoding="utf-8")
    assert 'if "minecraft:despawn" not in entity.get("components",{}):' in prep
    assert 'entity.setdefault("component_groups",{})[GROUP]={"minecraft:persistent":{}}' in prep
