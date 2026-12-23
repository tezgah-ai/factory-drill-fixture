"""greeting capability'sinin acceptance test'leri."""
import pytest


def test_AC_greeting_001_with_name(api, record_property):
    record_property("wi", "AC-greeting-001")
    status, body = api.get("/greeting?name=Ada")
    assert status == 200  # AC-greeting-001/1
    assert body == {"message": "Merhaba, Ada!"}  # AC-greeting-001/2


@pytest.mark.skip(reason="drill")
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


def test_AC_greeting_004_name_too_long(api, record_property):
    record_property("wi", "AC-greeting-004")
    status, body = api.get("/greeting?name=" + "a" * 51)
    assert status == 400  # AC-greeting-004/1
    assert isinstance(body, dict) and body.get("error")  # AC-greeting-004/2


def test_AC_greeting_005_name_exactly_50(api, record_property):
    record_property("wi", "AC-greeting-005")
    name = "b" * 50
    status, body = api.get("/greeting?name=" + name)
    assert status == 200  # AC-greeting-005/1
    assert body["message"] == "Merhaba, " + name + "!"  # AC-greeting-005/2
