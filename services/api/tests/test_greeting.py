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


@pytest.mark.parametrize(
    "value, title",
    [
        ("dr", "Dr."),
        ("av", "Av."),
        ("prof", "Prof. Dr."),
        ("doc", "Doç. Dr."),
        ("Dr", "Dr."),
        ("AV", "Av."),
        ("PrOf", "Prof. Dr."),
        ("DOC", "Doç. Dr."),
    ],
)
def test_greeting_maps_title_case_insensitively(get, record_property, value, title):
    record_property("wi", "add-greeting-title#1.1")
    assert get(f"/greeting?name=Ada&title={value}") == (200, {"message": f"Merhaba, {title} Ada!"})


@pytest.mark.parametrize("value", ["kaptan", "dr.", " dr", "dr ", ""])
def test_greeting_ignores_unrecognized_title(get, record_property, value):
    record_property("wi", "add-greeting-title#1.1")
    assert get("/greeting?name=Ada&title=dr") == (200, {"message": "Merhaba, Dr. Ada!"})
    assert get(f"/greeting?name=Ada&title={quote(value)}") == (200, {"message": "Merhaba, Ada!"})


@pytest.mark.parametrize("query", ["title=dr", "name=&title=dr", "name=%20%20&title=dr"])
def test_greeting_adds_title_only_when_name_is_given(get, record_property, query):
    record_property("wi", "add-greeting-title#1.2")
    assert get("/greeting?name=Ada&title=dr") == (200, {"message": "Merhaba, Dr. Ada!"})
    assert get(f"/greeting?{query}") == (200, {"message": "Merhaba, ziyaretçi!"})


def test_greeting_length_limit_applies_to_name_only(get, record_property):
    record_property("wi", "add-greeting-title#1.2")
    name = "ş" * 80
    assert get(f"/greeting?name={quote(name)}&title=prof") == (200, {"message": f"Merhaba, Prof. Dr. {name}!"})
    assert get(f"/greeting?name={quote(name + 'ş')}&title=prof")[0] == 400


@pytest.mark.parametrize("lang", ["en", "EN", "En", "eN"])
def test_greeting_reads_lang_case_insensitively(get, record_property, lang):
    record_property("wi", "add-english-greeting#1.1")
    assert get(f"/greeting?name=Ada&lang={lang}") == (200, {"message": "Hello, Ada!"})


@pytest.mark.parametrize("query", ["lang=en", "name=&lang=en", "name=%20%20&lang=en"])
def test_greeting_uses_english_default_name(get, record_property, query):
    record_property("wi", "add-english-greeting#1.2")
    assert get(f"/greeting?{query}") == (200, {"message": "Hello, visitor!"})


@pytest.mark.parametrize("lang", ["tr", "de", "english", "", "%20en", "en%20"])
def test_greeting_stays_turkish_for_other_lang_values(get, record_property, lang):
    record_property("wi", "add-english-greeting#1.2")
    assert get("/greeting?name=Ada&lang=en") == (200, {"message": "Hello, Ada!"})
    assert get(f"/greeting?name=Ada&lang={lang}") == (200, {"message": "Merhaba, Ada!"})


@pytest.mark.parametrize(
    "value, title",
    [("dr", "Dr."), ("av", "Av."), ("prof", "Prof. Dr."), ("doc", "Doç. Dr."), ("DOC", "Doç. Dr.")],
)
def test_greeting_adds_title_to_english_message(get, record_property, value, title):
    record_property("wi", "add-english-greeting#1.3")
    assert get(f"/greeting?name=Ada&title={value}&lang=en") == (200, {"message": f"Hello, {title} Ada!"})


@pytest.mark.parametrize(
    "query, message",
    [
        ("name=Ada&title=kaptan", "Hello, Ada!"),
        ("title=dr", "Hello, visitor!"),
        ("name=%20%20&title=dr", "Hello, visitor!"),
    ],
)
def test_greeting_applies_title_rules_to_english_message(get, record_property, query, message):
    record_property("wi", "add-english-greeting#1.3")
    assert get(f"/greeting?{query}&lang=en") == (200, {"message": message})


@pytest.mark.parametrize("char", ["ş", " "])
def test_greeting_length_limit_and_error_are_same_in_both_languages(get, record_property, char):
    record_property("wi", "add-english-greeting#1.4")
    name = "ş" * 80
    assert get(f"/greeting?name={quote(name)}&title=prof&lang=en") == (
        200,
        {"message": f"Hello, Prof. Dr. {name}!"},
    )
    path = f"/greeting?name={quote(char * 81)}"
    status, body = get(f"{path}&lang=en")
    assert status == 400
    assert (status, body) == get(path)


@pytest.mark.parametrize("value", ["muh", "MUH", "Muh"])
def test_greeting_maps_engineer_title_case_insensitively(get, record_property, value):
    record_property("wi", "add-engineer-title#1.1")
    assert get(f"/greeting?name=Ada&title={value}") == (200, {"message": "Merhaba, Müh. Ada!"})


@pytest.mark.parametrize(
    "value, message",
    [
        ("dr", "Merhaba, Dr. Ada!"),
        ("av", "Merhaba, Av. Ada!"),
        ("prof", "Merhaba, Prof. Dr. Ada!"),
        ("doc", "Merhaba, Doç. Dr. Ada!"),
        ("müh", "Merhaba, Ada!"),
        ("MÜH", "Merhaba, Ada!"),
        ("muhendis", "Merhaba, Ada!"),
    ],
)
def test_greeting_keeps_other_title_values_unchanged(get, record_property, value, message):
    record_property("wi", "add-engineer-title#1.2")
    assert get("/greeting?name=Ada&title=muh") == (200, {"message": "Merhaba, Müh. Ada!"})
    assert get(f"/greeting?name=Ada&title={quote(value)}") == (200, {"message": message})


def test_greeting_route_is_served_alongside_health(get, record_property):
    record_property("wi", "add-greeting#1.3")
    assert get("/health")[0] == 200
    assert get("/greeting")[0] == 200
