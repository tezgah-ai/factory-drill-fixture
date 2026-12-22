from app import server
from app.notes import NoteStore
from app.server import ROUTES, delete_note


def _match(note_id):
    for m, p, h in ROUTES:
        if m == "DELETE" and p.match(f"/notes/{note_id}"):
            return p.match(f"/notes/{note_id}")
    raise AssertionError("DELETE route yok")


def test_store_delete_existing_returns_true(record_property):
    record_property("wi", "add-note-deletion#1.1")
    store = NoteStore()
    note = store.create("a")
    assert store.delete(note["id"]) is True


def test_store_delete_removes_note(record_property):
    record_property("wi", "add-note-deletion#1.1")
    store = NoteStore()
    note = store.create("a")
    store.delete(note["id"])
    assert store.get(note["id"]) is None


def test_store_delete_unknown_returns_false(record_property):
    record_property("wi", "add-note-deletion#1.1")
    assert NoteStore().delete(99) is False


def test_store_delete_twice_returns_false_second_time(record_property):
    record_property("wi", "add-note-deletion#1.1")
    store = NoteStore()
    note = store.create("a")
    assert store.delete(note["id"]) is True
    assert store.delete(note["id"]) is False


def test_store_delete_keeps_other_notes(record_property):
    record_property("wi", "add-note-deletion#1.1")
    store = NoteStore()
    a = store.create("a")
    b = store.create("b")
    store.delete(a["id"])
    assert store.get(b["id"]) == b


def test_delete_note_handler_existing(monkeypatch, record_property):
    record_property("wi", "add-note-deletion#1.2")
    store = NoteStore()
    monkeypatch.setattr(server, "STORE", store)
    note = store.create("a")
    assert delete_note(_match(note["id"]), None, {}) == (200, {"deleted": True})
    assert store.get(note["id"]) is None


def test_delete_note_handler_missing(monkeypatch, record_property):
    record_property("wi", "add-note-deletion#1.2")
    monkeypatch.setattr(server, "STORE", NoteStore())
    status, payload = delete_note(_match(42), None, {})
    assert status == 404
    assert payload["error"]


def test_delete_note_handler_twice(monkeypatch, record_property):
    record_property("wi", "add-note-deletion#1.2")
    store = NoteStore()
    monkeypatch.setattr(server, "STORE", store)
    note = store.create("a")
    m = _match(note["id"])
    assert delete_note(m, None, {})[0] == 200
    status, payload = delete_note(m, None, {})
    assert status == 404 and payload["error"]


def test_delete_route_registered(record_property):
    record_property("wi", "add-note-deletion#1.3")
    matches = [h for m, p, h in ROUTES if m == "DELETE" and p.match("/notes/7")]
    assert matches == [delete_note]


def test_delete_route_is_exact(record_property):
    record_property("wi", "add-note-deletion#1.3")
    for path in ("/notes/", "/notes/abc", "/notes/1/x", "/notes"):
        assert not [h for m, p, h in ROUTES if m == "DELETE" and p.match(path)]


def test_unit_scenarios_ac_notes_003_to_006(monkeypatch, record_property):
    record_property("wi", "add-note-deletion#1.4")
    store = NoteStore()
    monkeypatch.setattr(server, "STORE", store)
    note = store.create("a")
    m = _match(note["id"])
    assert delete_note(m, None, {}) == (200, {"deleted": True})  # 003
    assert server.get_note(m, None, {})[0] == 404  # 004
    assert delete_note(_match(999), None, {})[0] == 404  # 005
    status, payload = delete_note(m, None, {})  # 006
    assert status == 404 and "error" in payload


def test_acceptance_scenarios_served_by_handler(monkeypatch, record_property):
    record_property("wi", "add-note-deletion#1.5")
    store = NoteStore()
    monkeypatch.setattr(server, "STORE", store)
    note = store.create("a")
    assert delete_note(_match(note["id"]), None, {})[1] == {"deleted": True}
