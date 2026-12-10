"""Regression checks for the Grimoire UI and any future server-form override."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
JS = (ROOT / "src" / "BP" / "scripts" / "main.js").read_text(encoding="utf-8")
RP = ROOT / "src" / "RP"


def grimoire_section():
    start = JS.index("function openGrimoire(player)")
    end = JS.index("function soulCostText", start)
    return JS[start:end]


def test_native_baseline_has_no_unverified_global_override():
    """Until the target-client UI base is verified, native forms remain the safe fallback."""
    override = RP / "ui" / "server_form.json"
    if not override.exists():
        return
    data = json.loads(override.read_text(encoding="utf-8"))
    required = {
        "third_party_server_screen",
        "main_screen_content",
        "long_form",
        "long_form_panel",
        "long_form_scrolling_content",
        "long_form_dynamic_buttons_panel",
        "dynamic_button",
        "custom_form",
        "custom_form_panel",
        "generated_contents",
        "custom_form_scrolling_content",
        "custom_label",
        "custom_toggle",
        "custom_slider",
        "custom_step_slider",
        "custom_dropdown",
        "custom_dropdown_content",
        "custom_dropdown_radio",
        "custom_input",
    }
    missing = sorted(required - set(data))
    assert not missing, f"Incomplete server_form.json; missing controls: {missing}"
    factory = data["main_screen_content"]["controls"][0]["server_form_factory"]
    ids = factory["control_ids"]
    assert ids.get("long_form"), "ActionForm factory has no long_form route"
    assert ids.get("custom_form"), "ModalForm factory has no custom_form route"


def test_grimoire_uses_readable_title_and_no_hidden_marker():
    section = grimoire_section()
    assert 'openForm(player,"✦ GRIMOIRE OF THE GRAVE ✦"' in section
    assert "§c§g§r" not in section


def test_grimoire_groups_features_into_beginner_friendly_categories():
    section = grimoire_section()
    for label in (
        "Getting Started & Handbook", "Raise and Evolve Legion",
        "Legion Orders & Squads", "Soulcraft, Refining & Fusion",
        "Rituals, Schools & Spells", "Profile & Records",
    ):
        assert label in section
    for handler in (
        "openStartGuide", "openArmyHall", "openWarTable",
        "openVault", "openKnowledgeHall", "openProfile",
    ):
        assert handler + "(player)" in section


def test_existing_features_remain_reachable_from_category_pages():
    for name in (
        "openHandbook", "openSummons", "openCommands", "openSquadCommands",
        "openVault", "openSchools", "openRituals", "openSpellCodex",
        "openLichdom", "openAdminConsole", "openDossierLegion",
        "openEvolution", "openTemporary",
    ):
        assert f"{name}(player)" in JS


def test_summoning_and_command_lists_are_split_into_focused_pages():
    assert "function openSummonList(player,minRank,maxRank,title)" in JS
    assert "EARLY RECRUITS" in JS and "ADVANCED RECRUITS" in JS
    assert "Encounter-bound exotics appear only after discovery" in JS
    assert "function openAdvancedCommandTools(player)" in JS
    quick = JS[JS.index("function openCommands(player)") :
               JS.index("function openAdvancedCommandTools(player)")]
    assert "Follow Me" in quick and "Guard This Position" in quick and "Assault Hostiles" in quick
    assert "Mark a Priority Target" in JS and "Organise Squads" in JS


def test_soul_refining_and_core_forging_show_recipe_then_confirmation():
    assert "function openRefinementGuide(player)" in JS
    assert "3 Raw Souls + 1 Arcane Soul + 20 Mana" in JS
    assert "function confirmSoulRefinement(player)" in JS
    assert "Confirm Refinement" in JS
    assert "function openCoreForgeGuide(player)" in JS
    assert "4 Beast + 4 Warrior + 2 Arcane Souls + 60 Mana" in JS
    assert "function confirmCoreForge(player)" in JS


def test_irreversible_resonance_requires_exact_bearer_confirmation():
    section = JS[JS.index("function openResonanceBearer(player,path)"):
                 JS.index("function forgeResonance(player,path,e)")]
    assert "confirmResonanceBearer(player,path,eligible[i])" in section
    confirm = JS[JS.index("function confirmResonanceBearer(player,path,e)"):
                 JS.index("function forgeResonance(player,path,e)")]
    assert "IRREVERSIBLE LEGION AWAKENING" in confirm
    assert "Confirm Permanent Awakening" in confirm
    assert "gravebound:owner" in confirm
    assert "gravebound:soul_crucible" in confirm
    assert "e.dimension.id===crucible.dimension.id" in JS
    assert "e.dimension.id!==crucible.dimension.id" in JS


if __name__ == "__main__":
    tests = [value for key, value in globals().items() if key.startswith("test_") and callable(value)]
    for test in tests:
        test()
        print("PASS", test.__name__)
    print(f"{len(tests)}/{len(tests)} Grimoire regression tests passed")
