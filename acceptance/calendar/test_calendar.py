"""calendar capability'sinin acceptance test'leri."""


def _has_error(body):
    return isinstance(body, dict) and bool(body.get("error"))


def test_AC_calendar_001_divisible_by_4(api, record_property):
    record_property("wi", "AC-calendar-001")
    status, body = api.get("/calendar/leap?year=2024")
    assert status == 200  # AC-calendar-001/1
    assert body == {"year": 2024, "leap": True}  # AC-calendar-001/2


def test_AC_calendar_002_not_divisible_by_4(api, record_property):
    record_property("wi", "AC-calendar-002")
    status, body = api.get("/calendar/leap?year=2023")
    assert status == 200  # AC-calendar-002/1
    assert body == {"year": 2023, "leap": False}  # AC-calendar-002/2


def test_AC_calendar_003_century_not_leap(api, record_property):
    record_property("wi", "AC-calendar-003")
    status, body = api.get("/calendar/leap?year=1900")
    assert status == 200  # AC-calendar-003/1
    assert body == {"year": 1900, "leap": False}  # AC-calendar-003/2


def test_AC_calendar_004_divisible_by_400(api, record_property):
    record_property("wi", "AC-calendar-004")
    status, body = api.get("/calendar/leap?year=2000")
    assert status == 200  # AC-calendar-004/1
    assert body == {"year": 2000, "leap": True}  # AC-calendar-004/2


def test_AC_calendar_005_lower_bound(api, record_property):
    record_property("wi", "AC-calendar-005")
    status, body = api.get("/calendar/leap?year=1")
    assert status == 200  # AC-calendar-005/1
    assert body == {"year": 1, "leap": False}  # AC-calendar-005/2


def test_AC_calendar_006_upper_bound(api, record_property):
    record_property("wi", "AC-calendar-006")
    status, body = api.get("/calendar/leap?year=9999")
    assert status == 200  # AC-calendar-006/1
    assert body == {"year": 9999, "leap": False}  # AC-calendar-006/2


def test_AC_calendar_007_missing_year(api, record_property):
    record_property("wi", "AC-calendar-007")
    status, body = api.get("/calendar/leap")
    assert status == 400  # AC-calendar-007/1
    assert _has_error(body)  # AC-calendar-007/2


def test_AC_calendar_008_non_integer_year(api, record_property):
    record_property("wi", "AC-calendar-008")
    status, body = api.get("/calendar/leap?year=abc")
    assert status == 400  # AC-calendar-008/1
    assert _has_error(body)  # AC-calendar-008/2


def test_AC_calendar_009_below_range(api, record_property):
    record_property("wi", "AC-calendar-009")
    status, body = api.get("/calendar/leap?year=0")
    assert status == 400  # AC-calendar-009/1
    assert _has_error(body)  # AC-calendar-009/2


def test_AC_calendar_010_above_range(api, record_property):
    record_property("wi", "AC-calendar-010")
    status, body = api.get("/calendar/leap?year=10000")
    assert status == 400  # AC-calendar-010/1
    assert _has_error(body)  # AC-calendar-010/2


def test_AC_calendar_011_empty_year(api, record_property):
    record_property("wi", "AC-calendar-011")
    status, body = api.get("/calendar/leap?year=")
    assert status == 400  # AC-calendar-011/1
    assert _has_error(body)  # AC-calendar-011/2
