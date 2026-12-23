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


def test_AC_notes_007_update_existing(api, record_property):
    record_property("wi", "AC-notes-007")
    note_id = _create(api)
    new_text = f"yeni {uuid.uuid4().hex[:8]}"
    status, body = api.call("PUT", f"/notes/{note_id}", {"text": new_text})
    assert status == 200  # AC-notes-007/1
    assert body["id"] == note_id  # AC-notes-007/2
    assert body["text"] == new_text  # AC-notes-007/3


def test_AC_notes_008_updated_state_readable(api, record_property):
    record_property("wi", "AC-notes-008")
    note_id = _create(api)
    new_text = f"güncel {uuid.uuid4().hex[:8]}"
    put_status, _ = api.call("PUT", f"/notes/{note_id}", {"text": new_text})
    assert put_status == 200
    status, body = api.get(f"/notes/{note_id}")
    assert status == 200  # AC-notes-008/1
    assert body["text"] == new_text  # AC-notes-008/2


def test_AC_notes_009_update_missing(api, record_property):
    record_property("wi", "AC-notes-009")
    note_id = _create(api)
    api.delete(f"/notes/{note_id}")
    status, body = api.call("PUT", f"/notes/{note_id}", {"text": "yeni metin"})
    assert status == 404  # AC-notes-009/1
    assert "error" in (body or {})  # AC-notes-009/2


def test_AC_notes_010_update_blank_rejected(api, record_property):
    record_property("wi", "AC-notes-010")
    note_id = _create(api)
    status, body = api.call("PUT", f"/notes/{note_id}", {"text": "   "})
    assert status == 400  # AC-notes-010/1
    assert "error" in (body or {})  # AC-notes-010/2


def test_AC_notes_011_rejected_update_keeps_note(api, record_property):
    record_property("wi", "AC-notes-011")
    text = f"eski {uuid.uuid4().hex[:8]}"
    status, created = api.post("/notes", {"text": text})
    assert status == 201
    api.call("PUT", f"/notes/{created['id']}", {"text": "   "})
    status, body = api.get(f"/notes/{created['id']}")
    assert body["text"] == text  # AC-notes-011/1


def _count(api):
    status, body = api.get("/notes/count")
    assert status == 200
    return body["count"]


def _drain(api):
    """GIVEN: kayıtlı hiç not kalmayana dek id'leri sırayla siler."""
    _, created = api.post("/notes", {"text": "drain"})
    top = created["id"]
    for note_id in range(1, top + 1):
        api.delete(f"/notes/{note_id}")


def test_AC_notes_012_count_empty(api, record_property):
    record_property("wi", "AC-notes-012")
    _drain(api)
    status, body = api.get("/notes/count")
    assert status == 200  # AC-notes-012/1
    assert body == {"count": 0}  # AC-notes-012/2


def test_AC_notes_013_count_increases_on_create(api, record_property):
    record_property("wi", "AC-notes-013")
    before = _count(api)
    status, _ = api.post("/notes", {"text": f"say {uuid.uuid4().hex[:8]}"})
    assert status == 201
    status, body = api.get("/notes/count")
    assert body["count"] == before + 1  # AC-notes-013/1
    assert set(body.keys()) == {"count"}  # AC-notes-013/2


def test_AC_notes_014_count_decreases_on_delete(api, record_property):
    record_property("wi", "AC-notes-014")
    note_id = _create(api)
    before = _count(api)
    status, _ = api.delete(f"/notes/{note_id}")
    assert status == 200
    status, body = api.get("/notes/count")
    assert body["count"] == before - 1  # AC-notes-014/1


def test_AC_notes_015_list_empty(api, record_property):
    record_property("wi", "AC-notes-015")
    _drain(api)
    status, body = api.get("/notes")
    assert status == 200  # AC-notes-015/1
    assert body == {"notes": []}  # AC-notes-015/2


def test_AC_notes_016_list_ascending_order(api, record_property):
    record_property("wi", "AC-notes-016")
    text_a = f"ilk {uuid.uuid4().hex[:8]}"
    text_b = f"ikinci {uuid.uuid4().hex[:8]}"
    status, first = api.post("/notes", {"text": text_a})
    assert status == 201
    status, second = api.post("/notes", {"text": text_b})
    assert status == 201
    status, body = api.get("/notes")
    assert status == 200  # AC-notes-016/1
    notes = body["notes"]
    ids = [n["id"] for n in notes]
    assert first["id"] in ids and second["id"] in ids
    by_id = {n["id"]: n for n in notes}
    assert by_id[first["id"]]["text"] == text_a and by_id[second["id"]]["text"] == text_b
    assert ids.index(first["id"]) < ids.index(second["id"])  # AC-notes-016/2


def test_AC_notes_017_deleted_note_not_listed(api, record_property):
    record_property("wi", "AC-notes-017")
    kept_id = _create(api)
    deleted_id = _create(api)
    status, _ = api.delete(f"/notes/{deleted_id}")
    assert status == 200
    status, body = api.get("/notes")
    assert status == 200
    ids = [n["id"] for n in body["notes"]]
    assert deleted_id not in ids  # AC-notes-017/1
    assert kept_id in ids  # AC-notes-017/2


def test_AC_notes_018_word_count(api, record_property):
    record_property("wi", "AC-notes-018")
    status, created = api.post("/notes", {"text": "bir iki üç"})
    assert status == 201
    status, body = api.get(f"/notes/{created['id']}/words")
    assert status == 200  # AC-notes-018/1
    assert body == {"words": 3}  # AC-notes-018/2


def test_AC_notes_019_multiple_spaces(api, record_property):
    record_property("wi", "AC-notes-019")
    status, created = api.post("/notes", {"text": "bir   iki"})
    assert status == 201
    status, body = api.get(f"/notes/{created['id']}/words")
    assert status == 200  # AC-notes-019/1
    assert body == {"words": 2}  # AC-notes-019/2


def test_AC_notes_020_single_word(api, record_property):
    record_property("wi", "AC-notes-020")
    status, created = api.post("/notes", {"text": "merhaba"})
    assert status == 201
    status, body = api.get(f"/notes/{created['id']}/words")
    assert body == {"words": 1}  # AC-notes-020/1


def test_AC_notes_021_word_count_missing(api, record_property):
    record_property("wi", "AC-notes-021")
    note_id = _create(api)
    status, _ = api.delete(f"/notes/{note_id}")
    assert status == 200
    status, body = api.get(f"/notes/{note_id}/words")
    assert status == 404  # AC-notes-021/1
    assert "error" in (body or {})  # AC-notes-021/2


def _token():
    return uuid.uuid4().hex[:12]


def test_AC_notes_022_search_case_insensitive(api, record_property):
    record_property("wi", "AC-notes-022")
    token = _token()
    text = f"Fabrika Raporu {token.upper()}"
    status, created = api.post("/notes", {"text": text})
    assert status == 201
    status, body = api.get(f"/notes/search?q={token}")
    assert status == 200  # AC-notes-022/1
    by_id = {n["id"]: n for n in body["notes"]}
    assert created["id"] in by_id and by_id[created["id"]]["text"] == text  # AC-notes-022/2


def test_AC_notes_023_non_matching_excluded(api, record_property):
    record_property("wi", "AC-notes-023")
    token = _token()
    status, match = api.post("/notes", {"text": f"Fabrika Raporu {token.upper()}"})
    assert status == 201
    status, other = api.post("/notes", {"text": "Alışveriş listesi"})
    assert status == 201
    status, body = api.get(f"/notes/search?q={token}")
    assert status == 200
    assert match["id"] in [n["id"] for n in body["notes"]]
    assert other["id"] not in [n["id"] for n in body["notes"]]  # AC-notes-023/1


def test_AC_notes_024_search_ascending_order(api, record_property):
    record_property("wi", "AC-notes-024")
    token = _token()
    status, first = api.post("/notes", {"text": f"rapor bir {token}"})
    assert status == 201
    status, second = api.post("/notes", {"text": f"rapor iki {token}"})
    assert status == 201
    status, body = api.get(f"/notes/search?q={token}")
    assert status == 200  # AC-notes-024/1
    ids = [n["id"] for n in body["notes"]]
    assert first["id"] in ids and second["id"] in ids
    assert ids.index(first["id"]) < ids.index(second["id"])  # AC-notes-024/2


def test_AC_notes_025_deleted_not_searchable(api, record_property):
    record_property("wi", "AC-notes-025")
    token = _token()
    status, created = api.post("/notes", {"text": f"Fabrika Raporu {token}"})
    assert status == 201
    status, _ = api.delete(f"/notes/{created['id']}")
    assert status == 200
    status, body = api.get(f"/notes/search?q={token}")
    assert status == 200
    assert created["id"] not in [n["id"] for n in body["notes"]]  # AC-notes-025/1


def test_AC_notes_026_no_match(api, record_property):
    record_property("wi", "AC-notes-026")
    status, body = api.get(f"/notes/search?q=zzz-yok-{_token()}")
    assert status == 200  # AC-notes-026/1
    assert body == {"notes": []}  # AC-notes-026/2


def test_AC_notes_027_q_missing(api, record_property):
    record_property("wi", "AC-notes-027")
    status, body = api.get("/notes/search")
    assert status == 400  # AC-notes-027/1
    assert "error" in (body or {})  # AC-notes-027/2


def test_AC_notes_028_q_blank(api, record_property):
    record_property("wi", "AC-notes-028")
    status, body = api.get("/notes/search?q=")
    assert status == 400  # AC-notes-028/1
    assert "error" in (body or {})  # AC-notes-028/2
    status, body = api.get("/notes/search?q=%20%20")
    assert status == 400
    assert "error" in (body or {})


def test_AC_notes_029_reverse_text(api, record_property):
    record_property("wi", "AC-notes-029")
    status, created = api.post("/notes", {"text": "abc"})
    assert status == 201
    status, body = api.get(f"/notes/{created['id']}/reverse")
    assert status == 200  # AC-notes-029/1
    assert body == {"text": "cba"}  # AC-notes-029/2


def test_AC_notes_030_reverse_multiple_words(api, record_property):
    record_property("wi", "AC-notes-030")
    status, created = api.post("/notes", {"text": "bir iki"})
    assert status == 201
    status, body = api.get(f"/notes/{created['id']}/reverse")
    assert body == {"text": "iki rib"}  # AC-notes-030/1


def test_AC_notes_031_reverse_single_char(api, record_property):
    record_property("wi", "AC-notes-031")
    status, created = api.post("/notes", {"text": "a"})
    assert status == 201
    status, body = api.get(f"/notes/{created['id']}/reverse")
    assert body == {"text": "a"}  # AC-notes-031/1


def test_AC_notes_032_reverse_keeps_stored_note(api, record_property):
    record_property("wi", "AC-notes-032")
    status, created = api.post("/notes", {"text": "abc"})
    assert status == 201
    status, reversed_body = api.get(f"/notes/{created['id']}/reverse")
    assert status == 200 and reversed_body == {"text": "cba"}
    status, body = api.get(f"/notes/{created['id']}")
    assert body["text"] == "abc"  # AC-notes-032/1


def test_AC_notes_033_reverse_missing(api, record_property):
    record_property("wi", "AC-notes-033")
    note_id = _create(api)
    status, _ = api.delete(f"/notes/{note_id}")
    assert status == 200
    status, body = api.get(f"/notes/{note_id}/reverse")
    assert status == 404  # AC-notes-033/1
    assert "error" in (body or {})  # AC-notes-033/2
