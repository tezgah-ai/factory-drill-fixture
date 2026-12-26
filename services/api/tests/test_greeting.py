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
    assert get(f"/greeting?name={quote(name)}") == (200, {"message": f"Merhaba, Ş{name[1:]}!"})


@pytest.mark.parametrize("char", ["ş", " "])
def test_greeting_rejects_name_of_81_code_points(get, record_property, char):
    record_property("wi", "update-greeting-defaults#1.2")
    status, body = get(f"/greeting?name={quote(char * 81)}")
    assert status == 400
    assert "80" in body.get("error", "")


@pytest.mark.parametrize("value", ["dr", "av", "prof", "doc", "muh", "DR"])
@pytest.mark.parametrize("lang_query, salutation", [("", "Merhaba"), ("&lang=en", "Hello")])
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
    assert get(f"/greeting?name=Ada&lang={lang}") == (200, {"message": "Merhaba, Ada!"})


@pytest.mark.parametrize("char", ["ş", " "])
def test_greeting_length_limit_and_error_are_same_in_both_languages(get, record_property, char):
    record_property("wi", "add-english-greeting#1.4")
    name = "ş" * 80
    assert get(f"/greeting?name={quote(name)}&title=prof&lang=en") == (
        200,
        {"message": f"Hello, Ş{name[1:]}!"},
    )
    path = f"/greeting?name={quote(char * 81)}"
    status, body = get(f"{path}&lang=en")
    assert status == 400
    assert (status, body) == get(path)


@pytest.mark.parametrize("lang_query, salutation", [("", "Merhaba"), ("&lang=en", "Hello")])
def test_greeting_keeps_name_length_limit_when_title_is_sent(get, record_property, lang_query, salutation):
    record_property("wi", "remove-greeting-title#1.2")
    name = "ş" * 80
    assert get(f"/greeting?name={quote(name)}&title=prof{lang_query}") == (
        200,
        {"message": f"{salutation}, Ş{name[1:]}!"},
    )
    status, body = get(f"/greeting?name={quote(name + 'ş')}&title=prof{lang_query}")
    assert status == 400
    assert "80" in body.get("error", "")


@pytest.mark.parametrize(
    "lang_query, salutation, default_name",
    [
        ("", "Merhaba", "ziyaretçi"),
        ("&lang=de", "Merhaba", "ziyaretçi"),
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


def test_greeting_route_is_served_alongside_health(get, record_property):
    record_property("wi", "add-greeting#1.3")
    assert get("/health")[0] == 200
    assert get("/greeting")[0] == 200


@pytest.mark.parametrize(
    "name, expected",
    [
        ("ada", "Ada"),
        ("çağla", "Çağla"),
        ("ada lovelace", "Ada lovelace"),
        ("mcDonald", "McDonald"),
        ("aDA", "ADA"),
        ("  ada  ", "  Ada  "),
        ("\tada", "\tAda"),
        ("3ada", "3ada"),
        ("-ada", "-ada"),
    ],
)
@pytest.mark.parametrize("lang_query, salutation", [("", "Merhaba"), ("&lang=en", "Hello")])
def test_greeting_capitalizes_only_first_non_blank_character(
    get, record_property, lang_query, salutation, name, expected
):
    record_property("wi", "capitalize-greeting-name#1.1")
    assert get(f"/greeting?name={quote(name)}{lang_query}") == (200, {"message": f"{salutation}, {expected}!"})


@pytest.mark.parametrize(
    "name, lang_query, message",
    [
        ("ilker", "", "Merhaba, İlker!"),
        ("ışıl", "", "Merhaba, Işıl!"),
        (" ilker", "", "Merhaba,  İlker!"),
        ("ilker", "&lang=de", "Merhaba, İlker!"),
        ("ian", "&lang=en", "Hello, Ian!"),
        ("ian", "&lang=EN", "Hello, Ian!"),
        ("ışıl", "&lang=en", "Hello, Işıl!"),
    ],
)
def test_greeting_capitalizes_i_according_to_language(get, record_property, name, lang_query, message):
    record_property("wi", "capitalize-greeting-name#1.2")
    assert get(f"/greeting?name={quote(name)}{lang_query}") == (200, {"message": message})


@pytest.mark.parametrize("name", ["ß", "ßa", " ßa", "ﬁona"])
@pytest.mark.parametrize("lang_query, salutation", [("", "Merhaba"), ("&lang=en", "Hello")])
def test_greeting_keeps_character_without_single_uppercase(get, record_property, lang_query, salutation, name):
    record_property("wi", "capitalize-greeting-name#1.3")
    assert get(f"/greeting?name={quote(name)}{lang_query}") == (200, {"message": f"{salutation}, {name}!"})


@pytest.mark.parametrize(
    "lang_query, salutation, default_name",
    [("", "Merhaba", "ziyaretçi"), ("&lang=en", "Hello", "visitor")],
)
def test_greeting_keeps_length_limit_and_default_name_when_capitalizing(
    get, record_property, lang_query, salutation, default_name
):
    record_property("wi", "capitalize-greeting-name#1.4")
    for query in ["name=", "name=%20%20"]:
        assert get(f"/greeting?{query}{lang_query}") == (200, {"message": f"{salutation}, {default_name}!"})
    name = "ß" * 80
    assert get(f"/greeting?name={quote(name)}{lang_query}") == (200, {"message": f"{salutation}, {name}!"})
    status, body = get(f"/greeting?name={quote('a' * 81)}{lang_query}")
    assert status == 400
    assert "80" in body.get("error", "")


@pytest.mark.parametrize(
    "query, message",
    [
        ("name=ada", "Merhaba, Ada!"),
        ("name=ilker", "Merhaba, İlker!"),
        ("name=%C4%B1%C5%9F%C4%B1l", "Merhaba, Işıl!"),
        ("name=ada&lang=en", "Hello, Ada!"),
        ("name=ian&lang=en", "Hello, Ian!"),
        ("name=ada%20lovelace", "Merhaba, Ada lovelace!"),
        ("name=mcDonald", "Merhaba, McDonald!"),
        ("name=%20ada", "Merhaba,  Ada!"),
        ("name=3ada", "Merhaba, 3ada!"),
    ],
)
def test_greeting_capitalization_scenarios(get, record_property, query, message):
    record_property("wi", "capitalize-greeting-name#1.5")
    assert get(f"/greeting?{query}") == (200, {"message": message})
