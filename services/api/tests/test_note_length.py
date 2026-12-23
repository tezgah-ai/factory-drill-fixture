import re

from app import server
from app.notes import NoteStore
from app.server import ROUTES, note_length


def _match(note_id):
    return re.match(r"^/notes/(\d+)/length$", f"/notes/{note_id}/length")


def test_note_length_handler_existing(monkeypatch, record_property):
    record_property("wi", "add-note-length#1.1")
    store = NoteStore()
    monkeypatch.setattr(server, "STORE", store)
    note = store.create("merhaba")
    assert note_length(_match(note["id"]), None, {}) == (200, {"length": 7})


def test_note_length_handler_counts_spaces(monkeypatch, record_property):
    record_property("wi", "add-note-length#1.1")
    store = NoteStore()
    monkeypatch.setattr(server, "STORE", store)
    note = store.create("bir iki")
    assert note_length(_match(note["id"]), None, {}) == (200, {"length": 7})


def test_note_length_handler_non_ascii(monkeypatch, record_property):
    record_property("wi", "add-note-length#1.1")
    store = NoteStore()
    monkeypatch.setattr(server, "STORE", store)
    note = store.create("şeker")
    assert note_length(_match(note["id"]), None, {}) == (200, {"length": 5})


def test_note_length_handler_uses_stored_text(monkeypatch, record_property):
    record_property("wi", "add-note-length#1.1")
    store = NoteStore()
    monkeypatch.setattr(server, "STORE", store)
    note = store.create("  merhaba  ")
    assert note_length(_match(note["id"]), None, {}) == (200, {"length": 7})


def test_note_length_handler_missing(monkeypatch, record_property):
    record_property("wi", "add-note-length#1.1")
    monkeypatch.setattr(server, "STORE", NoteStore())
    status, body = note_length(_match(99), None, {})
    assert status == 404
    assert "error" in body


def test_note_length_route_registered(record_property):
    record_property("wi", "add-note-length#1.2")
    matches = [h for m, p, h in ROUTES if m == "GET" and p.match("/notes/7/length")]
    assert matches == [note_length]


def test_note_length_route_does_not_shadow_get_note(record_property):
    record_property("wi", "add-note-length#1.2")
    matches = [h for m, p, h in ROUTES if m == "GET" and p.match("/notes/7")]
    assert matches == [server.get_note]


def test_unit_scenarios_ac_notes_022_to_026(monkeypatch, record_property):
    record_property("wi", "add-note-length#1.3")
    store = NoteStore()
    monkeypatch.setattr(server, "STORE", store)
    a = store.create("merhaba")
    b = store.create("bir iki")
    c = store.create("şeker")
    d = store.create("  merhaba  ")
    assert note_length(_match(a["id"]), None, {})[1] == {"length": 7}  # 022
    assert note_length(_match(b["id"]), None, {})[1] == {"length": 7}  # 023
    assert note_length(_match(c["id"]), None, {})[1] == {"length": 5}  # 024
    assert note_length(_match(d["id"]), None, {})[1] == {"length": 7}  # 025
    store.delete(c["id"])
    assert note_length(_match(c["id"]), None, {})[0] == 404  # 026


def test_acceptance_scenarios_covered(record_property):
    record_property("wi", "add-note-length#1.4")
    import pathlib

    root = pathlib.Path(__file__).resolve().parents[3]
    acs = ("AC-notes-022", "AC-notes-023", "AC-notes-024", "AC-notes-025", "AC-notes-026")
    text = (root / "acceptance" / "notes" / "trace.yaml").read_text(encoding="utf-8")
    tests = (root / "acceptance" / "notes" / "test_notes.py").read_text(encoding="utf-8")
    for ac in acs:
        assert ac in text
        assert f'record_property("wi", "{ac}")' in tests
