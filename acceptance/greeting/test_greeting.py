"""greeting capability'sinin acceptance test'leri."""
from urllib.parse import quote


def test_AC_greeting_001_greets_by_name(api, record_property):
    record_property("wi", "AC-greeting-001")
    status, body = api.get("/greeting?name=Ada")
    assert status == 200  # AC-greeting-001/1
    assert body == {"message": "Merhaba, Ada!"}  # AC-greeting-001/2


def test_AC_greeting_002_greets_without_name(api, record_property):
    record_property("wi", "AC-greeting-002")
    status, body = api.get("/greeting")
    assert status == 200  # AC-greeting-002/1
    assert body == {"message": "Merhaba, ziyaretçi!"}  # AC-greeting-002/2


def test_AC_greeting_003_empty_name(api, record_property):
    record_property("wi", "AC-greeting-003")
    status, body = api.get("/greeting?name=")
    assert status == 200  # AC-greeting-003/1
    assert body == {"message": "Merhaba, ziyaretçi!"}  # AC-greeting-003/2


def test_AC_greeting_004_blank_name(api, record_property):
    record_property("wi", "AC-greeting-004")
    status, body = api.get("/greeting?name=%20%20")
    assert status == 200  # AC-greeting-004/1
    assert body == {"message": "Merhaba, ziyaretçi!"}  # AC-greeting-004/2


def test_AC_greeting_005_name_of_exactly_80_characters(api, record_property):
    record_property("wi", "AC-greeting-005")
    name = "ş" * 80
    status, body = api.get(f"/greeting?name={quote(name)}")
    assert status == 200  # AC-greeting-005/1
    assert body["message"] == "Merhaba, " + name + "!"  # AC-greeting-005/2


def test_AC_greeting_006_name_longer_than_80_characters_rejected(api, record_property):
    record_property("wi", "AC-greeting-006")
    status, body = api.get("/greeting?name=" + "a" * 81)
    assert status == 400  # AC-greeting-006/1
    assert (body or {}).get("error")  # AC-greeting-006/2


def test_AC_greeting_007_blank_name_longer_than_80_characters_rejected(api, record_property):
    record_property("wi", "AC-greeting-007")
    status, body = api.get(f"/greeting?name={quote(' ' * 81)}")
    assert status == 400  # AC-greeting-007/1
    assert (body or {}).get("error")  # AC-greeting-007/2


def test_AC_greeting_008_doctor_title(api, record_property):
    record_property("wi", "AC-greeting-008")
    status, body = api.get("/greeting?name=Ada&title=dr")
    assert status == 200  # AC-greeting-008/1
    assert body == {"message": "Merhaba, Dr. Ada!"}  # AC-greeting-008/2


def test_AC_greeting_009_lawyer_title(api, record_property):
    record_property("wi", "AC-greeting-009")
    status, body = api.get("/greeting?name=Ada&title=av")
    assert status == 200  # AC-greeting-009/1
    assert body == {"message": "Merhaba, Av. Ada!"}  # AC-greeting-009/2


def test_AC_greeting_010_professor_title(api, record_property):
    record_property("wi", "AC-greeting-010")
    status, body = api.get("/greeting?name=Ada&title=prof")
    assert status == 200  # AC-greeting-010/1
    assert body == {"message": "Merhaba, Prof. Dr. Ada!"}  # AC-greeting-010/2


def test_AC_greeting_011_associate_professor_title(api, record_property):
    record_property("wi", "AC-greeting-011")
    status, body = api.get("/greeting?name=Ada&title=doc")
    assert status == 200  # AC-greeting-011/1
    assert body == {"message": "Merhaba, Doç. Dr. Ada!"}  # AC-greeting-011/2


def test_AC_greeting_012_uppercase_title_value(api, record_property):
    record_property("wi", "AC-greeting-012")
    status, body = api.get("/greeting?name=Ada&title=DR")
    assert status == 200  # AC-greeting-012/1
    assert body == {"message": "Merhaba, Dr. Ada!"}  # AC-greeting-012/2


def test_AC_greeting_013_unrecognized_title_value(api, record_property):
    record_property("wi", "AC-greeting-013")
    status, body = api.get("/greeting?name=Ada&title=kaptan")
    assert status == 200  # AC-greeting-013/1
    assert body == {"message": "Merhaba, Ada!"}  # AC-greeting-013/2


def test_AC_greeting_014_title_without_name(api, record_property):
    record_property("wi", "AC-greeting-014")
    status, body = api.get("/greeting?title=dr")
    assert status == 200  # AC-greeting-014/1
    assert body == {"message": "Merhaba, ziyaretçi!"}  # AC-greeting-014/2


def test_AC_greeting_015_title_not_counted_in_name_length_limit(api, record_property):
    record_property("wi", "AC-greeting-015")
    name = "ş" * 80
    status, body = api.get(f"/greeting?name={quote(name)}&title=dr")
    assert status == 200  # AC-greeting-015/1
    assert body["message"] == "Merhaba, Dr. " + name + "!"  # AC-greeting-015/2
