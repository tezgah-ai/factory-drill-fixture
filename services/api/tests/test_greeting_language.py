from app.server import greeting


def _call(query):
    return greeting(None, None, query)


def test_lang_missing_defaults_to_turkish(record_property):
    record_property("wi", "add-greeting-language#1.1")
    assert _call({"name": "Ada"}) == (200, {"message": "Merhaba, Ada!"})


def test_lang_tr_explicit(record_property):
    record_property("wi", "add-greeting-language#1.1")
    assert _call({"name": "Ada", "lang": "tr"}) == (200, {"message": "Merhaba, Ada!"})


def test_lang_read_from_query(record_property):
    record_property("wi", "add-greeting-language#1.1")
    assert _call({"name": "Ada", "lang": "en"})[1] != _call({"name": "Ada"})[1]


def test_unsupported_lang_rejected(record_property):
    record_property("wi", "add-greeting-language#1.2")
    status, payload = _call({"name": "Ada", "lang": "de"})
    assert status == 400
    assert payload["error"]


def test_empty_lang_rejected(record_property):
    record_property("wi", "add-greeting-language#1.2")
    status, payload = _call({"name": "Ada", "lang": ""})
    assert status == 400
    assert payload["error"]


def test_uppercase_lang_rejected(record_property):
    record_property("wi", "add-greeting-language#1.2")
    status, payload = _call({"name": "Ada", "lang": "EN"})
    assert status == 400
    assert payload["error"]


def test_english_with_name(record_property):
    record_property("wi", "add-greeting-language#1.3")
    assert _call({"name": "Ada", "lang": "en"}) == (200, {"message": "Hello, Ada!"})


def test_english_default_world(record_property):
    record_property("wi", "add-greeting-language#1.3")
    assert _call({"lang": "en"}) == (200, {"message": "Hello, world!"})
    assert _call({"name": "   ", "lang": "en"}) == (200, {"message": "Hello, world!"})


def test_english_trims_name(record_property):
    record_property("wi", "add-greeting-language#1.3")
    assert _call({"name": " Ada ", "lang": "en"}) == (200, {"message": "Hello, Ada!"})


def test_english_length_limit(record_property):
    record_property("wi", "add-greeting-language#1.3")
    name = "c" * 50
    assert _call({"name": f" {name} ", "lang": "en"}) == (200, {"message": f"Hello, {name}!"})
    status, payload = _call({"name": "d" * 51, "lang": "en"})
    assert status == 400
    assert payload["error"]


def test_unit_scenarios_ac_010_to_016(record_property):
    record_property("wi", "add-greeting-language#1.4")
    cases = [
        ({"name": "Ada", "lang": "en"}, 200),
        ({"lang": "en"}, 200),
        ({"name": "Ada", "lang": "tr"}, 200),
        ({"name": "Ada"}, 200),
        ({"name": "Ada", "lang": "de"}, 400),
        ({"name": " Ada ", "lang": "en"}, 200),
        ({"name": "e" * 51, "lang": "en"}, 400),
    ]
    assert [_call(q)[0] for q, _ in cases] == [s for _, s in cases]
