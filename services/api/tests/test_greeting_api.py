"""GET /greeting unit test'leri: handler'lar gerçek HTTP üzerinden, yerel bir server'da denenir."""
import json
import threading
import urllib.error
import urllib.request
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
        url = f"http://127.0.0.1:{server.server_address[1]}{path}"
        try:
            with urllib.request.urlopen(url, timeout=10) as resp:
                return resp.status, json.loads(resp.read())
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read())

    yield _get
    server.shutdown()
    server.server_close()
    thread.join()


@pytest.mark.parametrize(
    "path, message",
    [
        ("/greeting?name=Ada", "Merhaba, Ada!"),
        ("/greeting", "Merhaba, dünya!"),
        ("/greeting?name=", "Merhaba, dünya!"),
    ],
)
def test_greeting_message(get, record_property, path, message):
    record_property("wi", "add-greeting#1.1")
    assert get(path) == (200, {"message": message})


@pytest.mark.parametrize("char", ["a", "ş"])
def test_name_longer_than_50_chars_is_rejected(get, record_property, char):
    record_property("wi", "add-greeting#1.2")
    status, body = get("/greeting?name=" + quote(char * 51))
    assert status == 400
    assert "error" in body


def test_greeting_route_is_served(get, record_property):
    record_property("wi", "add-greeting#1.3")
    status, _ = get("/greeting")
    assert status == 200


@pytest.mark.parametrize("char", ["a", "ş"])
def test_name_of_50_chars_is_accepted(get, record_property, char):
    record_property("wi", "add-greeting#1.4")
    name = char * 50
    assert get("/greeting?name=" + quote(name)) == (200, {"message": f"Merhaba, {name}!"})
