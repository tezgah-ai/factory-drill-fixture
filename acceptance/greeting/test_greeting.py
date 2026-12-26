"""greeting capability'sinin acceptance test'leri."""
from urllib.parse import quote


def test_AC_greeting_001_given_name(api, record_property):
    record_property("wi", "AC-greeting-001")
    status, body = api.get("/greeting?name=Ada")
    assert status == 200  # AC-greeting-001/1
    assert body == {"message": "Merhaba, Ada!"}  # AC-greeting-001/2


def test_AC_greeting_002_name_missing(api, record_property):
    record_property("wi", "AC-greeting-002")
    status, body = api.get("/greeting")
    assert status == 200  # AC-greeting-002/1
    assert body["message"] == "Merhaba, dünya!"  # AC-greeting-002/2


def test_AC_greeting_003_name_empty(api, record_property):
    record_property("wi", "AC-greeting-003")
    status, body = api.get("/greeting?name=")
    assert status == 200  # AC-greeting-003/1
    assert body["message"] == "Merhaba, dünya!"  # AC-greeting-003/2


def test_AC_greeting_004_name_of_50_chars(api, record_property):
    record_property("wi", "AC-greeting-004")
    name = "a" * 50
    status, body = api.get(f"/greeting?name={name}")
    assert status == 200  # AC-greeting-004/1
    assert body["message"] == "Merhaba, " + name + "!"  # AC-greeting-004/2


def test_AC_greeting_005_non_ascii_name_of_50_chars(api, record_property):
    record_property("wi", "AC-greeting-005")
    name = "ş" * 50
    status, body = api.get(f"/greeting?name={quote(name)}")
    assert status == 200  # AC-greeting-005/1
    assert body["message"] == "Merhaba, " + name + "!"  # AC-greeting-005/2


def test_AC_greeting_006_name_of_51_chars_rejected(api, record_property):
    record_property("wi", "AC-greeting-006")
    status, body = api.get("/greeting?name=" + "a" * 51)
    assert status == 400  # AC-greeting-006/1
    assert "error" in body  # AC-greeting-006/2
