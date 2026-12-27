"""greeting capability'sinin acceptance test'leri."""
from datetime import datetime, timedelta, timezone
from urllib.parse import quote

ISTANBUL = timezone(timedelta(hours=3))


def _salutation_now():
    return "Günaydın" if 5 <= datetime.now(ISTANBUL).hour < 12 else "Merhaba"


def _get_with_salutations(api, path):
    """-> (status, gövde, istek anında geçerli olabilecek selamlar).

    İstek 05:00 ya da 12:00 sınırına denk gelirse iki selam da geçerlidir.
    """
    before = _salutation_now()
    status, body = api.get(path)
    return status, body, {before, _salutation_now()}


def test_AC_greeting_001_greets_by_name(api, record_property):
    record_property("wi", "AC-greeting-001")
    status, body, salutations = _get_with_salutations(api, "/greeting?name=Ada")
    assert status == 200  # AC-greeting-001/1
    assert body in [{"message": f"{s}, Ada!"} for s in salutations]  # AC-greeting-001/2


def test_AC_greeting_002_greets_without_name(api, record_property):
    record_property("wi", "AC-greeting-002")
    status, body, salutations = _get_with_salutations(api, "/greeting")
    assert status == 200  # AC-greeting-002/1
    assert body in [{"message": f"{s}, ziyaretçi!"} for s in salutations]  # AC-greeting-002/2


def test_AC_greeting_003_empty_name(api, record_property):
    record_property("wi", "AC-greeting-003")
    status, body, salutations = _get_with_salutations(api, "/greeting?name=")
    assert status == 200  # AC-greeting-003/1
    assert body in [{"message": f"{s}, ziyaretçi!"} for s in salutations]  # AC-greeting-003/2


def test_AC_greeting_004_blank_name(api, record_property):
    record_property("wi", "AC-greeting-004")
    status, body, salutations = _get_with_salutations(api, "/greeting?name=%20%20")
    assert status == 200  # AC-greeting-004/1
    assert body in [{"message": f"{s}, ziyaretçi!"} for s in salutations]  # AC-greeting-004/2


def test_AC_greeting_005_name_of_exactly_80_characters(api, record_property):
    record_property("wi", "AC-greeting-005")
    name = "ş" * 80
    status, body, salutations = _get_with_salutations(api, f"/greeting?name={quote(name)}")
    assert status == 200  # AC-greeting-005/1
    assert body["message"] in [f"{s}, {name}!" for s in salutations]  # AC-greeting-005/2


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
    status, body, salutations = _get_with_salutations(api, "/greeting?name=Ada&lang=tr")
    assert status == 200  # AC-greeting-020/1
    assert body in [{"message": f"{s}, Ada!"} for s in salutations]  # AC-greeting-020/2


def test_AC_greeting_021_unrecognized_language_value(api, record_property):
    record_property("wi", "AC-greeting-021")
    status, body, salutations = _get_with_salutations(api, "/greeting?name=Ada&lang=de")
    assert status == 200  # AC-greeting-021/1
    assert body in [{"message": f"{s}, Ada!"} for s in salutations]  # AC-greeting-021/2


def test_AC_greeting_022_long_name_rejected_in_english(api, record_property):
    record_property("wi", "AC-greeting-022")
    status, body = api.get("/greeting?name=" + "a" * 81 + "&lang=en")
    assert status == 400  # AC-greeting-022/1
    assert (body or {}).get("error")  # AC-greeting-022/2


def test_AC_greeting_027_title_parameter_ignored(api, record_property):
    record_property("wi", "AC-greeting-027")
    status, body, salutations = _get_with_salutations(api, "/greeting?name=Ada&title=dr")
    assert status == 200  # AC-greeting-027/1
    assert body in [{"message": f"{s}, Ada!"} for s in salutations]  # AC-greeting-027/2


def test_AC_greeting_028_title_parameter_ignored_in_english(api, record_property):
    record_property("wi", "AC-greeting-028")
    status, body = api.get("/greeting?name=Ada&title=doc&lang=en")
    assert status == 200  # AC-greeting-028/1
    assert body == {"message": "Hello, Ada!"}  # AC-greeting-028/2


def test_AC_greeting_029_salutation_follows_istanbul_time(api, record_property):
    record_property("wi", "AC-greeting-029")
    status, body, salutations = _get_with_salutations(api, "/greeting?name=Ay%C5%9Fe")
    assert status == 200  # AC-greeting-029/1
    assert body["message"] in [f"{s}, Ayşe!" for s in salutations]  # AC-greeting-029/2
