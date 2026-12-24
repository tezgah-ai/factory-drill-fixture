import json
import threading
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from urllib.parse import quote

from app.server import ROUTES, Handler, greeting


def test_greeting_with_name(record_property):
    record_property("wi", "add-greeting#1.1")
    assert greeting(None, None, {"name": "Ada"}) == (200, {"message": "Merhaba, Ada!"})


def test_greeting_without_name(record_property):
    record_property("wi", "add-greeting#1.3")
    assert greeting(None, None, {}) == (200, {"message": "Merhaba, dünya!"})


def test_greeting_accepts_50_chars():
    name = "a" * 50
    status, body = greeting(None, None, {"name": name})
    assert status == 200
    assert body == {"message": f"Merhaba, {name}!"}


def test_greeting_rejects_51_chars():
    status, body = greeting(None, None, {"name": "a" * 51})
    assert status == 400
    assert "error" in body


def test_greeting_route_registered(record_property):
    record_property("wi", "add-greeting#1.2")
    matches = [h for m, p, h in ROUTES if m == "GET" and p.match("/greeting")]
    assert matches == [greeting]


def test_greeting_served_over_http(record_property):
    record_property("wi", "add-greeting#1.4")
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        base = f"http://127.0.0.1:{server.server_address[1]}"
        with urllib.request.urlopen(f"{base}/greeting?name=Ada", timeout=10) as resp:
            assert resp.status == 200
            assert json.loads(resp.read()) == {"message": "Merhaba, Ada!"}
        try:
            urllib.request.urlopen(f"{base}/greeting?name={quote('b' * 51)}", timeout=10)
            assert False, "400 bekleniyordu"
        except urllib.error.HTTPError as e:
            assert e.code == 400
    finally:
        server.shutdown()
        server.server_close()
