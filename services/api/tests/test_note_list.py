from app import server
from app.notes import NoteStore
from app.server import ROUTES, list_notes


def test_store_list_empty(record_property):
    record_property("wi", "add-note-list#1.1")
    assert NoteStore().list() == []


def test_store_list_ascending_order(record_property):
    record_property("wi", "add-note-list#1.1")
    store = NoteStore()
    a = store.create("a")
    b = store.create("b")
    assert [n["id"] for n in store.list()] == [a["id"], b["id"]]
    assert [n["text"] for n in store.list()] == ["a", "b"]


def test_store_list_excludes_deleted(record_property):
    record_property("wi", "add-note-list#1.1")
    store = NoteStore()
    a = store.create("a")
    b = store.create("b")
    store.delete(a["id"])
    assert [n["id"] for n in store.list()] == [b["id"]]


def test_store_list_returns_copies(record_property):
    record_property("wi", "add-note-list#1.1")
    store = NoteStore()
    a = store.create("a")
    result = store.list()
    result[0]["text"] = "değişti"
    result.clear()
    assert store.get(a["id"])["text"] == "a"
    assert len(store.list()) == 1


def test_list_notes_handler(monkeypatch, record_property):
    record_property("wi", "add-note-list#1.2")
    store = NoteStore()
    monkeypatch.setattr(server, "STORE", store)
    assert list_notes(None, None, {}) == (200, {"notes": []})
    a = store.create("a")
    status, body = list_notes(None, None, {})
    assert status == 200
    assert body == {"notes": [{"id": a["id"], "text": "a"}]}


def test_list_route_registered(record_property):
    record_property("wi", "add-note-list#1.2")
    matches = [h for m, p, h in ROUTES if m == "GET" and p.match("/notes")]
    assert matches == [list_notes]


def test_list_route_does_not_shadow_others(record_property):
    record_property("wi", "add-note-list#1.2")
    count = [h for m, p, h in ROUTES if m == "GET" and p.match("/notes/count")]
    assert list_notes not in count
    one = [h for m, p, h in ROUTES if m == "GET" and p.match("/notes/7")]
    assert one == [server.get_note]


def test_unit_scenarios_ac_notes_015_to_017(monkeypatch, record_property):
    record_property("wi", "add-note-list#1.3")
    store = NoteStore()
    monkeypatch.setattr(server, "STORE", store)
    assert list_notes(None, None, {}) == (200, {"notes": []})  # 015
    a = store.create("a")
    b = store.create("b")
    ids = [n["id"] for n in list_notes(None, None, {})[1]["notes"]]  # 016
    assert ids == [a["id"], b["id"]]
    store.delete(a["id"])  # 017
    ids = [n["id"] for n in list_notes(None, None, {})[1]["notes"]]
    assert a["id"] not in ids and b["id"] in ids


def test_acceptance_scenarios_covered(record_property):
    record_property("wi", "add-note-list#1.3")
    import pathlib

    root = pathlib.Path(__file__).resolve().parents[3]
    text = (root / "acceptance" / "notes" / "trace.yaml").read_text(encoding="utf-8")
    for ac in ("AC-notes-015", "AC-notes-016", "AC-notes-017"):
        assert ac in text
