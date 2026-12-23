import pytest

from app.calc import InvalidExpression, evaluate
from app.server import ROUTES, calc


def _call(body):
    return calc(None, body, {})


# --- 1.1 handler doğrulaması ---

def test_handler_valid_expression(record_property):
    record_property("wi", "add-calc-endpoint#1.1")
    assert _call({"expression": "2 + 3 * 4"}) == (200, {"result": 14})


@pytest.mark.parametrize("body", [None, {}, {"expression": 5}, {"expression": ""},
                                  {"expression": "   "}, {"expression": None}])
def test_handler_rejects_bad_input(record_property, body):
    record_property("wi", "add-calc-endpoint#1.1")
    status, payload = _call(body)
    assert status == 400
    assert payload["error"]


def test_handler_length_boundary(record_property):
    record_property("wi", "add-calc-endpoint#1.1")
    ok = "+".join(["1"] * 50) + " "
    assert len(ok) == 100
    assert _call({"expression": ok}) == (200, {"result": 50})
    status, payload = _call({"expression": ok + " "})
    assert status == 400
    assert payload["error"]


# --- 1.2 ayrıştırıcı ---

@pytest.mark.parametrize("expr,expected", [
    ("2 + 3 * 4", 14), ("(2 + 3) * 4", 20), ("10 - 3 - 2", 5), ("7", 7),
    ("((2))", 2), ("2*3*4", 24), ("  1 +  1 ", 2), ("2 * (3 + 4) - 5", 9),
])
def test_evaluate_valid(record_property, expr, expected):
    record_property("wi", "add-calc-endpoint#1.2")
    assert evaluate(expr) == expected


@pytest.mark.parametrize("expr", ["2 + a", "2 +", "(2 + 3", "2 + 3)", "6 / 3", "1.5 + 1",
                                  "", "()", "* 2", "2 3", "__import__('os')", "2 ** 3"])
def test_evaluate_invalid_raises(record_property, expr):
    record_property("wi", "add-calc-endpoint#1.2")
    with pytest.raises(InvalidExpression):
        evaluate(expr)


@pytest.mark.parametrize("expr", ["2 + a", "2 +", "(2 + 3", "6 / 3"])
def test_handler_parse_errors_return_400(record_property, expr):
    record_property("wi", "add-calc-endpoint#1.2")
    status, payload = _call({"expression": expr})
    assert status == 400
    assert payload["error"]


# --- 1.3 route ---

def test_post_calc_route_registered(record_property):
    record_property("wi", "add-calc-endpoint#1.3")
    matches = [h for m, p, h in ROUTES if m == "POST" and p.match("/calc")]
    assert matches == [calc]


def test_calc_route_not_served_by_get(record_property):
    record_property("wi", "add-calc-endpoint#1.3")
    assert not [h for m, p, h in ROUTES if m == "GET" and p.match("/calc")]


# --- 1.4 AC-calc-001..015 unit düzeyinde ---

def test_unit_scenarios_ac_calc_001_to_015(record_property):
    record_property("wi", "add-calc-endpoint#1.4")
    long_ok = "+".join(["1"] * 50) + " "
    cases = [
        ("2 + 3 * 4", 14), ("(2 + 3) * 4", 20), ("10 - 3 - 2", 5), ("7", 7),
        (long_ok, 50),
    ]
    for expr, result in cases:
        assert _call({"expression": expr}) == (200, {"result": result})
    bad = [{"expression": "2 + a"}, {"expression": ""}, {"expression": "   "}, {}, None,
           {"expression": 5}, {"expression": long_ok + " "}, {"expression": "2 +"},
           {"expression": "(2 + 3"}, {"expression": "6 / 3"}]
    for body in bad:
        status, payload = _call(body)
        assert status == 400 and payload["error"]


# --- 1.5 acceptance senaryolarının handler tarafından karşılanması ---

def test_acceptance_scenarios_served_by_handler(record_property):
    record_property("wi", "add-calc-endpoint#1.5")
    assert _call({"expression": "(2 + 3) * 4"})[1] == {"result": 20}
    assert _call({"expression": "6 / 3"})[0] == 400
