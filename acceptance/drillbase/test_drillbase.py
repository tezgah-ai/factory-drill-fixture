"""Drill."""


def test_AC_drillbase_001(api, record_property):
    record_property("wi", "AC-drillbase-001")
    status, _ = api.get("/drillbase")
    assert status == 200  # AC-drillbase-001/1
