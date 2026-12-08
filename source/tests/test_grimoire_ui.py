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
    assert '.title("✦ GRIMOIRE OF THE GRAVE ✦")' in section
    assert "§c§g§r" not in section


def test_existing_handlers_and_close_action_are_preserved():
    section = grimoire_section()
    for name in (
        "openProfile", "openHandbook", "openSummons", "openCommands",
        "openVault", "openSchools", "openRituals", "openSpellCodex",
        "openLichdom", "openAdminConsole",
    ):
        assert name + "(player)" in section
    assert "response.selection" in section
    assert "Close the Grimoire" in section


if __name__ == "__main__":
    tests = [value for key, value in globals().items() if key.startswith("test_") and callable(value)]
    for test in tests:
        test()
        print("PASS", test.__name__)
    print(f"{len(tests)}/{len(tests)} Grimoire regression tests passed")
