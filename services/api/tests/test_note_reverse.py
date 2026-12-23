import re

from app import server
from app.notes import NoteStore
from app.server import ROUTES, reverse_note


def _match(note_id):
    return re.match(r"^/notes/(\d+)/reverse$", f"/notes/{note_id}/reverse")


def test_reverse_handler_existing(monkeypatch, record_property):
    record_property("wi", "add-note-reverse#1.1")
    store = NoteStore()
    monkeypatch.setattr(server, "STORE", store)
    note = store.create("abc")
    assert reverse_note(_match(note["id"]), None, {}) == (200, {"text": "cba"})


def test_reverse_handler_does_not_mutate_store(monkeypatch, record_property):
    record_property("wi", "add-note-reverse#1.1")
    store = NoteStore()
    monkeypatch.setattr(server, "STORE", store)
    note = store.create("abc")
    reverse_note(_match(note["id"]), None, {})
    assert store.get(note["id"])["text"] == "abc"


def test_reverse_handler_missing(monkeypatch, record_property):
    record_property("wi", "add-note-reverse#1.1")
    monkeypatch.setattr(server, "STORE", NoteStore())
    status, body = reverse_note(_match(99), None, {})
    assert status == 404
    assert "error" in body


def test_reverse_route_registered(record_property):
    record_property("wi", "add-note-reverse#1.2")
    matches = [h for m, p, h in ROUTES if m == "GET" and p.match("/notes/7/reverse")]
    assert matches == [reverse_note]


def test_reverse_route_does_not_shadow_get_note(record_property):
    record_property("wi", "add-note-reverse#1.2")
    matches = [h for m, p, h in ROUTES if m == "GET" and p.match("/notes/7")]
    assert matches == [server.get_note]


def test_unit_scenarios_ac_notes_029_to_033(monkeypatch, record_property):
    record_property("wi", "add-note-reverse#1.3")
    store = NoteStore()
    monkeypatch.setattr(server, "STORE", store)
    a = store.create("abc")
    b = store.create("bir iki")
    c = store.create("a")
    assert reverse_note(_match(a["id"]), None, {}) == (200, {"text": "cba"})  # 029
    assert reverse_note(_match(b["id"]), None, {})[1] == {"text": "iki rib"}  # 030
    assert reverse_note(_match(c["id"]), None, {})[1] == {"text": "a"}  # 031
    assert store.get(a["id"])["text"] == "abc"  # 032
    store.delete(c["id"])
    status, body = reverse_note(_match(c["id"]), None, {})  # 033
    assert status == 404 and "error" in body


def test_acceptance_scenarios_covered(record_property):
    record_property("wi", "add-note-reverse#1.4")
    import pathlib

    root = pathlib.Path(__file__).resolve().parents[3]
    acs = ("AC-notes-029", "AC-notes-030", "AC-notes-031", "AC-notes-032", "AC-notes-033")
    trace = (root / "acceptance" / "notes" / "trace.yaml").read_text(encoding="utf-8")
    tests = (root / "acceptance" / "notes" / "test_notes.py").read_text(encoding="utf-8")
    for ac in acs:
        assert ac in trace
        assert f'record_property("wi", "{ac}")' in tests
