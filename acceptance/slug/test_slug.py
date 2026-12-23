"""slug capability'sinin acceptance test'leri."""
from urllib.parse import quote


def _slug_path(text):
    return "/slug?text=" + quote(text, safe="")


def _has_error(body):
    return isinstance(body, dict) and bool(body.get("error"))


def test_AC_slug_001_simple(api, record_property):
    record_property("wi", "AC-slug-001")
    status, body = api.get(_slug_path("Merhaba Dünya"))
    assert status == 200  # AC-slug-001/1
    assert body == {"slug": "merhaba-dunya"}  # AC-slug-001/2


def test_AC_slug_002_separators_and_upper_turkish(api, record_property):
    record_property("wi", "AC-slug-002")
    status, body = api.get(_slug_path("Çok  Güzel -- Işık!"))
    assert status == 200  # AC-slug-002/1
    assert body == {"slug": "cok-guzel-isik"}  # AC-slug-002/2


def test_AC_slug_003_dotted_capital_i(api, record_property):
    record_property("wi", "AC-slug-003")
    status, body = api.get(_slug_path("İstanbul"))
    assert status == 200  # AC-slug-003/1
    assert body == {"slug": "istanbul"}  # AC-slug-003/2


def test_AC_slug_004_digits_kept(api, record_property):
    record_property("wi", "AC-slug-004")
    status, body = api.get(_slug_path("Not 42: ağaç"))
    assert status == 200  # AC-slug-004/1
    assert body == {"slug": "not-42-agac"}  # AC-slug-004/2


def test_AC_slug_005_missing_text(api, record_property):
    record_property("wi", "AC-slug-005")
    status, body = api.get("/slug")
    assert status == 400  # AC-slug-005/1
    assert _has_error(body)  # AC-slug-005/2


def test_AC_slug_006_empty_slug(api, record_property):
    record_property("wi", "AC-slug-006")
    status, body = api.get(_slug_path("!!!"))
    assert status == 400  # AC-slug-006/1
    assert _has_error(body)  # AC-slug-006/2


def test_AC_slug_007_empty_text(api, record_property):
    record_property("wi", "AC-slug-007")
    status, body = api.get("/slug?text=")
    assert status == 400  # AC-slug-007/1
    assert _has_error(body)  # AC-slug-007/2
