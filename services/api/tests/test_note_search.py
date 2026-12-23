from app import server
from app.notes import NoteStore
from app.server import ROUTES, search_notes


def test_store_search_case_insensitive(record_property):
    record_property("wi", "add-note-search#1.1")
    store = NoteStore()
    a = store.create("Fabrika Raporu")
    assert store.search("rapor") == [{"id": a["id"], "text": "Fabrika Raporu"}]
    assert store.search("RAPOR") == [{"id": a["id"], "text": "Fabrika Raporu"}]


def test_store_search_excludes_non_matching(record_property):
    record_property("wi", "add-note-search#1.1")
    store = NoteStore()
    store.create("Fabrika Raporu")
    b = store.create("Alışveriş listesi")
    assert b["id"] not in [n["id"] for n in store.search("rapor")]
    assert store.search("zzz-yok") == []


def test_store_search_ascending_order(record_property):
    record_property("wi", "add-note-search#1.1")
    store = NoteStore()
    a = store.create("rapor bir")
    b = store.create("rapor iki")
    assert [n["id"] for n in store.search("rapor")] == [a["id"], b["id"]]


def test_store_search_excludes_deleted(record_property):
    record_property("wi", "add-note-search#1.1")
    store = NoteStore()
    a = store.create("rapor bir")
    b = store.create("rapor iki")
    store.delete(a["id"])
    assert [n["id"] for n in store.search("rapor")] == [b["id"]]


def test_store_search_returns_copies(record_property):
    record_property("wi", "add-note-search#1.1")
    store = NoteStore()
    a = store.create("rapor")
    result = store.search("rapor")
    result[0]["text"] = "değişti"
    result.clear()
    assert store.get(a["id"])["text"] == "rapor"
    assert len(store.search("rapor")) == 1


def test_search_notes_handler_ok(monkeypatch, record_property):
    record_property("wi", "add-note-search#1.2")
    store = NoteStore()
    monkeypatch.setattr(server, "STORE", store)
    assert search_notes(None, None, {"q": "rapor"}) == (200, {"notes": []})
    a = store.create("Fabrika Raporu")
    store.create("Alışveriş listesi")
    status, body = search_notes(None, None, {"q": "rapor"})
    assert status == 200
    assert body == {"notes": [{"id": a["id"], "text": "Fabrika Raporu"}]}


def test_search_notes_handler_rejects_missing_or_blank(monkeypatch, record_property):
    record_property("wi", "add-note-search#1.2")
    monkeypatch.setattr(server, "STORE", NoteStore())
    for query in ({}, None, {"q": ""}, {"q": "   "}):
        status, body = search_notes(None, None, query)
        assert status == 400
        assert "error" in body


def test_search_route_registered(record_property):
    record_property("wi", "add-note-search#1.3")
    matches = [h for m, p, h in ROUTES if m == "GET" and p.match("/notes/search")]
    assert matches == [search_notes]


def test_search_route_does_not_shadow_others(record_property):
    record_property("wi", "add-note-search#1.3")
    assert [h for m, p, h in ROUTES if m == "GET" and p.match("/notes/count")] == [server.count_notes]
    assert [h for m, p, h in ROUTES if m == "GET" and p.match("/notes/7")] == [server.get_note]


def test_unit_scenarios_ac_notes_022_to_028(monkeypatch, record_property):
    record_property("wi", "add-note-search#1.4")
    store = NoteStore()
    monkeypatch.setattr(server, "STORE", store)
    a = store.create("rapor bir")
    b = store.create("Rapor iki")
    c = store.create("Alışveriş listesi")
    ids = [n["id"] for n in search_notes(None, None, {"q": "rapor"})[1]["notes"]]
    assert ids == [a["id"], b["id"]]
    assert c["id"] not in ids
    store.delete(a["id"])
    ids = [n["id"] for n in search_notes(None, None, {"q": "rapor"})[1]["notes"]]
    assert ids == [b["id"]]
    assert search_notes(None, None, {"q": "zzz-yok"}) == (200, {"notes": []})
    assert search_notes(None, None, {})[0] == 400
    assert search_notes(None, None, {"q": "  "})[0] == 400


def test_acceptance_scenarios_covered(record_property):
    record_property("wi", "add-note-search#1.4")
    import pathlib

    root = pathlib.Path(__file__).resolve().parents[3]
    text = (root / "acceptance" / "notes" / "trace.yaml").read_text(encoding="utf-8")
    for n in range(22, 29):
        assert f"AC-notes-0{n}" in text
