from app.server import greeting


def _call(query):
    return greeting(None, None, query)


def test_trim_surrounding_spaces(record_property):
    record_property("wi", "trim-greeting-name#1.1")
    assert _call({"name": " Ada "}) == (200, {"message": "Merhaba, Ada!"})


def test_trim_tabs_and_newlines(record_property):
    record_property("wi", "trim-greeting-name#1.1")
    assert _call({"name": "\t Ada\n"}) == (200, {"message": "Merhaba, Ada!"})


def test_inner_spaces_preserved(record_property):
    record_property("wi", "trim-greeting-name#1.1")
    assert _call({"name": " Ada Lovelace "}) == (200, {"message": "Merhaba, Ada Lovelace!"})


def test_whitespace_only_falls_back_to_default(record_property):
    record_property("wi", "trim-greeting-name#1.2")
    assert _call({"name": "   "}) == (200, {"message": "Merhaba, dünya!"})


def test_trimmed_50_accepted_even_if_raw_longer(record_property):
    record_property("wi", "trim-greeting-name#1.2")
    name = "c" * 50
    assert _call({"name": f" {name} "}) == (200, {"message": f"Merhaba, {name}!"})


def test_trimmed_51_rejected(record_property):
    record_property("wi", "trim-greeting-name#1.2")
    status, payload = _call({"name": " " + "d" * 51 + " "})
    assert status == 400
    assert payload["error"]


def test_unit_scenarios_ac_006_to_009(record_property):
    record_property("wi", "trim-greeting-name#1.3")
    cases = [({"name": " Ada "}, 200), ({"name": "   "}, 200),
             ({"name": " " + "c" * 50 + " "}, 200), ({"name": " " + "d" * 51 + " "}, 400)]
    assert [_call(q)[0] for q, _ in cases] == [s for _, s in cases]


def test_acceptance_scenarios_served_by_handler(record_property):
    record_property("wi", "trim-greeting-name#1.4")
    assert _call({"name": " Ada "})[1]["message"] == "Merhaba, Ada!"
    assert _call({"name": "   "})[1]["message"] == "Merhaba, dünya!"
