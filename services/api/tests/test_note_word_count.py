import re

from app import server
from app.notes import NoteStore
from app.server import ROUTES, word_count


def _match(note_id):
    return re.match(r"^/notes/(\d+)/words$", f"/notes/{note_id}/words")


def test_word_count_handler_existing(monkeypatch, record_property):
    record_property("wi", "add-note-word-count#1.1")
    store = NoteStore()
    monkeypatch.setattr(server, "STORE", store)
    note = store.create("bir iki üç")
    assert word_count(_match(note["id"]), None, {}) == (200, {"words": 3})


def test_word_count_handler_multiple_spaces(monkeypatch, record_property):
    record_property("wi", "add-note-word-count#1.1")
    store = NoteStore()
    monkeypatch.setattr(server, "STORE", store)
    note = store.create("bir   iki")
    assert word_count(_match(note["id"]), None, {}) == (200, {"words": 2})


def test_word_count_handler_single_word(monkeypatch, record_property):
    record_property("wi", "add-note-word-count#1.1")
    store = NoteStore()
    monkeypatch.setattr(server, "STORE", store)
    note = store.create("merhaba")
    assert word_count(_match(note["id"]), None, {}) == (200, {"words": 1})


def test_word_count_handler_missing(monkeypatch, record_property):
    record_property("wi", "add-note-word-count#1.1")
    monkeypatch.setattr(server, "STORE", NoteStore())
    status, body = word_count(_match(99), None, {})
    assert status == 404
    assert "error" in body


def test_word_count_route_registered(record_property):
    record_property("wi", "add-note-word-count#1.2")
    matches = [h for m, p, h in ROUTES if m == "GET" and p.match("/notes/7/words")]
    assert matches == [word_count]


def test_word_count_route_does_not_shadow_get_note(record_property):
    record_property("wi", "add-note-word-count#1.2")
    matches = [h for m, p, h in ROUTES if m == "GET" and p.match("/notes/7")]
    assert matches == [server.get_note]


def test_unit_scenarios_ac_notes_018_to_021(monkeypatch, record_property):
    record_property("wi", "add-note-word-count#1.3")
    store = NoteStore()
    monkeypatch.setattr(server, "STORE", store)
    a = store.create("bir iki üç")
    b = store.create("bir   iki")
    c = store.create("merhaba")
    assert word_count(_match(a["id"]), None, {})[1] == {"words": 3}  # 018
    assert word_count(_match(b["id"]), None, {})[1] == {"words": 2}  # 019
    assert word_count(_match(c["id"]), None, {})[1] == {"words": 1}  # 020
    store.delete(c["id"])
    assert word_count(_match(c["id"]), None, {})[0] == 404  # 021


def test_acceptance_scenarios_covered(record_property):
    record_property("wi", "add-note-word-count#1.4")
    import pathlib

    root = pathlib.Path(__file__).resolve().parents[3]
    text = (root / "acceptance" / "notes" / "trace.yaml").read_text(encoding="utf-8")
    for ac in ("AC-notes-018", "AC-notes-019", "AC-notes-020", "AC-notes-021"):
        assert ac in text
    tests = (root / "acceptance" / "notes" / "test_notes.py").read_text(encoding="utf-8")
    for ac in ("AC-notes-018", "AC-notes-019", "AC-notes-020", "AC-notes-021"):
        assert f'record_property("wi", "{ac}")' in tests
