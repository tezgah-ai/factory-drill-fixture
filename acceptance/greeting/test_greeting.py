"""greeting capability'sinin acceptance test'leri."""
from urllib.parse import quote


def test_AC_greeting_001_greet_by_name(api, record_property):
    record_property("wi", "AC-greeting-001")
    status, body = api.get("/greeting?name=Ada")
    assert status == 200  # AC-greeting-001/1
    assert body == {"message": "Merhaba, Ada!"}  # AC-greeting-001/2


def test_AC_greeting_002_default_greeting(api, record_property):
    record_property("wi", "AC-greeting-002")
    status, body = api.get("/greeting")
    assert status == 200  # AC-greeting-002/1
    assert body == {"message": "Merhaba, dünya!"}  # AC-greeting-002/2


def test_AC_greeting_003_name_of_exactly_50_chars(api, record_property):
    record_property("wi", "AC-greeting-003")
    name = "a" * 50
    status, body = api.get(f"/greeting?name={quote(name)}")
    assert status == 200  # AC-greeting-003/1
    assert body == {"message": f"Merhaba, {name}!"}  # AC-greeting-003/2


def test_AC_greeting_004_name_of_51_chars_rejected(api, record_property):
    record_property("wi", "AC-greeting-004")
    status, body = api.get(f"/greeting?name={quote('b' * 51)}")
    assert status == 400  # AC-greeting-004/1
    assert "error" in (body or {})  # AC-greeting-004/2


def test_AC_greeting_005_very_long_name_rejected(api, record_property):
    record_property("wi", "AC-greeting-005")
    status, body = api.get(f"/greeting?name={quote('c' * 200)}")
    assert status == 400  # AC-greeting-005/1
    assert "error" in (body or {})  # AC-greeting-005/2
