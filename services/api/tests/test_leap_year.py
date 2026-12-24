import pytest

from app.server import ROUTES, leap


def _call(query):
    return leap(None, None, query)


# --- 1.1 handler ---

@pytest.mark.parametrize("year,expected", [
    (2024, True), (2023, False), (1900, False), (2000, True),
    (1, False), (9999, False), (4, True), (100, False), (400, True),
])
def test_handler_leap_values(record_property, year, expected):
    record_property("wi", "add-leap-year-check#1.1")
    assert _call({"year": str(year)}) == (200, {"year": year, "leap": expected})


@pytest.mark.parametrize("query", [
    {}, None, {"year": ""}, {"year": "abc"}, {"year": "0"}, {"year": "10000"},
    {"year": "-5"}, {"year": "2.5"}, {"year": "+2024"}, {"year": "²"},
])
def test_handler_rejects_bad_input(record_property, query):
    record_property("wi", "add-leap-year-check#1.1")
    status, payload = _call(query)
    assert status == 400
    assert payload["error"]


# --- 1.2 route ---

def test_get_leap_route_registered(record_property):
    record_property("wi", "add-leap-year-check#1.2")
    matches = [h for m, p, h in ROUTES if m == "GET" and p.match("/calendar/leap")]
    assert matches == [leap]


def test_leap_route_not_served_by_post(record_property):
    record_property("wi", "add-leap-year-check#1.2")
    assert not [h for m, p, h in ROUTES if m == "POST" and p.match("/calendar/leap")]


# --- 1.3 AC-calendar-001..011 unit düzeyinde ---

def test_unit_scenarios_ac_calendar_001_to_011(record_property):
    record_property("wi", "add-leap-year-check#1.3")
    ok = [(2024, True), (2023, False), (1900, False), (2000, True), (1, False), (9999, False)]
    for year, leap_flag in ok:
        assert _call({"year": str(year)}) == (200, {"year": year, "leap": leap_flag})
    for query in [{}, {"year": "abc"}, {"year": "0"}, {"year": "10000"}, {"year": ""}]:
        status, payload = _call(query)
        assert status == 400 and payload["error"]


# --- 1.4 acceptance senaryolarının handler tarafından karşılanması ---

def test_acceptance_scenarios_served_by_handler(record_property):
    record_property("wi", "add-leap-year-check#1.4")
    assert _call({"year": "2024"})[1] == {"year": 2024, "leap": True}
    assert _call({"year": "10000"})[0] == 400
