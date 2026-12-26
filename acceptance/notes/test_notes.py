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


def _create_note(api, label):
    status, created = api.post("/notes", {"text": f"{label} {uuid.uuid4().hex[:8]}"})
    assert status == 201
    return created


def _listed_notes(api):
    status, body = api.get("/notes")
    assert status == 200
    return {note["id"]: note["text"] for note in body["notes"]}


def test_AC_notes_003_created_notes_are_listed(api, record_property):
    record_property("wi", "AC-notes-003")
    first = _create_note(api, "birinci")
    second = _create_note(api, "ikinci")
    status, body = api.get("/notes")
    assert status == 200  # AC-notes-003/1
    ids = [note["id"] for note in body["notes"]]
    listed = {note["id"]: note["text"] for note in body["notes"]}
    assert (listed.get(first["id"]), listed.get(second["id"])) == (first["text"], second["text"])  # AC-notes-003/2
    assert ids.index(first["id"]) < ids.index(second["id"])  # AC-notes-003/3


def test_AC_notes_004_empty_list(api, record_property):
    record_property("wi", "AC-notes-004")
    # GIVEN: ortam paylaşıldığı için önceden var olan notlar API üzerinden silinir.
    _, existing = api.get("/notes")
    for note in (existing or {}).get("notes", []):
        api.delete(f"/notes/{note['id']}")
    status, body = api.get("/notes")
    assert status == 200  # AC-notes-004/1
    assert body["notes"] == []  # AC-notes-004/2


def test_AC_notes_005_delete_note(api, record_property):
    record_property("wi", "AC-notes-005")
    first = _create_note(api, "silinecek")
    second = _create_note(api, "kalacak")
    status, body = api.delete(f"/notes/{first['id']}")
    assert status == 204  # AC-notes-005/1
    assert body is None  # AC-notes-005/2
    status, _ = api.get(f"/notes/{first['id']}")
    assert status == 404  # AC-notes-005/3
    listed = _listed_notes(api)
    assert first["id"] not in listed  # AC-notes-005/4
    assert listed.get(second["id"]) == second["text"]  # AC-notes-005/5


def test_AC_notes_006_delete_missing_note(api, record_property):
    record_property("wi", "AC-notes-006")
    deleted = _create_note(api, "iki kez silinecek")
    status, _ = api.delete(f"/notes/{deleted['id']}")
    assert status == 204
    never_created_id = deleted["id"] + 1_000_000
    responses = [api.delete(f"/notes/{note_id}") for note_id in (never_created_id, deleted["id"])]
    assert [status for status, _ in responses] == [404, 404]  # AC-notes-006/1
    assert [(body or {}).get("error") for _, body in responses] == ["Not bulunamadı"] * 2  # AC-notes-006/2


def test_AC_notes_007_deleted_id_is_not_reused(api, record_property):
    record_property("wi", "AC-notes-007")
    deleted = _create_note(api, "son not")
    status, _ = api.delete(f"/notes/{deleted['id']}")
    assert status == 204
    created = _create_note(api, "yeni not")
    assert created["id"] != deleted["id"]  # AC-notes-007/1


def _text_of_length(length):
    """Tam `length` karakterlik, her çağrıda farklı ve boşluk içermeyen metin."""
    return uuid.uuid4().hex.ljust(length, "a")


def test_AC_notes_008_exactly_1000_characters(api, record_property):
    record_property("wi", "AC-notes-008")
    text = _text_of_length(1000)
    status, created = api.post("/notes", {"text": text})
    assert status == 201  # AC-notes-008/1
    status, read = api.get(f"/notes/{created['id']}")
    assert status == 200 and read["text"] == text  # AC-notes-008/2


def test_AC_notes_009_1001_characters_rejected(api, record_property):
    record_property("wi", "AC-notes-009")
    text = _text_of_length(1001)
    status, body = api.post("/notes", {"text": text})
    assert status == 400  # AC-notes-009/1
    assert (body or {}).get("error") == "Not en fazla 1000 karakter olabilir"  # AC-notes-009/2
    assert "id" not in (body or {})  # AC-notes-009/3
    assert text not in _listed_notes(api).values()  # AC-notes-009/4


def test_AC_notes_010_surrounding_whitespace_not_counted(api, record_property):
    record_property("wi", "AC-notes-010")
    text = _text_of_length(1000)
    status, created = api.post("/notes", {"text": f"   {text}   "})
    assert status == 201  # AC-notes-010/1
    assert created["text"] == text  # AC-notes-010/2


def test_AC_notes_011_limit_counts_characters_not_bytes(api, record_property):
    record_property("wi", "AC-notes-011")
    text = "ş" * 1000
    status, created = api.post("/notes", {"text": text})
    assert status == 201  # AC-notes-011/1
    assert created["text"] == text  # AC-notes-011/2


COLOR_ERROR = "Renk yellow, blue, green ya da red olmalı"


def _post_colored_note(api, color):
    """-> (status, cevap gövdesi, gönderilen metin)"""
    text = f"renkli not {uuid.uuid4().hex[:8]}"
    status, body = api.post("/notes", {"text": text, "color": color})
    return status, body or {}, text


def test_AC_notes_012_create_and_read_colored_note(api, record_property):
    record_property("wi", "AC-notes-012")
    status, created, _ = _post_colored_note(api, "yellow")
    assert status == 201  # AC-notes-012/1
    assert created.get("color") == "yellow"  # AC-notes-012/2
    status, read = api.get(f"/notes/{created['id']}")
    assert status == 200 and read.get("color") == "yellow"  # AC-notes-012/3


def test_AC_notes_013_color_in_list(api, record_property):
    record_property("wi", "AC-notes-013")
    status, created, _ = _post_colored_note(api, "blue")
    assert status == 201
    status, body = api.get("/notes")
    assert status == 200
    listed = {note["id"]: note for note in body["notes"]}
    assert listed.get(created["id"], {}).get("color") == "blue"  # AC-notes-013/1


def test_AC_notes_014_all_valid_colors(api, record_property):
    record_property("wi", "AC-notes-014")
    colors = ["yellow", "blue", "green", "red"]
    responses = [_post_colored_note(api, color) for color in colors]
    assert [status for status, _, _ in responses] == [201] * 4  # AC-notes-014/1
    assert [body.get("color") for _, body, _ in responses] == colors  # AC-notes-014/2


def test_AC_notes_015_uppercase_color(api, record_property):
    record_property("wi", "AC-notes-015")
    status, created, _ = _post_colored_note(api, "Green")
    assert status == 201  # AC-notes-015/1
    assert created.get("color") == "green"  # AC-notes-015/2


def test_AC_notes_016_note_without_color(api, record_property):
    record_property("wi", "AC-notes-016")
    status, created = api.post("/notes", {"text": f"renksiz not {uuid.uuid4().hex[:8]}"})
    assert status == 201  # AC-notes-016/1
    assert "color" not in created  # AC-notes-016/2
    status, read = api.get(f"/notes/{created['id']}")
    assert status == 200 and "color" not in read  # AC-notes-016/3


def test_AC_notes_017_null_color(api, record_property):
    record_property("wi", "AC-notes-017")
    status, created, _ = _post_colored_note(api, None)
    assert status == 201  # AC-notes-017/1
    assert "color" not in created  # AC-notes-017/2


def test_AC_notes_018_unlisted_color_rejected(api, record_property):
    record_property("wi", "AC-notes-018")
    status, body, text = _post_colored_note(api, "purple")
    assert status == 400  # AC-notes-018/1
    assert body.get("error") == COLOR_ERROR  # AC-notes-018/2
    assert "id" not in body  # AC-notes-018/3
    assert text not in _listed_notes(api).values()  # AC-notes-018/4


def test_AC_notes_019_non_string_or_blank_color_rejected(api, record_property):
    record_property("wi", "AC-notes-019")
    responses = [_post_colored_note(api, color) for color in (5, ["red"], "", "   ")]
    assert [status for status, _, _ in responses] == [400] * 4  # AC-notes-019/1
    assert [body.get("error") for _, body, _ in responses] == [COLOR_ERROR] * 4  # AC-notes-019/2


def test_AC_notes_023_unexpired_note_is_kept(api, record_property):
    record_property("wi", "AC-notes-023")
    created = _create_note(api, "yeni eklenen")
    status, read = api.get(f"/notes/{created['id']}")
    assert status == 200  # AC-notes-023/1
    assert read["text"] == created["text"]  # AC-notes-023/2
