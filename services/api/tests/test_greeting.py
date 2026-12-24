import json
import threading
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer

from app.server import ROUTES, Handler, greeting


def test_greeting_with_name(record_property):
    record_property("wi", "add-greeting#1.1")
    assert greeting(None, None, {"name": "Ada"}) == (200, {"message": "Merhaba, Ada!"})


def test_greeting_without_name(record_property):
    record_property("wi", "add-greeting#1.1")
    assert greeting(None, None, {}) == (200, {"message": "Merhaba, dünya!"})


def test_greeting_name_of_50_chars_accepted(record_property):
    record_property("wi", "add-greeting#1.3")
    name = "b" * 50
    assert greeting(None, None, {"name": name}) == (200, {"message": f"Merhaba, {name}!"})


def test_greeting_name_of_51_chars_rejected(record_property):
    record_property("wi", "add-greeting#1.3")
    status, payload = greeting(None, None, {"name": "b" * 51})
    assert status == 400
    assert "error" in payload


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
        url = f"http://127.0.0.1:{server.server_address[1]}/greeting?name=Ada"
        with urllib.request.urlopen(url, timeout=10) as resp:
            assert resp.status == 200
            assert json.loads(resp.read()) == {"message": "Merhaba, Ada!"}
    finally:
        server.shutdown()
        server.server_close()
