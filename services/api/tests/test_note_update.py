import pytest

from app import server
from app.notes import EmptyNote, NoteStore
from app.server import ROUTES, update_note


def _match(note_id):
    for m, p, h in ROUTES:
        if m == "PUT" and p.match(f"/notes/{note_id}"):
            return p.match(f"/notes/{note_id}")
    raise AssertionError("PUT route yok")


def test_store_update_changes_text_keeps_id(record_property):
    record_property("wi", "update-note#1.1")
    store = NoteStore()
    note = store.create("a")
    updated = store.update(note["id"], "b")
    assert updated["id"] == note["id"] and updated["text"] == "b"
    assert store.get(note["id"])["text"] == "b"


def test_store_update_strips_text(record_property):
    record_property("wi", "update-note#1.1")
    store = NoteStore()
    note = store.create("a")
    assert store.update(note["id"], "  b  ")["text"] == "b"


def test_store_update_unknown_returns_none(record_property):
    record_property("wi", "update-note#1.1")
    assert NoteStore().update(99, "x") is None


@pytest.mark.parametrize("bad", ["", "   ", None])
def test_store_update_blank_raises_and_keeps_note(bad, record_property):
    record_property("wi", "update-note#1.1")
    store = NoteStore()
    note = store.create("a")
    with pytest.raises(EmptyNote):
        store.update(note["id"], bad)
    assert store.get(note["id"])["text"] == "a"


def test_update_note_handler_existing(monkeypatch, record_property):
    record_property("wi", "update-note#1.2")
    store = NoteStore()
    monkeypatch.setattr(server, "STORE", store)
    note = store.create("a")
    status, payload = update_note(_match(note["id"]), {"text": "b"}, {})
    assert status == 200
    assert payload == {"id": note["id"], "text": "b"}


def test_update_note_handler_missing(monkeypatch, record_property):
    record_property("wi", "update-note#1.2")
    monkeypatch.setattr(server, "STORE", NoteStore())
    status, payload = update_note(_match(42), {"text": "b"}, {})
    assert status == 404
    assert payload["error"]


def test_update_note_handler_blank(monkeypatch, record_property):
    record_property("wi", "update-note#1.2")
    store = NoteStore()
    monkeypatch.setattr(server, "STORE", store)
    note = store.create("a")
    status, payload = update_note(_match(note["id"]), {"text": "  "}, {})
    assert status == 400
    assert payload["error"]
    assert store.get(note["id"])["text"] == "a"


def test_update_note_handler_missing_body(monkeypatch, record_property):
    record_property("wi", "update-note#1.2")
    store = NoteStore()
    monkeypatch.setattr(server, "STORE", store)
    note = store.create("a")
    assert update_note(_match(note["id"]), None, {})[0] == 400


def test_update_route_registered(record_property):
    record_property("wi", "update-note#1.3")
    matches = [h for m, p, h in ROUTES if m == "PUT" and p.match("/notes/7")]
    assert matches == [update_note]


def test_update_route_is_exact(record_property):
    record_property("wi", "update-note#1.3")
    for path in ("/notes/", "/notes/abc", "/notes/1/x", "/notes"):
        assert not [h for m, p, h in ROUTES if m == "PUT" and p.match(path)]


def test_handler_has_do_put(record_property):
    record_property("wi", "update-note#1.3")
    assert callable(getattr(server.Handler, "do_PUT", None))


def test_unit_scenarios_ac_notes_007_to_011(monkeypatch, record_property):
    record_property("wi", "update-note#1.4")
    store = NoteStore()
    monkeypatch.setattr(server, "STORE", store)
    note = store.create("a")
    m = _match(note["id"])
    status, payload = update_note(m, {"text": "b"}, {})  # 007
    assert status == 200 and payload["id"] == note["id"] and payload["text"] == "b"
    assert server.get_note(m, None, {}) == (200, {"id": note["id"], "text": "b"})  # 008
    assert update_note(_match(999), {"text": "x"}, {})[0] == 404  # 009
    status, payload = update_note(m, {"text": "   "}, {})  # 010
    assert status == 400 and "error" in payload
    assert server.get_note(m, None, {})[1]["text"] == "b"  # 011


def test_acceptance_scenarios_served_by_handler(monkeypatch, record_property):
    record_property("wi", "update-note#1.5")
    store = NoteStore()
    monkeypatch.setattr(server, "STORE", store)
    note = store.create("a")
    assert update_note(_match(note["id"]), {"text": "c"}, {})[1]["text"] == "c"
