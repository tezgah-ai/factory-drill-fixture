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
    assert body["message"] == "Merhaba, Ş" + "ş" * 79 + "!"  # AC-greeting-005/2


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


def test_AC_greeting_016_greets_by_name_in_english(api, record_property):
    record_property("wi", "AC-greeting-016")
    status, body = api.get("/greeting?name=Ada&lang=en")
    assert status == 200  # AC-greeting-016/1
    assert body == {"message": "Hello, Ada!"}  # AC-greeting-016/2


def test_AC_greeting_017_greets_without_name_in_english(api, record_property):
    record_property("wi", "AC-greeting-017")
    status, body = api.get("/greeting?lang=en")
    assert status == 200  # AC-greeting-017/1
    assert body == {"message": "Hello, visitor!"}  # AC-greeting-017/2


def test_AC_greeting_018_blank_name_in_english(api, record_property):
    record_property("wi", "AC-greeting-018")
    status, body = api.get("/greeting?name=%20%20&lang=en")
    assert status == 200  # AC-greeting-018/1
    assert body == {"message": "Hello, visitor!"}  # AC-greeting-018/2


def test_AC_greeting_019_uppercase_language_value(api, record_property):
    record_property("wi", "AC-greeting-019")
    status, body = api.get("/greeting?name=Ada&lang=EN")
    assert status == 200  # AC-greeting-019/1
    assert body == {"message": "Hello, Ada!"}  # AC-greeting-019/2


def test_AC_greeting_020_turkish_language_value(api, record_property):
    record_property("wi", "AC-greeting-020")
    status, body = api.get("/greeting?name=Ada&lang=tr")
    assert status == 200  # AC-greeting-020/1
    assert body == {"message": "Merhaba, Ada!"}  # AC-greeting-020/2


def test_AC_greeting_021_unrecognized_language_value(api, record_property):
    record_property("wi", "AC-greeting-021")
    status, body = api.get("/greeting?name=Ada&lang=de")
    assert status == 200  # AC-greeting-021/1
    assert body == {"message": "Merhaba, Ada!"}  # AC-greeting-021/2


def test_AC_greeting_022_long_name_rejected_in_english(api, record_property):
    record_property("wi", "AC-greeting-022")
    status, body = api.get("/greeting?name=" + "a" * 81 + "&lang=en")
    assert status == 400  # AC-greeting-022/1
    assert (body or {}).get("error")  # AC-greeting-022/2


def test_AC_greeting_027_title_parameter_ignored(api, record_property):
    record_property("wi", "AC-greeting-027")
    status, body = api.get("/greeting?name=Ada&title=dr")
    assert status == 200  # AC-greeting-027/1
    assert body == {"message": "Merhaba, Ada!"}  # AC-greeting-027/2


def test_AC_greeting_028_title_parameter_ignored_in_english(api, record_property):
    record_property("wi", "AC-greeting-028")
    status, body = api.get("/greeting?name=Ada&title=doc&lang=en")
    assert status == 200  # AC-greeting-028/1
    assert body == {"message": "Hello, Ada!"}  # AC-greeting-028/2


def test_AC_greeting_029_capitalizes_lowercase_name(api, record_property):
    record_property("wi", "AC-greeting-029")
    status, body = api.get("/greeting?name=ada")
    assert status == 200  # AC-greeting-029/1
    assert body == {"message": "Merhaba, Ada!"}  # AC-greeting-029/2


def test_AC_greeting_030_turkish_dotted_i(api, record_property):
    record_property("wi", "AC-greeting-030")
    status, body = api.get("/greeting?name=ilker")
    assert status == 200  # AC-greeting-030/1
    assert body == {"message": "Merhaba, İlker!"}  # AC-greeting-030/2


def test_AC_greeting_031_turkish_dotless_i(api, record_property):
    record_property("wi", "AC-greeting-031")
    status, body = api.get(f"/greeting?name={quote('ışıl')}")
    assert status == 200  # AC-greeting-031/1
    assert body == {"message": "Merhaba, Işıl!"}  # AC-greeting-031/2


def test_AC_greeting_032_capitalizes_lowercase_name_in_english(api, record_property):
    record_property("wi", "AC-greeting-032")
    status, body = api.get("/greeting?name=ada&lang=en")
    assert status == 200  # AC-greeting-032/1
    assert body == {"message": "Hello, Ada!"}  # AC-greeting-032/2


def test_AC_greeting_033_english_i(api, record_property):
    record_property("wi", "AC-greeting-033")
    status, body = api.get("/greeting?name=ian&lang=en")
    assert status == 200  # AC-greeting-033/1
    assert body == {"message": "Hello, Ian!"}  # AC-greeting-033/2


def test_AC_greeting_034_name_with_several_words(api, record_property):
    record_property("wi", "AC-greeting-034")
    status, body = api.get("/greeting?name=ada%20lovelace")
    assert status == 200  # AC-greeting-034/1
    assert body == {"message": "Merhaba, Ada lovelace!"}  # AC-greeting-034/2


def test_AC_greeting_035_rest_of_name_is_kept(api, record_property):
    record_property("wi", "AC-greeting-035")
    status, body = api.get("/greeting?name=mcDonald")
    assert status == 200  # AC-greeting-035/1
    assert body == {"message": "Merhaba, McDonald!"}  # AC-greeting-035/2


def test_AC_greeting_036_leading_space_is_kept(api, record_property):
    record_property("wi", "AC-greeting-036")
    status, body = api.get("/greeting?name=%20ada")
    assert status == 200  # AC-greeting-036/1
    assert body == {"message": "Merhaba,  Ada!"}  # AC-greeting-036/2


def test_AC_greeting_037_name_not_starting_with_a_letter(api, record_property):
    record_property("wi", "AC-greeting-037")
    status, body = api.get("/greeting?name=3ada")
    assert status == 200  # AC-greeting-037/1
    assert body == {"message": "Merhaba, 3ada!"}  # AC-greeting-037/2
