"""notes capability'sinin acceptance test'leri."""
import uuid


def test_AC_notes_001_create_and_read(api, record_property):
    record_property("wi", "AC-notes-001")
    text = f"süt al {uuid.uuid4().hex[:8]}"
    status, created = api.post("/notes", {"text": text})
    assert status == 201  # AC-notes-001/1
    status, read = api.get(f"/notes/{created['id']}")
    assert status == 200 and read["text"] == text  # AC-notes-001/2


def test_AC_notes_002_empty_text_rejected(api, record_property):
    record_property("wi", "AC-notes-002")
    status, body = api.post("/notes", {"text": "   "})
    assert status == 400  # AC-notes-002/1
    assert "id" not in (body or {})  # AC-notes-002/2


def _create(api):
    status, created = api.post("/notes", {"text": f"sil {uuid.uuid4().hex[:8]}"})
    assert status == 201
    return created["id"]


def test_AC_notes_003_delete_existing(api, record_property):
    record_property("wi", "AC-notes-003")
    note_id = _create(api)
    status, body = api.delete(f"/notes/{note_id}")
    assert status == 200  # AC-notes-003/1
    assert body == {"deleted": True}  # AC-notes-003/2


def test_AC_notes_004_deleted_note_not_readable(api, record_property):
    record_property("wi", "AC-notes-004")
    note_id = _create(api)
    api.delete(f"/notes/{note_id}")
    status, _ = api.get(f"/notes/{note_id}")
    assert status == 404  # AC-notes-004/1


def test_AC_notes_005_delete_missing(api, record_property):
    record_property("wi", "AC-notes-005")
    note_id = _create(api)
    api.delete(f"/notes/{note_id}")
    missing_id = note_id + 1000000
    status, body = api.delete(f"/notes/{missing_id}")
    assert status == 404  # AC-notes-005/1
    assert "error" in (body or {})  # AC-notes-005/2


def test_AC_notes_006_delete_twice(api, record_property):
    record_property("wi", "AC-notes-006")
    note_id = _create(api)
    status, _ = api.delete(f"/notes/{note_id}")
    assert status == 200
    status, body = api.delete(f"/notes/{note_id}")
    assert status == 404  # AC-notes-006/1
    assert "error" in (body or {})  # AC-notes-006/2
# drill
