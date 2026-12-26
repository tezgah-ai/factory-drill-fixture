"""greeting capability'sinin acceptance test'leri."""
from urllib.parse import quote


def test_AC_greeting_001_greets_by_name(api, record_property):
    record_property("wi", "AC-greeting-001")
    status, body = api.get("/greeting?name=Ada")
    assert status == 200  # AC-greeting-001/1
    assert body == {"message": "Merhaba, Ada!"}  # AC-greeting-001/2


def test_AC_greeting_002_no_name(api, record_property):
    record_property("wi", "AC-greeting-002")
    status, body = api.get("/greeting")
    assert status == 200  # AC-greeting-002/1
    assert body == {"message": "Merhaba, dünya!"}  # AC-greeting-002/2


def test_AC_greeting_003_empty_name(api, record_property):
    record_property("wi", "AC-greeting-003")
    status, body = api.get("/greeting?name=")
    assert status == 200  # AC-greeting-003/1
    assert body == {"message": "Merhaba, dünya!"}  # AC-greeting-003/2


def test_AC_greeting_004_name_of_exactly_50_characters(api, record_property):
    record_property("wi", "AC-greeting-004")
    name = "ş" * 50
    status, body = api.get(f"/greeting?name={quote(name)}")
    assert status == 200  # AC-greeting-004/1
    assert body["message"] == f"Merhaba, {name}!"  # AC-greeting-004/2


def test_AC_greeting_005_name_longer_than_50_characters(api, record_property):
    record_property("wi", "AC-greeting-005")
    status, body = api.get(f"/greeting?name={'a' * 51}")
    assert status == 400  # AC-greeting-005/1
    assert "error" in (body or {})  # AC-greeting-005/2
