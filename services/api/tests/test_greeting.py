from app.server import ROUTES, greeting


def test_greeting_with_name(record_property):
    record_property("wi", "add-greeting#1.1")
    assert greeting(None, None, {"name": "Ada"}) == (200, {"message": "Merhaba, Ada!"})


def test_greeting_without_name(record_property):
    record_property("wi", "add-greeting#1.1")
    assert greeting(None, None, {}) == (200, {"message": "Merhaba, dünya!"})


def test_greeting_50_chars_accepted(record_property):
    record_property("wi", "add-greeting#1.3")
    name = "x" * 50
    assert greeting(None, None, {"name": name}) == (200, {"message": f"Merhaba, {name}!"})


def test_greeting_51_chars_rejected(record_property):
    record_property("wi", "add-greeting#1.3")
    status, payload = greeting(None, None, {"name": "x" * 51})
    assert status == 400
    assert "error" in payload


def test_greeting_route_registered(record_property):
    record_property("wi", "add-greeting#1.2")
    matches = [(m, h) for m, pattern, h in ROUTES if pattern.match("/greeting")]
    assert ("GET", greeting) in matches
    assert not any(pattern.match("/greeting/extra") for _, pattern, _ in ROUTES)


def test_greeting_route_dispatch_contract(record_property):
    record_property("wi", "add-greeting#1.4")
    handler = next(h for m, p, h in ROUTES if m == "GET" and p.match("/greeting"))
    assert handler(None, None, {"name": "Ada"})[1] == {"message": "Merhaba, Ada!"}
