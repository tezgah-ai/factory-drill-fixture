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


def test_AC_greeting_010_english_with_name(api, record_property):
    record_property("wi", "AC-greeting-010")
    status, body = api.get("/greeting?name=Ada&lang=en")
    assert status == 200  # AC-greeting-010/1
    assert body == {"message": "Hello, Ada!"}  # AC-greeting-010/2


def test_AC_greeting_011_english_no_name(api, record_property):
    record_property("wi", "AC-greeting-011")
    status, body = api.get("/greeting?lang=en")
    assert status == 200  # AC-greeting-011/1
    assert body == {"message": "Hello, world!"}  # AC-greeting-011/2


def test_AC_greeting_012_lang_tr(api, record_property):
    record_property("wi", "AC-greeting-012")
    status, body = api.get("/greeting?name=Ada&lang=tr")
    assert status == 200  # AC-greeting-012/1
    assert body == {"message": "Merhaba, Ada!"}  # AC-greeting-012/2


def test_AC_greeting_013_lang_missing(api, record_property):
    record_property("wi", "AC-greeting-013")
    status, body = api.get("/greeting?name=Ada")
    assert status == 200  # AC-greeting-013/1
    assert body == {"message": "Merhaba, Ada!"}  # AC-greeting-013/2


def test_AC_greeting_014_unsupported_lang(api, record_property):
    record_property("wi", "AC-greeting-014")
    status, body = api.get("/greeting?name=Ada&lang=de")
    assert status == 400  # AC-greeting-014/1
    assert isinstance(body, dict) and body.get("error")  # AC-greeting-014/2


def test_AC_greeting_015_english_name_surrounding_spaces(api, record_property):
    record_property("wi", "AC-greeting-015")
    status, body = api.get("/greeting?name=%20Ada%20&lang=en")
    assert status == 200  # AC-greeting-015/1
    assert body == {"message": "Hello, Ada!"}  # AC-greeting-015/2


def test_AC_greeting_016_english_name_51(api, record_property):
    record_property("wi", "AC-greeting-016")
    status, body = api.get("/greeting?name=" + "e" * 51 + "&lang=en")
    assert status == 400  # AC-greeting-016/1
    assert isinstance(body, dict) and body.get("error")  # AC-greeting-016/2
