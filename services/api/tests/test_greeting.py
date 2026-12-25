import http.client
import json
import threading
from http.server import ThreadingHTTPServer
from urllib.parse import quote

import pytest

from app.server import Handler


@pytest.fixture
def get():
    """Handler'ı boş bir portta çalıştırır; get(path) -> (status, json gövde)."""
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    def request(path):
        conn = http.client.HTTPConnection("127.0.0.1", server.server_address[1], timeout=10)
        try:
            conn.request("GET", path)
            resp = conn.getresponse()
            return resp.status, json.loads(resp.read())
        finally:
            conn.close()

    yield request
    server.shutdown()
    server.server_close()
    thread.join()


@pytest.mark.parametrize(
    "path, message",
    [
        ("/greeting", "Merhaba, dünya!"),
        ("/greeting?name=", "Merhaba, dünya!"),
        ("/greeting?name=Ada", "Merhaba, Ada!"),
        (f"/greeting?name={quote('  aDA  lovelace ')}", "Merhaba,   aDA  lovelace !"),
    ],
)
def test_greeting_message(get, record_property, path, message):
    record_property("wi", "add-greeting#1.1")
    assert get(path) == (200, {"message": message})


@pytest.mark.parametrize("name", ["a" * 51, "ş" * 51])
def test_name_longer_than_50_characters_is_rejected(get, record_property, name):
    record_property("wi", "add-greeting#1.2")
    status, body = get(f"/greeting?name={quote(name)}")
    assert status == 400
    assert "error" in body


@pytest.mark.parametrize("name", ["a" * 50, "ş" * 50])
def test_length_limit_applies_to_decoded_name(get, record_property, name):
    record_property("wi", "add-greeting#1.2")
    assert get(f"/greeting?name={quote(name)}") == (200, {"message": f"Merhaba, {name}!"})


def test_greeting_route_is_served_alongside_health(get, record_property):
    record_property("wi", "add-greeting#1.3")
    greeting_status, _ = get("/greeting")
    health_status, _ = get("/health")
    assert (greeting_status, health_status) == (200, 200)
