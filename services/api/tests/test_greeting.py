import json
import threading
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer
from urllib.parse import quote

import pytest

from app.server import Handler


@pytest.fixture
def get():
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    def _get(path):
        conn = HTTPConnection("127.0.0.1", server.server_address[1], timeout=10)
        try:
            conn.request("GET", path)
            resp = conn.getresponse()
            return resp.status, json.loads(resp.read())
        finally:
            conn.close()

    yield _get
    server.shutdown()
    server.server_close()
    thread.join()


def test_greeting_uses_name_or_default(get, record_property):
    record_property("wi", "add-greeting#1.1")
    assert get("/greeting?name=Ada") == (200, {"message": "Merhaba, Ada!"})
    assert get("/greeting") == (200, {"message": "Merhaba, dünya!"})
    assert get("/greeting?name=") == (200, {"message": "Merhaba, dünya!"})


def test_greeting_limits_name_to_50_characters(get, record_property):
    record_property("wi", "add-greeting#1.2")
    longest = "ğ" * 50
    assert get(f"/greeting?name={quote(longest)}") == (200, {"message": f"Merhaba, {longest}!"})
    status, body = get(f"/greeting?name={quote(longest + 'ğ')}")
    assert status == 400
    assert "error" in body


def test_greeting_route_is_served_for_get(get, record_property):
    record_property("wi", "add-greeting#1.3")
    status, body = get("/greeting")
    assert status == 200
    assert "message" in body
