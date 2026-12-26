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
    """Uygulamayı boş bir portta çalıştırır; get(path) -> (status, json gövde)."""
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))

    def _get(path):
        url = f"http://127.0.0.1:{server.server_address[1]}{path}"
        try:
            with opener.open(url, timeout=5) as resp:
                return resp.status, json.loads(resp.read())
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read())

    yield _get
    server.shutdown()
    server.server_close()
    thread.join(timeout=5)


@pytest.mark.parametrize("path", ["/greeting", "/greeting?name="])
def test_greeting_without_name(get, record_property, path):
    record_property("wi", "add-greeting#1.1")
    assert get(path) == (200, {"message": "Merhaba, dünya!"})


@pytest.mark.parametrize("name", ["Ada", "  aDA  "])
def test_greeting_keeps_name_unchanged(get, record_property, name):
    record_property("wi", "add-greeting#1.1")
    assert get(f"/greeting?name={quote(name)}") == (200, {"message": f"Merhaba, {name}!"})


@pytest.mark.parametrize("char", ["a", "ş", "🙂"])
def test_greeting_name_length_limit_counts_code_points(get, record_property, char):
    record_property("wi", "add-greeting#1.2")
    status, body = get(f"/greeting?name={quote(char * 50)}")
    assert (status, body) == (200, {"message": f"Merhaba, {char * 50}!"})

    status, body = get(f"/greeting?name={quote(char * 51)}")
    assert status == 400
    assert "error" in body


def test_greeting_route_is_registered_for_get(get, record_property):
    record_property("wi", "add-greeting#1.3")
    status, _ = get("/greeting")
    assert status == 200
