import json
import threading
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer

import pytest

from app import server
from app.server import greeting


def test_greeting_with_name(record_property):
    record_property("wi", "add-greeting#1.1")
    assert greeting(None, None, {"name": "Ada"}) == (200, {"message": "Merhaba, Ada!"})


def test_greeting_without_name(record_property):
    record_property("wi", "add-greeting#1.1")
    assert greeting(None, None, {}) == (200, {"message": "Merhaba, dünya!"})


def test_greeting_too_long_name_returns_400_with_error(record_property):
    record_property("wi", "add-greeting#1.1")
    status, payload = greeting(None, None, {"name": "a" * 51})
    assert status == 400
    assert "error" in payload


def test_greeting_route_is_registered(record_property):
    record_property("wi", "add-greeting#1.2")
    matches = [h for m, p, h in server.ROUTES if m == "GET" and p.match("/greeting")]
    assert matches == [greeting]
    assert not any(p.match("/greeting/x") for m, p, h in server.ROUTES if m == "GET" and h is greeting)


@pytest.mark.parametrize(
    "query,expected_status",
    [
        ({"name": "Ada"}, 200),
        ({}, 200),
        ({"name": "a" * 50}, 200),
        ({"name": "a" * 51}, 400),
    ],
)
def test_greeting_cases(record_property, query, expected_status):
    record_property("wi", "add-greeting#1.3")
    status, payload = greeting(None, None, query)
    assert status == expected_status
    if expected_status == 200:
        name = query.get("name", "dünya")
        assert payload == {"message": f"Merhaba, {name}!"}
    else:
        assert "error" in payload


def test_greeting_served_over_http(record_property):
    record_property("wi", "add-greeting#1.4")
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        base = f"http://127.0.0.1:{httpd.server_address[1]}"
        with urllib.request.urlopen(base + "/greeting?name=Ada", timeout=10) as resp:
            assert resp.status == 200
            assert json.loads(resp.read()) == {"message": "Merhaba, Ada!"}
        with pytest.raises(urllib.error.HTTPError) as exc:
            urllib.request.urlopen(base + "/greeting?name=" + "a" * 51, timeout=10)
        assert exc.value.code == 400
    finally:
        httpd.shutdown()
        httpd.server_close()
