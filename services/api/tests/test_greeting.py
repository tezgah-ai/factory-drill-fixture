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

    def request(path):
        conn = HTTPConnection("127.0.0.1", server.server_address[1], timeout=10)
        try:
            conn.request("GET", path)
            response = conn.getresponse()
            return response.status, json.loads(response.read())
        finally:
            conn.close()

    yield request
    server.shutdown()
    server.server_close()
    thread.join()


def test_greeting_message(get, record_property):
    record_property("wi", "add-greeting#1.1")
    assert get("/greeting?name=Ada") == (200, {"message": "Merhaba, Ada!"})


@pytest.mark.parametrize("path", ["/greeting", "/greeting?name=", "/greeting?name=%20%20"])
def test_greeting_uses_default_name(get, record_property, path):
    record_property("wi", "update-greeting-defaults#1.1")
    assert get(path) == (200, {"message": "Merhaba, ziyaretçi!"})


@pytest.mark.parametrize("length", [51, 80])
def test_greeting_accepts_name_up_to_80_code_points(get, record_property, length):
    record_property("wi", "update-greeting-defaults#1.2")
    name = "ş" * length
    assert get(f"/greeting?name={quote(name)}") == (200, {"message": f"Merhaba, {name}!"})


@pytest.mark.parametrize("char", ["ş", " "])
def test_greeting_rejects_name_of_81_code_points(get, record_property, char):
    record_property("wi", "update-greeting-defaults#1.2")
    status, body = get(f"/greeting?name={quote(char * 81)}")
    assert status == 400
    assert "80" in body.get("error", "")


def test_greeting_route_is_served_alongside_health(get, record_property):
    record_property("wi", "add-greeting#1.3")
    assert get("/health")[0] == 200
    assert get("/greeting")[0] == 200
