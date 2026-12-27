import json
import threading
import time
from datetime import datetime, timedelta, timezone
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer
from urllib.parse import quote

import pytest

from app import server as server_module
from app.server import Handler


@pytest.fixture(autouse=True)
def set_istanbul_time(monkeypatch):
    """Şimdiki zamanı sabitler; varsayılan İstanbul saatiyle 15:00'tir.

    Sözleşme: `app.server.utc_now()` parametre almaz, timezone-aware UTC `datetime` döner
    ve handler şimdiki zamanı her istekte bu addan okur.
    """

    def set_time(hour, minute=0):
        istanbul = datetime(2026, 1, 15, hour, minute, tzinfo=timezone(timedelta(hours=3)))
        now = istanbul.astimezone(timezone.utc)
        monkeypatch.setattr(server_module, "utc_now", lambda: now, raising=False)

    set_time(15)
    return set_time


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
    assert get("/greeting?name=Ada") == (200, {"message": "Selam, Ada!"})


@pytest.mark.parametrize("path", ["/greeting", "/greeting?name=", "/greeting?name=%20%20"])
def test_greeting_uses_default_name(get, record_property, path):
    record_property("wi", "update-greeting-defaults#1.1")
    assert get(path) == (200, {"message": "Selam, ziyaretçi!"})


@pytest.mark.parametrize("length", [51, 80])
def test_greeting_accepts_name_up_to_80_code_points(get, record_property, length):
    record_property("wi", "update-greeting-defaults#1.2")
    name = "ş" * length
    assert get(f"/greeting?name={quote(name)}") == (200, {"message": f"Selam, {name}!"})


@pytest.mark.parametrize("char", ["ş", " "])
def test_greeting_rejects_name_of_81_code_points(get, record_property, char):
    record_property("wi", "update-greeting-defaults#1.2")
    status, body = get(f"/greeting?name={quote(char * 81)}")
    assert status == 400
    assert "80" in body.get("error", "")


@pytest.mark.parametrize("value", ["dr", "av", "prof", "doc", "muh", "DR"])
@pytest.mark.parametrize("lang_query, salutation", [("", "Selam"), ("&lang=en", "Hello")])
def test_greeting_ignores_title(get, record_property, lang_query, salutation, value):
    record_property("wi", "remove-greeting-title#1.1")
    assert get(f"/greeting?name=Ada&title={value}{lang_query}") == (200, {"message": f"{salutation}, Ada!"})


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
    assert get(f"/greeting?name=Ada&lang={lang}") == (200, {"message": "Selam, Ada!"})


@pytest.mark.parametrize("char", ["ş", " "])
def test_greeting_length_limit_and_error_are_same_in_both_languages(get, record_property, char):
    record_property("wi", "add-english-greeting#1.4")
    name = "ş" * 80
    assert get(f"/greeting?name={quote(name)}&title=prof&lang=en") == (
        200,
        {"message": f"Hello, {name}!"},
    )
    path = f"/greeting?name={quote(char * 81)}"
    status, body = get(f"{path}&lang=en")
    assert status == 400
    assert (status, body) == get(path)


@pytest.mark.parametrize("lang_query, salutation", [("", "Selam"), ("&lang=en", "Hello")])
def test_greeting_keeps_name_length_limit_when_title_is_sent(get, record_property, lang_query, salutation):
    record_property("wi", "remove-greeting-title#1.2")
    name = "ş" * 80
    assert get(f"/greeting?name={quote(name)}&title=prof{lang_query}") == (200, {"message": f"{salutation}, {name}!"})
    status, body = get(f"/greeting?name={quote(name + 'ş')}&title=prof{lang_query}")
    assert status == 400
    assert "80" in body.get("error", "")


@pytest.mark.parametrize(
    "lang_query, salutation, default_name",
    [
        ("", "Selam", "ziyaretçi"),
        ("&lang=de", "Selam", "ziyaretçi"),
        ("&lang=en", "Hello", "visitor"),
        ("&lang=EN", "Hello", "visitor"),
    ],
)
def test_greeting_keeps_default_name_and_language_when_title_is_sent(
    get, record_property, lang_query, salutation, default_name
):
    record_property("wi", "remove-greeting-title#1.2")
    for name_query in ["", "name=&", "name=%20%20&"]:
        path = f"/greeting?{name_query}title=dr{lang_query}"
        assert get(path) == (200, {"message": f"{salutation}, {default_name}!"})
    assert get(f"/greeting?name=Ada&title=dr{lang_query}") == (200, {"message": f"{salutation}, Ada!"})


@pytest.mark.parametrize(
    "hour, query, message",
    [
        (15, "?name=Ada", "Selam, Ada!"),
        (15, "", "Selam, ziyaretçi!"),
        (8, "?name=Ada", "Günaydın, Ada!"),
        (15, "?name=Ada&lang=en", "Hello, Ada!"),
    ],
    ids=["name", "default-name", "morning", "english"],
)
def test_greeting_uses_selam_as_turkish_salutation(
    get, record_property, set_istanbul_time, hour, query, message
):
    record_property("wi", "update-greeting-salutation#1.1")
    set_istanbul_time(hour)
    assert get(f"/greeting{query}") == (200, {"message": message})


@pytest.mark.parametrize("hour, minute", [(4, 59), (12, 0)])
def test_greeting_says_selam_next_to_morning_boundaries(get, record_property, set_istanbul_time, hour, minute):
    record_property("wi", "update-greeting-salutation#1.2")
    set_istanbul_time(hour, minute)
    assert get("/greeting") == (200, {"message": "Selam, ziyaretçi!"})


def test_greeting_route_is_served_alongside_health(get, record_property):
    record_property("wi", "add-greeting#1.3")
    assert get("/health")[0] == 200
    assert get("/greeting")[0] == 200


@pytest.mark.parametrize("server_tz", ["UTC0", "XXX+08", "XXX-12"])
def test_greeting_uses_istanbul_time_regardless_of_server_timezone(
    get, record_property, set_istanbul_time, monkeypatch, server_tz
):
    record_property("wi", "add-morning-greeting#1.1")
    set_istanbul_time(8)
    try:
        with monkeypatch.context() as patch:
            patch.setenv("TZ", server_tz)
            time.tzset()
            assert get("/greeting?name=Ada") == (200, {"message": "Günaydın, Ada!"})
    finally:
        time.tzset()


def test_greeting_reads_current_time_on_each_request(get, record_property, set_istanbul_time):
    record_property("wi", "add-morning-greeting#1.2")
    set_istanbul_time(9)
    assert get("/greeting?name=Ada") == (200, {"message": "Günaydın, Ada!"})
    set_istanbul_time(14)
    assert get("/greeting?name=Ada") == (200, {"message": "Selam, Ada!"})


@pytest.mark.parametrize("hour, minute", [(0, 0), (13, 0), (18, 0), (23, 59)])
def test_greeting_says_selam_outside_morning(get, record_property, set_istanbul_time, hour, minute):
    record_property("wi", "add-morning-greeting#1.3")
    set_istanbul_time(hour, minute)
    assert get("/greeting?name=Ada") == (200, {"message": "Selam, Ada!"})


@pytest.mark.parametrize(
    "hour, minute, salutation",
    [(4, 59, "Selam"), (5, 0, "Günaydın"), (11, 59, "Günaydın"), (12, 0, "Selam")],
)
def test_greeting_morning_boundaries(get, record_property, set_istanbul_time, hour, minute, salutation):
    record_property("wi", "add-morning-greeting#1.4")
    set_istanbul_time(hour, minute)
    assert get("/greeting?name=Ada") == (200, {"message": f"{salutation}, Ada!"})


@pytest.mark.parametrize(
    "query, message",
    [
        ("", "Günaydın, ziyaretçi!"),
        ("?name=", "Günaydın, ziyaretçi!"),
        ("?name=%20%20", "Günaydın, ziyaretçi!"),
        ("?name=Ada&lang=en", "Hello, Ada!"),
    ],
)
def test_greeting_in_the_morning_without_name_and_in_english(
    get, record_property, set_istanbul_time, query, message
):
    record_property("wi", "add-morning-greeting#1.5")
    set_istanbul_time(8)
    assert get(f"/greeting{query}") == (200, {"message": message})


@pytest.mark.parametrize(
    "query, name",
    [
        (f"name={quote('ş' * 80)}", "ş" * 80),
        ("name=Ada&lang=tr", "Ada"),
        ("name=Ada&lang=de", "Ada"),
        ("name=Ada&title=dr", "Ada"),
    ],
    ids=["name-80", "lang-tr", "lang-de", "title-dr"],
)
def test_greeting_says_gunaydin_in_the_morning_for_turkish_requests(
    get, record_property, set_istanbul_time, query, name
):
    record_property("wi", "add-morning-greeting#1.1")
    set_istanbul_time(8)
    assert get(f"/greeting?{query}") == (200, {"message": f"Günaydın, {name}!"})
