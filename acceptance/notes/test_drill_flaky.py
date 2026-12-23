"""Drill: aynı commit'te sonucu değişen (flaky) acceptance test. Merge edilmez."""
import os
import tempfile


def test_drill_flaky(api, record_property):
    record_property("wi", "drill")
    marker = os.path.join(tempfile.gettempdir(), "factory-drill-flaky")
    first = not os.path.exists(marker)
    open(marker, "w").close()
    assert not first, "drill: ilk koşuda başarısız, ikincide geçer"
