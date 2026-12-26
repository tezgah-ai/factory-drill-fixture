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
    # Ortamdaki proxy ayarları yerel isteği etkilemesin.
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))

    def _get(path):
        url = f"http://127.0.0.1:{server.server_address[1]}{path}"
        try:
            with opener.open(url, timeout=10) as resp:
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
def test_greeting_name_length_limit(get, record_property, char):
    record_property("wi", "add-greeting#1.2")
    longest = char * 50
    assert get(f"/greeting?name={quote(longest)}") == (200, {"message": f"Merhaba, {longest}!"})
    status, body = get(f"/greeting?name={quote(char * 51)}")
    assert status == 400
    assert "error" in body


def test_greeting_route_is_registered(get, record_property):
    record_property("wi", "add-greeting#1.3")
    status, _ = get("/greeting")
    assert status == 200
