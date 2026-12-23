"""greeting capability'sinin acceptance test'leri."""


def test_AC_greeting_001_with_name(api, record_property):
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


def test_AC_greeting_006_name_surrounding_spaces(api, record_property):
    record_property("wi", "AC-greeting-006")
    status, body = api.get("/greeting?name=%20Ada%20")
    assert status == 200  # AC-greeting-006/1
    assert body == {"message": "Merhaba, Ada!"}  # AC-greeting-006/2


def test_AC_greeting_007_name_only_spaces(api, record_property):
    record_property("wi", "AC-greeting-007")
    status, body = api.get("/greeting?name=%20%20%20")
    assert status == 200  # AC-greeting-007/1
    assert body == {"message": "Merhaba, dünya!"}  # AC-greeting-007/2


def test_AC_greeting_008_trimmed_name_exactly_50(api, record_property):
    record_property("wi", "AC-greeting-008")
    name = "c" * 50
    status, body = api.get("/greeting?name=%20" + name + "%20")
    assert status == 200  # AC-greeting-008/1
    assert body["message"] == "Merhaba, " + name + "!"  # AC-greeting-008/2


def test_AC_greeting_009_trimmed_name_51(api, record_property):
    record_property("wi", "AC-greeting-009")
    status, body = api.get("/greeting?name=%20" + "d" * 51 + "%20")
    assert status == 400  # AC-greeting-009/1
    assert isinstance(body, dict) and body.get("error")  # AC-greeting-009/2
