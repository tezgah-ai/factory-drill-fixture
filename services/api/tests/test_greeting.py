from app.server import ROUTES, greeting


def _call(query):
    return greeting(None, None, query)


def test_greeting_with_name(record_property):
    record_property("wi", "add-greeting#1.1")
    assert _call({"name": "Ada"}) == (200, {"message": "Merhaba, Ada!"})


def test_greeting_without_name(record_property):
    record_property("wi", "add-greeting#1.1")
    assert _call({}) == (200, {"message": "Merhaba, dünya!"})


def test_greeting_empty_name(record_property):
    record_property("wi", "add-greeting#1.1")
    assert _call({"name": ""}) == (200, {"message": "Merhaba, dünya!"})


def test_greeting_name_over_50_rejected(record_property):
    record_property("wi", "add-greeting#1.2")
    status, payload = _call({"name": "a" * 51})
    assert status == 400
    assert payload["error"]


def test_greeting_name_exactly_50_accepted(record_property):
    record_property("wi", "add-greeting#1.2")
    name = "b" * 50
    assert _call({"name": name}) == (200, {"message": f"Merhaba, {name}!"})


def test_greeting_route_registered(record_property):
    record_property("wi", "add-greeting#1.3")
    matches = [h for m, p, h in ROUTES if m == "GET" and p.match("/greeting")]
    assert matches == [greeting]


def test_greeting_route_is_exact(record_property):
    record_property("wi", "add-greeting#1.3")
    assert not [h for m, p, h in ROUTES if m == "GET" and h is greeting and p.match("/greeting/x")]


def test_unit_scenarios_ac_001_to_005(record_property):
    record_property("wi", "add-greeting#1.4")
    cases = [({"name": "Ada"}, 200), ({}, 200), ({"name": ""}, 200),
             ({"name": "a" * 51}, 400), ({"name": "a" * 50}, 200)]
    assert [_call(q)[0] for q, _ in cases] == [s for _, s in cases]


def test_acceptance_scenarios_served_by_handler(record_property):
    record_property("wi", "add-greeting#1.5")
    assert _call({"name": "Ada"})[1]["message"] == "Merhaba, Ada!"
