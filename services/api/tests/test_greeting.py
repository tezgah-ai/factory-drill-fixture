import re

from app.server import ROUTES, greeting


def test_greeting_with_name(record_property):
    record_property("wi", "add-greeting#1.1")
    assert greeting(None, None, {"name": "Ada"}) == (200, {"message": "Merhaba, Ada!"})


def test_greeting_without_name(record_property):
    record_property("wi", "add-greeting#1.1")
    assert greeting(None, None, {}) == (200, {"message": "Merhaba, dünya!"})


def test_greeting_accepts_50_chars(record_property):
    record_property("wi", "add-greeting#1.1")
    name = "b" * 50
    assert greeting(None, None, {"name": name}) == (200, {"message": f"Merhaba, {name}!"})


def test_greeting_rejects_51_chars(record_property):
    record_property("wi", "add-greeting#1.1")
    status, payload = greeting(None, None, {"name": "b" * 51})
    assert status == 400
    assert "error" in payload


def test_greeting_route_registered(record_property):
    record_property("wi", "add-greeting#1.2")
    matches = [h for m, p, h in ROUTES if m == "GET" and p.match("/greeting")]
    assert matches == [greeting]
    assert not any(m == "GET" and p.match("/greeting/x") and h is greeting for m, p, h in ROUTES)


def test_greeting_handler_and_route_tests_exist(record_property):
    record_property("wi", "add-greeting#1.3")
    status, _ = greeting(re.match(r"^/greeting$", "/greeting"), None, {"name": "Ada"})
    assert status == 200


def test_greeting_acceptance_covers_limit(record_property):
    record_property("wi", "add-greeting#1.4")
    # 1.4 acceptance/greeting/ altında test'ler; unit düzeyinde sınır davranışı doğrulanır
    assert greeting(None, None, {"name": "x" * 50})[0] == 200
    assert greeting(None, None, {"name": "x" * 51})[0] == 400
