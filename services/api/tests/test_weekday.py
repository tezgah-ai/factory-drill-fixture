import pytest

from app.server import ROUTES, weekday


def _call(query):
    return weekday(None, None, query)


# --- 1.1 handler ---

@pytest.mark.parametrize("date,expected", [
    ("2024-02-29", "thursday"),
    ("2026-12-24", "thursday"),
    ("2000-01-01", "saturday"),
    ("2024-01-01", "monday"),
    ("2024-01-02", "tuesday"),
    ("2024-01-03", "wednesday"),
    ("2024-01-05", "friday"),
    ("2024-01-07", "sunday"),
])
def test_handler_weekday_values(record_property, date, expected):
    record_property("wi", "add-weekday-lookup#1.1")
    assert _call({"date": date}) == (200, {"date": date, "weekday": expected})


@pytest.mark.parametrize("query", [
    {}, None, {"date": ""}, {"date": "24.12.2026"}, {"date": "2023-02-29"},
    {"date": "2026-13-01"}, {"date": "0000-01-01"}, {"date": "2026-1-1"},
    {"date": "2026-12-32"}, {"date": "abc"}, {"date": "2026-12-24 "},
    {"date": "2026-12-24\n"},
])
def test_handler_rejects_bad_input(record_property, query):
    record_property("wi", "add-weekday-lookup#1.1")
    status, payload = _call(query)
    assert status == 400
    assert payload["error"]


# --- 1.2 route ---

def test_get_weekday_route_registered(record_property):
    record_property("wi", "add-weekday-lookup#1.2")
    matches = [h for m, p, h in ROUTES if m == "GET" and p.match("/calendar/weekday")]
    assert matches == [weekday]


def test_weekday_route_not_served_by_post(record_property):
    record_property("wi", "add-weekday-lookup#1.2")
    assert not [h for m, p, h in ROUTES if m == "POST" and p.match("/calendar/weekday")]


# --- 1.3 AC-calendar-012..020 unit düzeyinde ---

def test_unit_scenarios_ac_calendar_012_to_020(record_property):
    record_property("wi", "add-weekday-lookup#1.3")
    ok = [("2024-02-29", "thursday"), ("2026-12-24", "thursday"), ("2000-01-01", "saturday")]
    for date, name in ok:
        assert _call({"date": date}) == (200, {"date": date, "weekday": name})
    for query in [{}, {"date": ""}, {"date": "24.12.2026"}, {"date": "2023-02-29"},
                  {"date": "2026-13-01"}, {"date": "0000-01-01"}]:
        status, payload = _call(query)
        assert status == 400 and payload["error"]


# --- 1.4 acceptance senaryolarının handler tarafından karşılanması ---

def test_acceptance_scenarios_served_by_handler(record_property):
    record_property("wi", "add-weekday-lookup#1.4")
    assert _call({"date": "2000-01-01"})[1] == {"date": "2000-01-01", "weekday": "saturday"}
    assert _call({"date": "2023-02-29"})[0] == 400
