"""calc capability'sinin acceptance test'leri."""


def _has_error(body):
    return isinstance(body, dict) and bool(body.get("error"))


def test_AC_calc_001_precedence(api, record_property):
    record_property("wi", "AC-calc-001")
    status, body = api.post("/calc", {"expression": "2 + 3 * 4"})
    assert status == 200  # AC-calc-001/1
    assert body == {"result": 14}  # AC-calc-001/2


def test_AC_calc_002_parentheses(api, record_property):
    record_property("wi", "AC-calc-002")
    status, body = api.post("/calc", {"expression": "(2 + 3) * 4"})
    assert status == 200  # AC-calc-002/1
    assert body == {"result": 20}  # AC-calc-002/2


def test_AC_calc_003_left_to_right(api, record_property):
    record_property("wi", "AC-calc-003")
    status, body = api.post("/calc", {"expression": "10 - 3 - 2"})
    assert status == 200  # AC-calc-003/1
    assert body == {"result": 5}  # AC-calc-003/2


def test_AC_calc_004_single_number(api, record_property):
    record_property("wi", "AC-calc-004")
    status, body = api.post("/calc", {"expression": "7"})
    assert status == 200  # AC-calc-004/1
    assert body == {"result": 7}  # AC-calc-004/2


def test_AC_calc_005_disallowed_char(api, record_property):
    record_property("wi", "AC-calc-005")
    status, body = api.post("/calc", {"expression": "2 + a"})
    assert status == 400  # AC-calc-005/1
    assert _has_error(body)  # AC-calc-005/2


def test_AC_calc_006_empty(api, record_property):
    record_property("wi", "AC-calc-006")
    status, body = api.post("/calc", {"expression": ""})
    assert status == 400  # AC-calc-006/1
    assert _has_error(body)  # AC-calc-006/2


def test_AC_calc_007_whitespace_only(api, record_property):
    record_property("wi", "AC-calc-007")
    status, body = api.post("/calc", {"expression": "   "})
    assert status == 400  # AC-calc-007/1
    assert _has_error(body)  # AC-calc-007/2


def test_AC_calc_008_missing_field(api, record_property):
    record_property("wi", "AC-calc-008")
    status, body = api.post("/calc", {})
    assert status == 400  # AC-calc-008/1
    assert _has_error(body)  # AC-calc-008/2


def test_AC_calc_009_no_body(api, record_property):
    record_property("wi", "AC-calc-009")
    status, body = api.post("/calc", None)
    assert status == 400  # AC-calc-009/1
    assert _has_error(body)  # AC-calc-009/2


def test_AC_calc_010_not_string(api, record_property):
    record_property("wi", "AC-calc-010")
    status, body = api.post("/calc", {"expression": 5})
    assert status == 400  # AC-calc-010/1
    assert _has_error(body)  # AC-calc-010/2


def test_AC_calc_011_exactly_100_chars(api, record_property):
    record_property("wi", "AC-calc-011")
    expression = "+".join(["1"] * 50) + " "
    assert len(expression) == 100
    status, body = api.post("/calc", {"expression": expression})
    assert status == 200  # AC-calc-011/1
    assert body == {"result": 50}  # AC-calc-011/2


def test_AC_calc_012_101_chars(api, record_property):
    record_property("wi", "AC-calc-012")
    expression = "+".join(["1"] * 50) + "  "
    assert len(expression) == 101
    status, body = api.post("/calc", {"expression": expression})
    assert status == 400  # AC-calc-012/1
    assert _has_error(body)  # AC-calc-012/2


def test_AC_calc_013_unparsable(api, record_property):
    record_property("wi", "AC-calc-013")
    status, body = api.post("/calc", {"expression": "2 +"})
    assert status == 400  # AC-calc-013/1
    assert _has_error(body)  # AC-calc-013/2


def test_AC_calc_014_unbalanced_paren(api, record_property):
    record_property("wi", "AC-calc-014")
    status, body = api.post("/calc", {"expression": "(2 + 3"})
    assert status == 400  # AC-calc-014/1
    assert _has_error(body)  # AC-calc-014/2


def test_AC_calc_015_division_out_of_scope(api, record_property):
    record_property("wi", "AC-calc-015")
    status, body = api.post("/calc", {"expression": "6 / 3"})
    assert status == 400  # AC-calc-015/1
    assert _has_error(body)  # AC-calc-015/2

# drill
