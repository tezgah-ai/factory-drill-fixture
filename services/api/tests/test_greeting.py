import json
import threading
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer

import pytest

from app.server import Handler


@pytest.fixture
def base_url():
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{server.server_address[1]}"
    server.shutdown()
    server.server_close()
    thread.join()


def _get(url):
    try:
        with urllib.request.urlopen(url, timeout=10) as resp:
            return resp.status, json.loads(resp.read())
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read())


@pytest.mark.parametrize(
    "query, message",
    [
        ({"name": "Ada"}, "Merhaba, Ada!"),
        ({}, "Merhaba, dünya!"),
        ({"name": "ş" * 50}, "Merhaba, " + "ş" * 50 + "!"),
    ],
)
def test_greeting_handler_returns_message(record_property, query, message):
    record_property("wi", "add-greeting#1.1")
    from app.server import greeting

    status, payload = greeting(None, None, query)
    assert status == 200
    assert payload == {"message": message}


def test_greeting_handler_rejects_long_name(record_property):
    record_property("wi", "add-greeting#1.1")
    from app.server import greeting

    status, payload = greeting(None, None, {"name": "a" * 51})
    assert status == 400
    assert "error" in payload


def test_get_greeting_is_routed(record_property, base_url):
    record_property("wi", "add-greeting#1.2")
    status, payload = _get(f"{base_url}/greeting?name=Ada")
    assert status == 200
    assert payload == {"message": "Merhaba, Ada!"}
