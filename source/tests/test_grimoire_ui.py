"""Beginner navigation, recipe previews and irreversible fusion confirmation regression tests."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
JS = (ROOT / "src" / "BP" / "scripts" / "main.js").read_text(encoding="utf-8")
RP = ROOT / "src" / "RP"


def section(start, end):
    a = JS.index(start)
    b = JS.index(end, a + len(start))
    return JS[a:b]


def test_native_baseline_has_no_unverified_global_override():
    override = RP / "ui" / "server_form.json"
    if not override.exists():
        return
    data = json.loads(override.read_text(encoding="utf-8"))
    required = {"third_party_server_screen", "main_screen_content", "long_form",
                "long_form_panel", "long_form_scrolling_content",
                "long_form_dynamic_buttons_panel", "dynamic_button", "custom_form",
                "custom_form_panel", "generated_contents", "custom_form_scrolling_content",
                "custom_label", "custom_toggle", "custom_slider", "custom_step_slider",
                "custom_dropdown", "custom_dropdown_content", "custom_dropdown_radio", "custom_input"}
    assert not (required - set(data)), f"Incomplete server_form.json: {sorted(required-set(data))}"
    ids = data["main_screen_content"]["controls"][0]["server_form_factory"]["control_ids"]
    assert ids.get("long_form") and ids.get("custom_form")


def test_grimoire_is_grouped_for_beginners_and_preserves_custom_title():
    menu = section("function openGrimoire(player){", "function openGettingStarted(player){")
    assert '.title("✦ GRIMOIRE OF THE GRAVE ✦")' in menu
    for label in ("Getting Started", "Legion — summon", "Soulcraft", "Rituals — altar", "Character — profile", "Handbook"):
        assert label in menu
    assert "Close the Grimoire" in menu
    assert "options.length-1" in menu


def test_category_hubs_keep_all_original_actions_reachable():
    guide = section("function openGettingStarted(player){", "function openLegionHub(player){")
    legion = section("function openLegionHub(player){", "function openRitualHub(player){")
    ritual = section("function openRitualHub(player){", "function openCharacterHub(player){")
    character = section("function openCharacterHub(player){", "function soulCostText")
    for action in ("openHandbook(player)", "openSummons(player)", "openCommands(player)"):
        assert action in guide
    for action in ("openSummons(player)", "openCommands(player)", "openEvolution(player)", "openDossierLegion(player)", "openTemporary(player)"):
        assert action in legion
    for action in ("openRituals(player)", "openRitualUpgradeReview(player)", "openSoulFusion(player)"):
        assert action in ritual
    for action in ("openProfile(player)", "openSchools(player)", "openSpellCodex(player)", "openLichdom(player)"):
        assert action in character


def test_soul_vault_explains_actions_and_routes_through_review_screens():
    vault = section("function openVault(player){", "function openSoulRefining(player){")
    assert "3 Raw + 1 Arcane + 20 mana" in vault
    assert "openSoulRefining(player)" in vault
    assert "openSoulCoreReview(player)" in vault
    assert "openSoulFusion(player)" in vault
    refine = section("function openSoulRefining(player){", "function openSoulCoreReview(player){")
    assert "Refine 1 Soul" in refine and "Refine 5 Souls" in refine
    assert "openSoulRefinementReview(player,choices[i].amount)" in refine
    review = section("function openSoulRefinementReview(player,amount){", "function openSoulCoreReview(player){")
    assert "Confirm: refine" in review
    assert "Raw:" in review and "Refined Souls:" in review
    core = section("function openSoulCoreReview(player){", "function openMutationChronicle(player){")
    assert "Confirm: forge Soul Core" in core
    assert "60 Mana + 4 Beast + 4 Warrior + 2 Arcane Souls" in core


def test_resonance_fusion_requires_explicit_final_confirmation():
    bearer = section("function openResonanceBearer(player,path){", "function forgeResonance(player,path,e){")
    review = section("function openResonanceReview(player,path,e){", "function forgeResonance(player,path,e){")
    assert "openResonanceReview(player,path,eligible[i])" in bearer
    assert "SOUL RESONANCE — FINAL CONFIRMATION" in review
    assert "Confirm permanent fusion" in review
    assert "cannot be moved" in review
    assert "forgeResonance(player,path,e)" in review


def test_refinement_rolls_back_if_profile_save_fails():
    refine = section("function refineSouls(player,amount=1){", "function forgeSoulCore(player){")
    assert "if(!saveProfile(player,p))" in refine
    assert "refund(p,tx)" in refine
    assert "All ingredients were refunded" in refine


def test_summons_and_altar_rites_show_cost_review_before_spawn():
    summons = section("function openSummons(player){", "function openSummonReview(player,def,opts={}){")
    review = section("function openSummonReview(player,def,opts={}){", "function openSchools(player){")
    assert "openSummonReview(player,list[i])" in summons
    for item in ("COST ON CONFIRMATION", "Physical catalysts", "Soul Altar within 6 blocks",
                 "Confirm summon", "spawnUnit(player,def.id"):
        assert item in review
    temp = section("function openTemporary(player){", "function disbandNearest(player){")
    assert "openSummonReview(player,list[i],{temp:true})" in temp


def test_ritual_tier_upgrade_has_a_review_step():
    review = section("function openRitualUpgradeReview(player){", "function upgradeRitualTier(player){")
    assert "TIER UPGRADE REVIEW" in review
    assert "Confirm Ritual Tier Upgrade" in review
    assert "COST ON CONFIRMATION" in review
    assert "upgradeRitualTier(player)" in review


if __name__ == "__main__":
    tests = [value for key, value in globals().items() if key.startswith("test_") and callable(value)]
    for test in tests:
        test()
        print("PASS", test.__name__)
    print(f"{len(tests)}/{len(tests)} beginner UI regression tests passed")


def test_refinement_batch_picker_caps_and_previews_affordable_quantities():
    helper = section("function maxRefinementBatch(p){", "function refineSouls(player,amount=1){")
    picker = section("function openSoulRefining(player){", "function openSoulRefinementReview(player,amount){")
    review = section("function openSoulRefinementReview(player,amount){", "function openSoulCoreReview(player){")
    assert "Math.floor(raw/3)" in helper and "Math.floor(mana/20)" in helper
    assert "Math.min(64" in helper
    assert "Refine 1 Soul" in picker and "Refine 5 Souls" in picker
    assert "Refine maximum" in picker and "openSoulRefinementReview(player,choices[i].amount)" in picker
    assert "PROJECTED RESERVES" in review and "batch*3" in review and "batch*20" in review
    assert "refineSouls(player,batch)" in review


def test_ritual_hub_cannot_bypass_upgrade_confirmation():
    hub = section("function openRitualHub(player){", "function openCharacterHub(player){")
    assert "openRitualUpgradeReview(player)" in hub
    assert "upgradeRitualTier(player)" not in hub


def test_ritual_tier_upgrade_refunds_if_profile_save_fails():
    upgrade = section("function upgradeRitualTier(player){", "function openRituals(player){")
    assert "if(!saveProfile(player,p))" in upgrade
    assert "p.ritualTier=previousTier" in upgrade
    assert "refund(p,tx)" in upgrade
