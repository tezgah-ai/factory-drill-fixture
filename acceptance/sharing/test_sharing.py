"""sharing capability'sinin acceptance test'leri."""
import re
import uuid

NOT_FOUND_ERROR = "Not bulunamadı"


def _create_note(api, text, **fields):
    status, created = api.post("/notes", {"text": text, **fields})
    assert status == 201
    return created


def _unique_text(label):
    return f"{label} {uuid.uuid4().hex[:8]}"


def _share(api, note_id):
    """-> (status, cevap gövdesi)"""
    status, body = api.call("POST", f"/notes/{note_id}/share")
    return status, body or {}


def _shared_path(api, note_id):
    status, body = _share(api, note_id)
    assert status == 201
    return body["path"]


def _get(api, path):
    """-> (status, cevap gövdesi)"""
    status, body = api.get(path)
    return status, body or {}


def test_AC_sharing_001_create_share_link(api, record_property):
    record_property("wi", "AC-sharing-001")
    note = _create_note(api, _unique_text("paylaşılacak"))
    status, body = _share(api, note["id"])
    assert status == 201  # AC-sharing-001/1
    assert re.fullmatch(r"/shared/[A-Za-z0-9_-]{32,}", body.get("path", ""))  # AC-sharing-001/2


def test_AC_sharing_002_sharing_again_returns_same_link(api, record_property):
    record_property("wi", "AC-sharing-002")
    note = _create_note(api, _unique_text("iki kez paylaşılacak"))
    first_path = _shared_path(api, note["id"])
    status, body = _share(api, note["id"])
    assert status == 200  # AC-sharing-002/1
    assert body.get("path") == first_path  # AC-sharing-002/2


def test_AC_sharing_003_each_note_has_its_own_link(api, record_property):
    record_property("wi", "AC-sharing-003")
    text = _unique_text("aynı metin")
    first = _create_note(api, text)
    second = _create_note(api, text)
    assert _shared_path(api, first["id"]) != _shared_path(api, second["id"])  # AC-sharing-003/1


def test_AC_sharing_004_share_missing_note(api, record_property):
    record_property("wi", "AC-sharing-004")
    deleted = _create_note(api, _unique_text("silinip paylaşılacak"))
    status, _ = api.delete(f"/notes/{deleted['id']}")
    assert status == 204
    missing_ids = (deleted["id"] + 1_000_000, deleted["id"])
    responses = [_share(api, note_id) for note_id in missing_ids]
    assert [status for status, _ in responses] == [404, 404]  # AC-sharing-004/1
    assert [body.get("error") for _, body in responses] == [NOT_FOUND_ERROR] * 2  # AC-sharing-004/2


def test_AC_sharing_005_read_note_from_link(api, record_property):
    record_property("wi", "AC-sharing-005")
    note = _create_note(api, "süt al", color="blue")
    path = _shared_path(api, note["id"])
    status, body = _get(api, path)
    assert status == 200  # AC-sharing-005/1
    assert body.get("text") == "süt al"  # AC-sharing-005/2
    assert "color" not in body  # AC-sharing-005/3
    assert "id" not in body  # AC-sharing-005/4


def test_AC_sharing_007_link_of_deleted_note(api, record_property):
    record_property("wi", "AC-sharing-007")
    note = _create_note(api, _unique_text("paylaşılıp silinecek"))
    path = _shared_path(api, note["id"])
    status, _ = api.delete(f"/notes/{note['id']}")
    assert status == 204
    _create_note(api, _unique_text("silmeden sonraki not"))
    status, body = _get(api, path)
    assert status == 404  # AC-sharing-007/1
    assert body.get("error") == NOT_FOUND_ERROR  # AC-sharing-007/2


def test_AC_sharing_008_link_after_delete_all(api, record_property):
    record_property("wi", "AC-sharing-008")
    note = _create_note(api, _unique_text("toplu silinecek"))
    path = _shared_path(api, note["id"])
    status, _ = api.delete("/notes")
    assert status == 204
    status, body = _get(api, path)
    assert status == 404  # AC-sharing-008/1
    assert body.get("error") == NOT_FOUND_ERROR  # AC-sharing-008/2


def test_AC_sharing_009_unknown_link(api, record_property):
    record_property("wi", "AC-sharing-009")
    unknown_token = uuid.uuid4().hex + uuid.uuid4().hex[:11]
    status, body = _get(api, f"/shared/{unknown_token}")
    assert status == 404  # AC-sharing-009/1
    assert body.get("error") == NOT_FOUND_ERROR  # AC-sharing-009/2


def test_AC_sharing_010_link_is_read_only(api, record_property):
    record_property("wi", "AC-sharing-010")
    note = _create_note(api, "süt al")
    path = _shared_path(api, note["id"])
    patch_status, _ = api.call("PATCH", path, {"text": "ekmek al"})
    delete_status, _ = api.delete(path)
    assert (patch_status, delete_status) == (404, 404)  # AC-sharing-010/1
    _, body = _get(api, path)
    assert body.get("text") == "süt al"  # AC-sharing-010/2


def _unshare(api, note_id):
    """-> (status, cevap gövdesi ya da None)"""
    return api.delete(f"/notes/{note_id}/share")


def test_AC_sharing_011_revoke_share_link(api, record_property):
    record_property("wi", "AC-sharing-011")
    note = _create_note(api, "süt al")
    path = _shared_path(api, note["id"])
    status, body = _unshare(api, note["id"])
    assert status == 204  # AC-sharing-011/1
    assert body is None  # AC-sharing-011/2
    shared_status, shared = _get(api, path)
    assert shared_status == 404  # AC-sharing-011/3
    assert shared.get("error") == NOT_FOUND_ERROR  # AC-sharing-011/4
    note_status, stored = _get(api, f"/notes/{note['id']}")
    assert (note_status, stored.get("text")) == (200, "süt al")  # AC-sharing-011/5


def test_AC_sharing_012_sharing_after_revoke_gives_new_link(api, record_property):
    record_property("wi", "AC-sharing-012")
    note = _create_note(api, _unique_text("iptalden sonra paylaşılacak"))
    old_path = _shared_path(api, note["id"])
    status, _ = _unshare(api, note["id"])
    assert status == 204
    status, body = _share(api, note["id"])
    assert status == 201  # AC-sharing-012/1
    assert body.get("path") != old_path  # AC-sharing-012/2
    new_status, _ = _get(api, body["path"])
    assert new_status == 200  # AC-sharing-012/3
    old_status, _ = _get(api, old_path)
    assert old_status == 404  # AC-sharing-012/4


def test_AC_sharing_013_revoke_without_active_link(api, record_property):
    record_property("wi", "AC-sharing-013")
    never_shared = _create_note(api, _unique_text("hiç paylaşılmamış"))
    revoked = _create_note(api, _unique_text("linki iptal edilmiş"))
    _shared_path(api, revoked["id"])
    status, _ = _unshare(api, revoked["id"])
    assert status == 204
    note_ids = [never_shared["id"], revoked["id"]]
    statuses = [_unshare(api, note_id)[0] for note_id in note_ids]
    assert statuses == [204, 204]  # AC-sharing-013/1
    _, listing = _get(api, "/notes")
    assert set(note_ids) <= {note["id"] for note in listing["notes"]}  # AC-sharing-013/2


def test_AC_sharing_014_revoke_link_of_missing_note(api, record_property):
    record_property("wi", "AC-sharing-014")
    deleted = _create_note(api, _unique_text("silinip linki iptal edilecek"))
    status, _ = api.delete(f"/notes/{deleted['id']}")
    assert status == 204
    missing_ids = (deleted["id"] + 1_000_000, deleted["id"])
    responses = [_unshare(api, note_id) for note_id in missing_ids]
    assert [status for status, _ in responses] == [404, 404]  # AC-sharing-014/1
    assert [(body or {}).get("error") for _, body in responses] == [NOT_FOUND_ERROR] * 2  # AC-sharing-014/2


def test_AC_sharing_015_revoke_keeps_other_links(api, record_property):
    record_property("wi", "AC-sharing-015")
    first = _create_note(api, _unique_text("linki iptal edilecek"))
    second = _create_note(api, _unique_text("linki kalacak"))
    _shared_path(api, first["id"])
    second_path = _shared_path(api, second["id"])
    _unshare(api, first["id"])
    status, _ = _get(api, second_path)
    assert status == 200  # AC-sharing-015/1


def _shared_deleted_and_restored_note(api, label):
    """GIVEN adımı: paylaşılıp silinmiş ve geri getirilmiş not. -> (not, eski paylaşım adresi)"""
    note = _create_note(api, _unique_text(label))
    path = _shared_path(api, note["id"])
    status, _ = api.delete(f"/notes/{note['id']}")
    assert status == 204
    status, _ = api.call("POST", f"/trash/{note['id']}/restore")
    assert status == 200
    return note, path


def test_AC_sharing_016_restore_does_not_revive_old_link(api, record_property):
    record_property("wi", "AC-sharing-016")
    _, old_path = _shared_deleted_and_restored_note(api, "eski linki canlanmayacak")
    status, body = _get(api, old_path)
    assert status == 404  # AC-sharing-016/1
    assert body.get("error") == NOT_FOUND_ERROR  # AC-sharing-016/2


def test_AC_sharing_017_sharing_restored_note_gives_new_link(api, record_property):
    record_property("wi", "AC-sharing-017")
    note, old_path = _shared_deleted_and_restored_note(api, "yeniden paylaşılacak")
    status, body = _share(api, note["id"])
    assert status == 201  # AC-sharing-017/1
    assert body.get("path") != old_path  # AC-sharing-017/2
