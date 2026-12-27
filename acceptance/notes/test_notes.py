"""notes capability'sinin acceptance test'leri."""
import json
import urllib.error
import urllib.request
import uuid
from urllib.parse import urlencode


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
    assert ids.index(second["id"]) < ids.index(first["id"])  # AC-notes-003/3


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


def _create_exact_note(api, text, **fields):
    """Metni senaryoda yazdığı gibi olan bir not oluşturur."""
    status, created = api.post("/notes", {"text": text, **fields})
    assert status == 201
    return created


def _delete_all_notes(api):
    """Ortam paylaşıldığı için önceden var olan notlar API üzerinden silinir."""
    _, existing = api.get("/notes")
    for note in (existing or {}).get("notes", []):
        api.delete(f"/notes/{note['id']}")


def _search(api, q):
    """-> (status, cevap gövdesi)"""
    return api.get("/notes?" + urlencode({"q": q}))


def _found_notes(api, q):
    """-> {id: not}"""
    status, body = _search(api, q)
    assert status == 200
    return {note["id"]: note for note in body["notes"]}


def test_AC_notes_020_only_matching_notes_are_listed(api, record_property):
    record_property("wi", "AC-notes-020")
    first = _create_exact_note(api, "süt al")
    other = _create_exact_note(api, "fatura öde")
    second = _create_exact_note(api, "yarın süt iade et")
    status, body = _search(api, "süt")
    assert status == 200  # AC-notes-020/1
    ids = [note["id"] for note in body["notes"]]
    listed = {note["id"]: note["text"] for note in body["notes"]}
    assert (listed.get(first["id"]), listed.get(second["id"])) == (first["text"], second["text"])  # AC-notes-020/2
    assert ids.index(second["id"]) < ids.index(first["id"])  # AC-notes-020/3
    assert other["id"] not in ids  # AC-notes-020/4


def test_AC_notes_021_case_is_ignored(api, record_property):
    record_property("wi", "AC-notes-021")
    note = _create_exact_note(api, "Şeker Al")
    found = _found_notes(api, "şEKER")
    assert note["id"] in found  # AC-notes-021/1
    assert found[note["id"]]["text"] == "Şeker Al"  # AC-notes-021/2


def test_AC_notes_022_dotted_and_dotless_i_are_equal(api, record_property):
    record_property("wi", "AC-notes-022")
    city = _create_exact_note(api, "İZMİR")
    water = _create_exact_note(api, "ILIK SU")
    interface = _create_exact_note(api, "API notu")
    by_izmir, by_ilik, by_api = [_found_notes(api, q) for q in ("izmir", "ılık", "api")]
    assert city["id"] in by_izmir  # AC-notes-022/1
    assert water["id"] in by_ilik  # AC-notes-022/2
    assert interface["id"] in by_api  # AC-notes-022/3


def test_AC_notes_023_no_matching_note(api, record_property):
    record_property("wi", "AC-notes-023")
    _delete_all_notes(api)
    _create_exact_note(api, "süt al")
    status, body = _search(api, "ekmek")
    assert status == 200  # AC-notes-023/1
    assert body["notes"] == []  # AC-notes-023/2


def test_AC_notes_024_blank_query_lists_all_notes(api, record_property):
    record_property("wi", "AC-notes-024")
    first = _create_exact_note(api, "süt al")
    second = _create_exact_note(api, "fatura")
    status, body = _search(api, "   ")
    assert status == 200  # AC-notes-024/1
    assert {first["id"], second["id"]} <= {note["id"] for note in body["notes"]}  # AC-notes-024/2


def test_AC_notes_025_query_is_stripped(api, record_property):
    record_property("wi", "AC-notes-025")
    note = _create_exact_note(api, "süt al")
    found = _found_notes(api, "  süt  ")
    assert note["id"] in found  # AC-notes-025/1


def test_AC_notes_026_special_characters_are_plain_text(api, record_property):
    record_property("wi", "AC-notes-026")
    literal = _create_exact_note(api, "a.b")
    other = _create_exact_note(api, "axb")
    found = _found_notes(api, "a.b")
    assert literal["id"] in found  # AC-notes-026/1
    assert other["id"] not in found  # AC-notes-026/2


def test_AC_notes_027_query_longer_than_note_limit(api, record_property):
    record_property("wi", "AC-notes-027")
    _create_exact_note(api, "süt al")
    status, body = _search(api, "a" * 1001)
    assert status == 200  # AC-notes-027/1
    assert body["notes"] == []  # AC-notes-027/2


def test_AC_notes_028_color_is_kept_but_not_searched(api, record_property):
    record_property("wi", "AC-notes-028")
    _delete_all_notes(api)
    note = _create_exact_note(api, "süt al", color="blue")
    by_text = _found_notes(api, "süt")
    status, by_color = _search(api, "blue")
    assert by_text.get(note["id"], {}).get("color") == "blue"  # AC-notes-028/1
    assert status == 200 and by_color["notes"] == []  # AC-notes-028/2


def _note_count(api):
    """`GET /notes` cevabındaki `count` değeri."""
    status, body = api.get("/notes")
    assert status == 200
    assert type(body.get("count")) is int, "cevapta tam sayı `count` alanı yok"
    return body["count"]


def test_AC_notes_029_list_has_note_count(api, record_property):
    record_property("wi", "AC-notes-029")
    _create_note(api, "sayılan birinci")
    _create_note(api, "sayılan ikinci")
    status, body = api.get("/notes")
    assert status == 200  # AC-notes-029/1
    assert type(body.get("count")) is int and body["count"] == len(body["notes"])  # AC-notes-029/2


def test_AC_notes_030_count_is_zero_without_notes(api, record_property):
    record_property("wi", "AC-notes-030")
    _delete_all_notes(api)
    status, body = api.get("/notes")
    assert status == 200  # AC-notes-030/1
    assert body.get("count") == 0  # AC-notes-030/2


def test_AC_notes_031_new_note_increases_count(api, record_property):
    record_property("wi", "AC-notes-031")
    before = _note_count(api)
    _create_note(api, "sayıyı artıran")
    assert _note_count(api) == before + 1  # AC-notes-031/1


def test_AC_notes_032_deleted_note_is_not_counted(api, record_property):
    record_property("wi", "AC-notes-032")
    note = _create_note(api, "sayıdan düşecek")
    before = _note_count(api)
    status, _ = api.delete(f"/notes/{note['id']}")
    assert status == 204
    assert _note_count(api) == before - 1  # AC-notes-032/1


def test_AC_notes_033_search_counts_matching_notes(api, record_property):
    record_property("wi", "AC-notes-033")
    phrase = uuid.uuid4().hex
    _create_exact_note(api, f"birinci {phrase}")
    _create_exact_note(api, f"ikinci {phrase}")
    _create_exact_note(api, "ifadeyi taşımayan not")
    status, body = _search(api, phrase)
    assert status == 200  # AC-notes-033/1
    assert body.get("count") == 2  # AC-notes-033/2


def test_AC_notes_034_delete_all_notes(api, record_property):
    record_property("wi", "AC-notes-034")
    created = [_create_note(api, "toplu silinecek"), _create_exact_note(api, "toplu silinecek renkli", color="blue")]
    status, body = api.delete("/notes")
    assert status == 204  # AC-notes-034/1
    assert body is None  # AC-notes-034/2
    _, listing = api.get("/notes")
    assert listing["notes"] == []  # AC-notes-034/3
    assert listing.get("count") == 0  # AC-notes-034/4
    assert [api.get(f"/notes/{note['id']}")[0] for note in created] == [404, 404]  # AC-notes-034/5


def test_AC_notes_035_delete_all_without_notes(api, record_property):
    record_property("wi", "AC-notes-035")
    _delete_all_notes(api)
    status, body = api.delete("/notes")
    assert status == 204  # AC-notes-035/1
    assert body is None  # AC-notes-035/2


def test_AC_notes_036_new_note_after_delete_all(api, record_property):
    record_property("wi", "AC-notes-036")
    deleted = _create_note(api, "toplu silinen")
    status, _ = api.delete("/notes")
    assert status == 204
    status, created = api.post("/notes", {"text": f"silmeden sonra {uuid.uuid4().hex[:8]}"})
    assert status == 201  # AC-notes-036/1
    assert created["id"] != deleted["id"]  # AC-notes-036/2
    assert list(_listed_notes(api)) == [created["id"]]  # AC-notes-036/3


def test_AC_notes_037_delete_all_with_query_is_rejected(api, record_property):
    record_property("wi", "AC-notes-037")
    first = _create_exact_note(api, "süt al")
    second = _create_exact_note(api, "fatura")
    responses = [api.delete(path) for path in ("/notes?" + urlencode({"q": "süt"}), "/notes?q=")]
    assert [status for status, _ in responses] == [400, 400]  # AC-notes-037/1
    assert [(body or {}).get("error") for _, body in responses] == ["Toplu silme sorgu parametresi kabul etmez"] * 2  # AC-notes-037/2
    assert {first["id"], second["id"]} <= set(_listed_notes(api))  # AC-notes-037/3


def test_AC_notes_038_delete_with_empty_id_deletes_nothing(api, record_property):
    record_property("wi", "AC-notes-038")
    note = _create_note(api, "kimliksiz silmede kalacak")
    status, _ = api.delete("/notes/")
    assert status == 404  # AC-notes-038/1
    assert note["id"] in _listed_notes(api)  # AC-notes-038/2


def _patch(api, note_id, body):
    """-> (status, cevap gövdesi)"""
    status, response = api.call("PATCH", f"/notes/{note_id}", body)
    return status, response or {}


def _read_note(api, note_id):
    status, note = api.get(f"/notes/{note_id}")
    assert status == 200
    return note


def test_AC_notes_039_edit_note_text(api, record_property):
    record_property("wi", "AC-notes-039")
    note = _create_exact_note(api, "süt al")
    status, body = _patch(api, note["id"], {"text": "ekmek al"})
    assert status == 200  # AC-notes-039/1
    assert body.get("id") == note["id"]  # AC-notes-039/2
    assert body.get("text") == "ekmek al"  # AC-notes-039/3
    assert _read_note(api, note["id"])["text"] == "ekmek al"  # AC-notes-039/4


def test_AC_notes_040_edited_note_in_list_and_search(api, record_property):
    record_property("wi", "AC-notes-040")
    first = _create_exact_note(api, "süt al")
    second = _create_exact_note(api, "fatura öde")
    count_before = _note_count(api)
    _patch(api, first["id"], {"text": "ekmek al"})
    status, body = api.get("/notes")
    assert status == 200
    ids = [note["id"] for note in body["notes"]]
    assert ids.index(second["id"]) < ids.index(first["id"])  # AC-notes-040/1
    assert body.get("count") == count_before  # AC-notes-040/2
    assert first["id"] in _found_notes(api, "ekmek")  # AC-notes-040/3
    assert first["id"] not in _found_notes(api, "süt")  # AC-notes-040/4


def test_AC_notes_041_edit_keeps_color(api, record_property):
    record_property("wi", "AC-notes-041")
    status, note = api.post("/notes", {"text": f"mavi not {uuid.uuid4().hex[:8]}", "color": "blue"})
    assert status == 201
    status, body = _patch(api, note["id"], {"text": "yeni metin", "color": "red"})
    assert status == 200  # AC-notes-041/1
    assert body.get("color") == "blue"  # AC-notes-041/2
    assert _read_note(api, note["id"]).get("color") == "blue"  # AC-notes-041/3


def test_AC_notes_042_edit_with_empty_or_invalid_text(api, record_property):
    record_property("wi", "AC-notes-042")
    note = _create_exact_note(api, "süt al")
    bodies = [{}, {"text": ""}, {"text": "   "}, {"text": 5}, ["ekmek"]]
    responses = [_patch(api, note["id"], body) for body in bodies]
    assert [status for status, _ in responses] == [400] * 5  # AC-notes-042/1
    assert [body.get("error") for _, body in responses] == ["Not metni boş olamaz"] * 5  # AC-notes-042/2
    assert _read_note(api, note["id"])["text"] == "süt al"  # AC-notes-042/3


def test_AC_notes_043_edit_with_1001_characters(api, record_property):
    record_property("wi", "AC-notes-043")
    note = _create_exact_note(api, "süt al")
    status, body = _patch(api, note["id"], {"text": _text_of_length(1001)})
    assert status == 400  # AC-notes-043/1
    assert body.get("error") == "Not en fazla 1000 karakter olabilir"  # AC-notes-043/2
    assert _read_note(api, note["id"])["text"] == "süt al"  # AC-notes-043/3


def test_AC_notes_044_edit_strips_surrounding_whitespace(api, record_property):
    record_property("wi", "AC-notes-044")
    note = _create_note(api, "boşluklu düzenlenecek")
    text = _text_of_length(1000)
    status, body = _patch(api, note["id"], {"text": f"   {text}   "})
    assert status == 200  # AC-notes-044/1
    assert body.get("text") == text  # AC-notes-044/2


def test_AC_notes_045_edit_missing_note(api, record_property):
    record_property("wi", "AC-notes-045")
    deleted = _create_note(api, "silinip düzenlenecek")
    status, _ = api.delete(f"/notes/{deleted['id']}")
    assert status == 204
    missing_ids = (deleted["id"] + 1_000_000, deleted["id"])
    responses = [_patch(api, note_id, {"text": "ekmek al"}) for note_id in missing_ids]
    assert [status for status, _ in responses] == [404, 404]  # AC-notes-045/1
    assert [body.get("error") for _, body in responses] == ["Not bulunamadı"] * 2  # AC-notes-045/2
    assert [api.get(f"/notes/{note_id}")[0] for note_id in missing_ids] == [404, 404]  # AC-notes-045/3


def _patch_raw(api, note_id, data):
    """JSON olarak kodlanmadan, verilen byte'larla PATCH gönderir. -> (status, cevap gövdesi)"""
    request = urllib.request.Request(f"{api.base_url}/notes/{note_id}", data=data, method="PATCH",
                                     headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            status, raw = response.status, response.read()
    except urllib.error.HTTPError as error:
        status, raw = error.code, error.read()
    try:
        return status, json.loads(raw) if raw else {}
    except json.JSONDecodeError:
        return status, {}


def test_AC_notes_046_edit_with_unparseable_body(api, record_property):
    record_property("wi", "AC-notes-046")
    note = _create_exact_note(api, "süt al")
    status, body = _patch_raw(api, note["id"], b'{"text": ')
    assert status == 400  # AC-notes-046/1
    assert body.get("error") == "Geçersiz JSON"  # AC-notes-046/2
    assert _read_note(api, note["id"])["text"] == "süt al"  # AC-notes-046/3


def _unique_tag():
    """Ortam paylaşıldığı için başka hiçbir notta olmayan bir etiket."""
    return f"etiket-{uuid.uuid4().hex[:8]}"


def _post_tagged_note(api, tags):
    """-> (status, cevap gövdesi, gönderilen metin)"""
    text = f"etiketli not {uuid.uuid4().hex[:8]}"
    status, body = api.post("/notes", {"text": text, "tags": tags})
    return status, body or {}, text


def _by_tag(api, tag, **params):
    """-> (status, cevap gövdesi)"""
    return api.get("/notes?" + urlencode({"tag": tag, **params}))


def test_AC_notes_047_create_and_read_tagged_note(api, record_property):
    record_property("wi", "AC-notes-047")
    status, created, _ = _post_tagged_note(api, ["iş", "acil"])
    assert status == 201  # AC-notes-047/1
    assert created.get("tags") == ["iş", "acil"]  # AC-notes-047/2
    assert _read_note(api, created["id"]).get("tags") == ["iş", "acil"]  # AC-notes-047/3
    status, body = api.get("/notes")
    assert status == 200
    listed = {note["id"]: note for note in body["notes"]}
    assert listed.get(created["id"], {}).get("tags") == ["iş", "acil"]  # AC-notes-047/4


def test_AC_notes_048_note_without_tags(api, record_property):
    record_property("wi", "AC-notes-048")
    bodies = [{}, {"tags": None}, {"tags": []}]
    responses = [api.post("/notes", {"text": f"etiketsiz not {uuid.uuid4().hex[:8]}", **body}) for body in bodies]
    assert [status for status, _ in responses] == [201] * 3  # AC-notes-048/1
    assert ["tags" in created for _, created in responses] == [False] * 3  # AC-notes-048/2
    assert ["tags" in _read_note(api, created["id"]) for _, created in responses] == [False] * 3  # AC-notes-048/3


def test_AC_notes_049_tags_are_stripped_and_deduplicated(api, record_property):
    record_property("wi", "AC-notes-049")
    status, created, _ = _post_tagged_note(api, [" İş ", "iş", "ev"])
    assert status == 201  # AC-notes-049/1
    assert created.get("tags") == ["İş", "ev"]  # AC-notes-049/2


def test_AC_notes_050_invalid_tags_rejected(api, record_property):
    record_property("wi", "AC-notes-050")
    invalid = ["iş", 5, {}, [5], [None], [""], ["ev", "   "]]
    responses = [_post_tagged_note(api, tags) for tags in invalid]
    assert [status for status, _, _ in responses] == [400] * 7  # AC-notes-050/1
    errors = [body.get("error") for _, body, _ in responses]
    assert errors == ["Etiketler boş olmayan metinlerden oluşan bir liste olmalı"] * 7  # AC-notes-050/2
    assert {text for _, _, text in responses}.isdisjoint(_listed_notes(api).values())  # AC-notes-050/3


def test_AC_notes_051_tags_at_the_limit_accepted(api, record_property):
    record_property("wi", "AC-notes-051")
    tags = [f"{number:02d}".ljust(30, "a") for number in range(10)]
    status, created, _ = _post_tagged_note(api, tags)
    assert status == 201  # AC-notes-051/1
    assert created.get("tags") == tags  # AC-notes-051/2


def test_AC_notes_052_tag_longer_than_30_characters(api, record_property):
    record_property("wi", "AC-notes-052")
    status, body, text = _post_tagged_note(api, ["a" * 31])
    assert status == 400  # AC-notes-052/1
    assert body.get("error") == "Etiket en fazla 30 karakter olabilir"  # AC-notes-052/2
    assert text not in _listed_notes(api).values()  # AC-notes-052/3


def test_AC_notes_053_more_than_10_tags(api, record_property):
    record_property("wi", "AC-notes-053")
    status, body, text = _post_tagged_note(api, [f"etiket {number}" for number in range(11)])
    assert status == 400  # AC-notes-053/1
    assert body.get("error") == "Bir notta en fazla 10 etiket olabilir"  # AC-notes-053/2
    assert text not in _listed_notes(api).values()  # AC-notes-053/3


def test_AC_notes_054_only_tagged_notes_are_listed(api, record_property):
    record_property("wi", "AC-notes-054")
    tag = _unique_tag()
    first = _create_exact_note(api, "etiketli birinci", tags=[tag])
    _create_exact_note(api, "etiketsiz")
    _create_exact_note(api, "başka etiketli", tags=[_unique_tag()])
    second = _create_exact_note(api, "etiketli ikinci", tags=[tag])
    status, body = _by_tag(api, tag)
    assert status == 200  # AC-notes-054/1
    assert [note["id"] for note in body["notes"]] == [second["id"], first["id"]]  # AC-notes-054/2
    assert body.get("count") == 2  # AC-notes-054/3


def test_AC_notes_055_tag_case_and_surrounding_whitespace(api, record_property):
    record_property("wi", "AC-notes-055")
    note = _create_exact_note(api, "harf ayrımı notu", tags=["İş"])
    status, body = _by_tag(api, "  ış  ")
    assert status == 200
    listed = {found["id"]: found for found in body["notes"]}
    assert note["id"] in listed  # AC-notes-055/1
    assert listed[note["id"]].get("tags") == ["İş"]  # AC-notes-055/2


def test_AC_notes_056_only_the_whole_tag_matches(api, record_property):
    record_property("wi", "AC-notes-056")
    # Ortam paylaşıldığı için `ev` etiketli eski notlar sonucu bozmasın.
    _delete_all_notes(api)
    _create_exact_note(api, "alışveriş listesi", tags=["evrak"])
    responses = [_by_tag(api, tag) for tag in ("ev", "alışveriş")]
    assert [status for status, _ in responses] == [200, 200]  # AC-notes-056/1
    assert [body["notes"] for _, body in responses] == [[], []]  # AC-notes-056/2


def test_AC_notes_057_tag_and_query_together(api, record_property):
    record_property("wi", "AC-notes-057")
    milk = _create_exact_note(api, "süt al", tags=["ev"])
    bill = _create_exact_note(api, "fatura öde", tags=["ev"])
    report = _create_exact_note(api, "süt raporu", tags=["iş"])
    status, body = _by_tag(api, "ev", q="süt")
    assert status == 200
    ids = {note["id"] for note in body["notes"]}
    assert milk["id"] in ids  # AC-notes-057/1
    assert ids.isdisjoint({bill["id"], report["id"]})  # AC-notes-057/2


def test_AC_notes_058_blank_tag_lists_all_notes(api, record_property):
    record_property("wi", "AC-notes-058")
    tagged = _create_exact_note(api, "etiketli", tags=["ev"])
    untagged = _create_exact_note(api, "etiketsiz")
    responses = [_by_tag(api, tag) for tag in ("", "   ")]
    assert [status for status, _ in responses] == [200, 200]  # AC-notes-058/1
    expected = {tagged["id"], untagged["id"]}
    assert all(expected <= {note["id"] for note in body["notes"]} for _, body in responses)  # AC-notes-058/2


def test_AC_notes_059_edit_keeps_tags(api, record_property):
    record_property("wi", "AC-notes-059")
    note = _create_exact_note(api, "süt al", tags=["ev"])
    status, body = _patch(api, note["id"], {"text": "ekmek al", "tags": ["iş"]})
    assert status == 200  # AC-notes-059/1
    assert body.get("tags") == ["ev"]  # AC-notes-059/2
    assert _read_note(api, note["id"]).get("tags") == ["ev"]  # AC-notes-059/3
    status, listing = _by_tag(api, "ev")
    assert status == 200
    assert note["id"] in [found["id"] for found in listing["notes"]]  # AC-notes-059/4
