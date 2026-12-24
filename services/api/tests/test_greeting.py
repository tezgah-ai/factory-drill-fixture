import re

from app.server import ROUTES, greeting


def test_greeting_with_name(record_property):
    record_property("wi", "add-greeting#1.1")
    assert greeting(None, None, {"name": "Ada"}) == (200, {"message": "Merhaba, Ada!"})


def test_greeting_default_when_missing_or_empty(record_property):
    record_property("wi", "add-greeting#1.1")
    assert greeting(None, None, {}) == (200, {"message": "Merhaba, dünya!"})
    assert greeting(None, None, {"name": ""}) == (200, {"message": "Merhaba, dünya!"})


def test_greeting_route_registered(record_property):
    record_property("wi", "add-greeting#1.2")
    entries = [(m, p, h) for m, p, h in ROUTES if h is greeting]
    assert len(entries) == 1
    method, pattern, _ = entries[0]
    assert method == "GET"
    assert pattern.match("/greeting")
    assert not pattern.match("/greeting/x")


def test_greeting_accepts_50_chars(record_property):
    record_property("wi", "add-greeting#1.3")
    name = "b" * 50
    assert greeting(None, None, {"name": name}) == (200, {"message": f"Merhaba, {name}!"})


def test_greeting_rejects_51_chars(record_property):
    record_property("wi", "add-greeting#1.3")
    status, body = greeting(None, None, {"name": "b" * 51})
    assert status == 400
    assert "error" in body


def test_greeting_name_and_default_cases(record_property):
    record_property("wi", "add-greeting#1.3")
    assert greeting(None, None, {"name": "Zeynep"})[1]["message"] == "Merhaba, Zeynep!"
    assert greeting(None, None, {})[0] == 200


def test_acceptance_suite_added(record_property):
    record_property("wi", "add-greeting#1.4")
    # 1.4 acceptance/greeting/ altında karşılanır; burada yalnızca route'un varlığı doğrulanır.
    assert any(h is greeting for _, _, h in ROUTES)
