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


@pytest.mark.parametrize(
    ("path", "message"),
    [
        ("/greeting?name=Ada", "Merhaba, Ada!"),
        ("/greeting", "Merhaba, dünya!"),
        ("/greeting?name=", "Merhaba, dünya!"),
        ("/greeting?name=%20%20", "Merhaba, dünya!"),
    ],
)
def test_greeting_message(get, record_property, path, message):
    record_property("wi", "add-greeting#1.1")
    assert get(path) == (200, {"message": message})


def test_greeting_accepts_name_of_50_code_points(get, record_property):
    record_property("wi", "add-greeting#1.2")
    name = "ş" * 50
    assert get(f"/greeting?name={quote(name)}") == (200, {"message": f"Merhaba, {name}!"})


def test_greeting_rejects_name_of_51_code_points(get, record_property):
    record_property("wi", "add-greeting#1.2")
    status, body = get(f"/greeting?name={quote('ş' * 51)}")
    assert status == 400
    assert body.get("error")


def test_greeting_route_is_served_alongside_health(get, record_property):
    record_property("wi", "add-greeting#1.3")
    assert get("/health")[0] == 200
    assert get("/greeting")[0] == 200
