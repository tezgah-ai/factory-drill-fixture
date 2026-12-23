import pytest

from app.server import ROUTES, slug
from app.slug import slugify


def _call(query):
    return slug(None, None, query)


# --- 1.1 slugify yardımcı fonksiyonu ---

@pytest.mark.parametrize("text,expected", [
    ("Merhaba Dünya", "merhaba-dunya"),
    ("Çok  Güzel -- Işık!", "cok-guzel-isik"),
    ("İstanbul", "istanbul"),
    ("ISPARTA", "isparta"),
    ("Not 42: ağaç", "not-42-agac"),
    ("ÖĞÜŞÇ öğüşç ıİ", "ogusc-ogusc-ii"),
    ("  --abc--  ", "abc"),
    ("a___b", "a-b"),
    ("!!!", ""),
    ("", ""),
])
def test_slugify(record_property, text, expected):
    record_property("wi", "add-slug-endpoint#1.1")
    assert slugify(text) == expected


# --- 1.2 handler ---

def test_handler_valid(record_property):
    record_property("wi", "add-slug-endpoint#1.2")
    assert _call({"text": "Merhaba Dünya"}) == (200, {"slug": "merhaba-dunya"})


@pytest.mark.parametrize("query", [None, {}, {"text": ""}, {"text": "!!!"}, {"text": "  "}])
def test_handler_rejects_bad_input(record_property, query):
    record_property("wi", "add-slug-endpoint#1.2")
    status, payload = _call(query)
    assert status == 400
    assert payload["error"]


# --- 1.3 route ---

def test_get_slug_route_registered(record_property):
    record_property("wi", "add-slug-endpoint#1.3")
    matches = [h for m, p, h in ROUTES if m == "GET" and p.match("/slug")]
    assert matches == [slug]


def test_slug_route_not_served_by_post(record_property):
    record_property("wi", "add-slug-endpoint#1.3")
    assert not [h for m, p, h in ROUTES if m == "POST" and p.match("/slug")]


# --- 1.4 AC-slug-001..007 unit düzeyinde ---

def test_unit_scenarios_ac_slug_001_to_007(record_property):
    record_property("wi", "add-slug-endpoint#1.4")
    ok = [
        ("Merhaba Dünya", "merhaba-dunya"),
        ("Çok  Güzel -- Işık!", "cok-guzel-isik"),
        ("İstanbul", "istanbul"),
        ("Not 42: ağaç", "not-42-agac"),
    ]
    for text, expected in ok:
        assert _call({"text": text}) == (200, {"slug": expected})
    for query in [{}, {"text": "!!!"}, {"text": ""}]:
        status, payload = _call(query)
        assert status == 400 and payload["error"]


# --- 1.5 acceptance senaryolarının handler tarafından karşılanması ---

def test_acceptance_scenarios_served_by_handler(record_property):
    record_property("wi", "add-slug-endpoint#1.5")
    assert _call({"text": "İstanbul"})[1] == {"slug": "istanbul"}
    assert _call({})[0] == 400
