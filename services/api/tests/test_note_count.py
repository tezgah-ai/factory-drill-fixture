from app import server
from app.notes import NoteStore
from app.server import ROUTES, count_notes


def test_store_count_empty(record_property):
    record_property("wi", "add-note-count#1.1")
    assert NoteStore().count() == 0


def test_store_count_after_create(record_property):
    record_property("wi", "add-note-count#1.1")
    store = NoteStore()
    store.create("a")
    store.create("b")
    assert store.count() == 2


def test_store_count_after_delete(record_property):
    record_property("wi", "add-note-count#1.1")
    store = NoteStore()
    a = store.create("a")
    store.create("b")
    store.delete(a["id"])
    assert store.count() == 1


def test_count_notes_handler(monkeypatch, record_property):
    record_property("wi", "add-note-count#1.2")
    store = NoteStore()
    monkeypatch.setattr(server, "STORE", store)
    assert count_notes(None, None, {}) == (200, {"count": 0})
    store.create("a")
    assert count_notes(None, None, {}) == (200, {"count": 1})


def test_count_route_registered(record_property):
    record_property("wi", "add-note-count#1.2")
    matches = [h for m, p, h in ROUTES if m == "GET" and p.match("/notes/count")]
    assert matches == [count_notes]


def test_count_route_does_not_shadow_get_note(record_property):
    record_property("wi", "add-note-count#1.2")
    matches = [h for m, p, h in ROUTES if m == "GET" and p.match("/notes/7")]
    assert matches == [server.get_note]


def test_unit_scenarios_ac_notes_012_to_014(monkeypatch, record_property):
    record_property("wi", "add-note-count#1.3")
    store = NoteStore()
    monkeypatch.setattr(server, "STORE", store)
    assert count_notes(None, None, {}) == (200, {"count": 0})  # 012
    note = store.create("a")
    status, body = count_notes(None, None, {})  # 013
    assert body == {"count": 1}
    store.delete(note["id"])  # 014
    assert count_notes(None, None, {})[1] == {"count": 0}


def test_acceptance_scenarios_covered(record_property):
    record_property("wi", "add-note-count#1.4")
    import pathlib

    root = pathlib.Path(__file__).resolve().parents[3]
    text = (root / "acceptance" / "notes" / "trace.yaml").read_text(encoding="utf-8")
    for ac in ("AC-notes-012", "AC-notes-013", "AC-notes-014"):
        assert ac in text
