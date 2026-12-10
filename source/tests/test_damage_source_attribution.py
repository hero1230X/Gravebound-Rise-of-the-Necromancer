"""Regression checks for projectile-aware ownership and combat attribution."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_all_damage_callbacks_resolve_projectile_shooter_before_owner_logic():
    source = (ROOT / "src/BP/scripts/main.js").read_text(encoding="utf-8")
    resolved = "resolveDamageSourceEntity(event.damageSource?.damagingEntity,event.damageSource?.damagingProjectile)"
    assert "function resolveDamageSourceEntity(source,projectile)" in source
    assert source.count(resolved) >= 7
    assert "const attacker=event.damageSource?.damagingEntity" not in source
    assert "const owner=event.hurtEntity,attacker=event.damageSource?.damagingEntity" not in source
    assert "const target=event.hurtEntity,player=event.damageSource?.damagingEntity" not in source
