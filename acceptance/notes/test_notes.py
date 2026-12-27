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
    created = [_create_note(api, "toplu silinecek birinci"), _create_note(api, "toplu silinecek ikinci")]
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


def _post_colored_note(api, color):
    """-> (status, cevap gövdesi)"""
    status, body = api.post("/notes", {"text": f"renk gönderilen not {uuid.uuid4().hex[:8]}", "color": color})
    return status, body or {}


def test_AC_notes_069_sent_color_is_ignored(api, record_property):
    record_property("wi", "AC-notes-069")
    status, created = _post_colored_note(api, "yellow")
    assert status == 201  # AC-notes-069/1
    assert "color" not in created  # AC-notes-069/2
    status, read = api.get(f"/notes/{created['id']}")
    assert status == 200 and "color" not in read  # AC-notes-069/3
    status, body = api.get("/notes")
    assert status == 200
    listed = {note["id"]: note for note in body["notes"]}
    assert created["id"] in listed and "color" not in listed[created["id"]]  # AC-notes-069/4


def test_AC_notes_070_formerly_invalid_colors_are_accepted(api, record_property):
    record_property("wi", "AC-notes-070")
    responses = [_post_colored_note(api, color) for color in ("purple", 5, ["red"], "", None)]
    assert [status for status, _ in responses] == [201] * 5  # AC-notes-070/1
    assert ["color" in body for _, body in responses] == [False] * 5  # AC-notes-070/2


def test_AC_notes_071_edit_ignores_color(api, record_property):
    record_property("wi", "AC-notes-071")
    status, note = _post_colored_note(api, "blue")
    assert status == 201
    status, body = _patch(api, note["id"], {"text": "yeni metin", "color": "red"})
    assert status == 200  # AC-notes-071/1
    assert body.get("text") == "yeni metin"  # AC-notes-071/2
    assert "color" not in body  # AC-notes-071/3


def _pin(api, note_id):
    """-> (status, cevap gövdesi)"""
    status, body = api.call("POST", f"/notes/{note_id}/pin")
    return status, body or {}


def _unpin(api, note_id):
    """-> (status, cevap gövdesi ya da None)"""
    return api.delete(f"/notes/{note_id}/pin")


def _pin_note(api, note_id):
    """GIVEN adımı: notu sabitler."""
    status, _ = _pin(api, note_id)
    assert status == 200


def _listed_ids(api, path="/notes"):
    status, body = api.get(path)
    assert status == 200
    return [note["id"] for note in body["notes"]]


def test_AC_notes_060_pin_note(api, record_property):
    record_property("wi", "AC-notes-060")
    note = _create_note(api, "sabitlenecek")
    status, body = _pin(api, note["id"])
    assert status == 200  # AC-notes-060/1
    assert body.get("pinned") is True  # AC-notes-060/2
    assert _read_note(api, note["id"]).get("pinned") is True  # AC-notes-060/3


def test_AC_notes_061_pinned_note_is_listed_first(api, record_property):
    record_property("wi", "AC-notes-061")
    milk = _create_exact_note(api, "süt al")
    bill = _create_exact_note(api, "fatura öde")
    meeting = _create_exact_note(api, "toplantı")
    _pin_note(api, milk["id"])
    status, body = api.get("/notes")
    assert status == 200
    ids = [note["id"] for note in body["notes"]]
    listed = {note["id"]: note for note in body["notes"]}
    assert ids.index(milk["id"]) < min(ids.index(meeting["id"]), ids.index(bill["id"]))  # AC-notes-061/1
    assert ids.index(meeting["id"]) < ids.index(bill["id"])  # AC-notes-061/2
    assert listed[milk["id"]].get("pinned") is True  # AC-notes-061/3
    assert "pinned" not in listed[meeting["id"]]  # AC-notes-061/4
    assert body.get("count") == len(body["notes"])  # AC-notes-061/5


def test_AC_notes_062_several_pinned_notes(api, record_property):
    record_property("wi", "AC-notes-062")
    one, two, three, four = [_create_exact_note(api, text) for text in ("bir", "iki", "üç", "dört")]
    for note in (two, three, one):
        _pin_note(api, note["id"])
    ids = _listed_ids(api)
    assert ids.index(three["id"]) < ids.index(two["id"])  # AC-notes-062/1
    assert ids.index(two["id"]) < ids.index(one["id"])  # AC-notes-062/2
    assert ids.index(one["id"]) < ids.index(four["id"])  # AC-notes-062/3


def test_AC_notes_063_unpin_note(api, record_property):
    record_property("wi", "AC-notes-063")
    milk = _create_exact_note(api, "süt al")
    meeting = _create_exact_note(api, "toplantı")
    _pin_note(api, milk["id"])
    status, body = _unpin(api, milk["id"])
    assert status == 204  # AC-notes-063/1
    assert body is None  # AC-notes-063/2
    ids = _listed_ids(api)
    assert ids.index(meeting["id"]) < ids.index(milk["id"])  # AC-notes-063/3
    assert "pinned" not in _read_note(api, milk["id"])  # AC-notes-063/4


def test_AC_notes_064_repeated_pin_and_unpin(api, record_property):
    record_property("wi", "AC-notes-064")
    pinned = _create_note(api, "zaten sabit")
    unpinned = _create_note(api, "sabit olmayan")
    _pin_note(api, pinned["id"])
    post_status, post_body = _pin(api, pinned["id"])
    delete_status, _ = _unpin(api, unpinned["id"])
    assert post_status == 200  # AC-notes-064/1
    assert post_body.get("pinned") is True  # AC-notes-064/2
    assert delete_status == 204  # AC-notes-064/3
    assert {pinned["id"], unpinned["id"]} <= set(_listed_ids(api))  # AC-notes-064/4


def test_AC_notes_065_pin_missing_note(api, record_property):
    record_property("wi", "AC-notes-065")
    deleted = _create_note(api, "silinip sabitlenecek")
    status, _ = api.delete(f"/notes/{deleted['id']}")
    assert status == 204
    missing_ids = (deleted["id"] + 1_000_000, deleted["id"])
    responses = [request(api, note_id) for note_id in missing_ids for request in (_pin, _unpin)]
    assert [status for status, _ in responses] == [404] * 4  # AC-notes-065/1
    assert [(body or {}).get("error") for _, body in responses] == ["Not bulunamadı"] * 4  # AC-notes-065/2


def test_AC_notes_066_edit_keeps_pin(api, record_property):
    record_property("wi", "AC-notes-066")
    note = _create_note(api, "sabitlenip düzenlenecek")
    _pin_note(api, note["id"])
    status, body = _patch(api, note["id"], {"text": "yeni metin", "pinned": False})
    assert status == 200  # AC-notes-066/1
    assert body.get("pinned") is True  # AC-notes-066/2
    assert _read_note(api, note["id"]).get("pinned") is True  # AC-notes-066/3


def test_AC_notes_067_pinned_note_first_in_search(api, record_property):
    record_property("wi", "AC-notes-067")
    phrase = uuid.uuid4().hex
    first = _create_exact_note(api, f"birinci {phrase}")
    second = _create_exact_note(api, f"ikinci {phrase}")
    _pin_note(api, first["id"])
    ids = _listed_ids(api, "/notes?" + urlencode({"q": phrase}))
    assert ids.index(first["id"]) < ids.index(second["id"])  # AC-notes-067/1


def test_AC_notes_068_pinned_note_first_in_tag_list(api, record_property):
    record_property("wi", "AC-notes-068")
    tag = _unique_tag()
    first = _create_exact_note(api, "etiketli birinci", tags=[tag])
    second = _create_exact_note(api, "etiketli ikinci", tags=[tag])
    _pin_note(api, first["id"])
    ids = _listed_ids(api, "/notes?" + urlencode({"tag": tag}))
    assert ids.index(first["id"]) < ids.index(second["id"])  # AC-notes-068/1


def _export(api, query=""):
    """-> (status, header'lar, ham gövde metni). `api.call` header'ları vermediği için doğrudan istek atılır."""
    url = f"{api.base_url}/notes/export" + (f"?{query}" if query else "")
    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            return response.status, response.headers, response.read().decode("utf-8")
    except urllib.error.HTTPError as error:
        return error.code, error.headers, error.read().decode("utf-8")


def test_AC_notes_072_all_notes_are_exported(api, record_property):
    record_property("wi", "AC-notes-072")
    milk = _create_exact_note(api, "süt al", tags=["ev"])
    _create_exact_note(api, "fatura öde")
    _pin_note(api, milk["id"])
    status, headers, raw = _export(api)
    listing_status, listing = api.get("/notes")
    assert listing_status == 200
    assert status == 200  # AC-notes-072/1
    assert headers.get("Content-Type") == "application/json; charset=utf-8"  # AC-notes-072/2
    assert headers.get("Content-Disposition") == 'attachment; filename="notlar.json"'  # AC-notes-072/3
    body = json.loads(raw)
    assert (body.get("notes"), body.get("count")) == (listing["notes"], listing["count"])  # AC-notes-072/4


def test_AC_notes_073_export_without_notes(api, record_property):
    record_property("wi", "AC-notes-073")
    _delete_all_notes(api)
    status, headers, raw = _export(api)
    assert status == 200  # AC-notes-073/1
    assert headers.get("Content-Disposition") == 'attachment; filename="notlar.json"'  # AC-notes-073/2
    body = json.loads(raw)
    assert body.get("notes") == []  # AC-notes-073/3
    assert body.get("count") == 0  # AC-notes-073/4


def test_AC_notes_074_query_parameters_do_not_narrow_export(api, record_property):
    record_property("wi", "AC-notes-074")
    milk = _create_exact_note(api, "süt al", tags=["ev"])
    bill = _create_exact_note(api, "fatura öde")
    status, _, raw = _export(api, urlencode({"q": "süt", "tag": "ev"}))
    assert status == 200  # AC-notes-074/1
    assert {milk["id"], bill["id"]} <= {note["id"] for note in json.loads(raw)["notes"]}  # AC-notes-074/2


def test_AC_notes_075_export_has_no_share_link(api, record_property):
    record_property("wi", "AC-notes-075")
    note = _create_note(api, "paylaşılıp indirilecek")
    status, share = api.call("POST", f"/notes/{note['id']}/share")
    assert status == 201
    token = share["path"].rsplit("/", 1)[-1]
    status, _, raw = _export(api)
    assert status == 200  # AC-notes-075/1
    assert token not in raw  # AC-notes-075/2


def _delete_note(api, note_id):
    """GIVEN/WHEN adımı: tek notu siler."""
    status, _ = api.delete(f"/notes/{note_id}")
    assert status == 204


def _trash(api):
    """-> `GET /trash` cevabının gövdesi"""
    status, body = api.get("/trash")
    assert status == 200
    return body


def _trashed_ids(api):
    return [note["id"] for note in _trash(api)["notes"]]


def _restore(api, note_id):
    """-> (status, cevap gövdesi)"""
    status, body = api.call("POST", f"/trash/{note_id}/restore")
    return status, body or {}


def test_AC_notes_076_deleted_note_is_in_trash(api, record_property):
    record_property("wi", "AC-notes-076")
    note = _create_note(api, "çöpe gidecek")
    _delete_note(api, note["id"])
    status, body = api.get("/trash")
    assert status == 200  # AC-notes-076/1
    trashed = {found["id"]: found["text"] for found in body["notes"]}
    assert trashed.get(note["id"]) == note["text"]  # AC-notes-076/2
    assert body.get("count") == len(body["notes"])  # AC-notes-076/3


def test_AC_notes_077_last_deleted_is_first(api, record_property):
    record_property("wi", "AC-notes-077")
    first = _create_note(api, "sonra silinecek")
    second = _create_note(api, "önce silinecek")
    _delete_note(api, second["id"])
    _delete_note(api, first["id"])
    ids = _trashed_ids(api)
    assert ids.index(first["id"]) < ids.index(second["id"])  # AC-notes-077/1


def test_AC_notes_078_bulk_deleted_notes_are_in_trash(api, record_property):
    record_property("wi", "AC-notes-078")
    first = _create_note(api, "toplu çöpe birinci")
    second = _create_note(api, "toplu çöpe ikinci")
    status, _ = api.delete("/notes")
    assert status == 204
    ids = _trashed_ids(api)
    assert {first["id"], second["id"]} <= set(ids)  # AC-notes-078/1
    assert ids.index(second["id"]) < ids.index(first["id"])  # AC-notes-078/2


def test_AC_notes_085_trashed_note_is_not_exported(api, record_property):
    record_property("wi", "AC-notes-085")
    milk = _create_exact_note(api, "süt al")
    bill = _create_exact_note(api, "fatura öde")
    _delete_note(api, milk["id"])
    status, _, raw = _export(api)
    assert status == 200  # AC-notes-085/1
    exported = {note["id"]: note["text"] for note in json.loads(raw)["notes"]}
    assert milk["id"] not in exported  # AC-notes-085/2
    assert exported.get(bill["id"]) == "fatura öde"  # AC-notes-085/3


def test_AC_notes_079_restore_deleted_note(api, record_property):
    record_property("wi", "AC-notes-079")
    note = _create_exact_note(api, "süt al")
    _delete_note(api, note["id"])
    status, body = _restore(api, note["id"])
    assert status == 200  # AC-notes-079/1
    assert body.get("id") == note["id"]  # AC-notes-079/2
    assert body.get("text") == "süt al"  # AC-notes-079/3
    read_status, read = api.get(f"/notes/{note['id']}")
    assert (read_status, (read or {}).get("text")) == (200, "süt al")  # AC-notes-079/4
    assert note["id"] in _listed_notes(api)  # AC-notes-079/5
    assert note["id"] not in _trashed_ids(api)  # AC-notes-079/6


def test_AC_notes_080_restore_keeps_tags_and_pin(api, record_property):
    record_property("wi", "AC-notes-080")
    note = _create_exact_note(api, "etiketli ve sabit", tags=["ev"])
    _pin_note(api, note["id"])
    _delete_note(api, note["id"])
    status, body = _restore(api, note["id"])
    assert status == 200
    assert body.get("tags") == ["ev"]  # AC-notes-080/1
    assert body.get("pinned") is True  # AC-notes-080/2


def test_AC_notes_081_restored_note_takes_its_old_place(api, record_property):
    record_property("wi", "AC-notes-081")
    first = _create_note(api, "geri gelecek")
    second = _create_note(api, "sonradan oluşturulan")
    _delete_note(api, first["id"])
    status, _ = _restore(api, first["id"])
    assert status == 200
    ids = _listed_ids(api)
    assert ids.index(second["id"]) < ids.index(first["id"])  # AC-notes-081/1


def test_AC_notes_082_restore_bulk_deleted_note(api, record_property):
    record_property("wi", "AC-notes-082")
    first = _create_note(api, "toplu silinip geri gelecek")
    second = _create_note(api, "toplu silinip çöpte kalacak")
    status, _ = api.delete("/notes")
    assert status == 204
    status, _ = _restore(api, first["id"])
    assert status == 200  # AC-notes-082/1
    assert first["id"] in _listed_notes(api)  # AC-notes-082/2
    assert second["id"] in _trashed_ids(api)  # AC-notes-082/3


def test_AC_notes_083_restore_note_not_in_trash(api, record_property):
    record_property("wi", "AC-notes-083")
    kept = _create_note(api, "hiç silinmemiş")
    restored = _create_note(api, "silinip geri getirilmiş")
    _delete_note(api, restored["id"])
    status, _ = _restore(api, restored["id"])
    assert status == 200
    never_created_id = restored["id"] + 1_000_000
    responses = [_restore(api, note_id) for note_id in (never_created_id, kept["id"], restored["id"])]
    assert [status for status, _ in responses] == [404] * 3  # AC-notes-083/1
    assert [body.get("error") for _, body in responses] == ["Not bulunamadı"] * 3  # AC-notes-083/2
    ids = _listed_ids(api)
    assert (ids.count(kept["id"]), ids.count(restored["id"])) == (1, 1)  # AC-notes-083/3


def test_AC_notes_084_trashed_note_cannot_be_edited(api, record_property):
    record_property("wi", "AC-notes-084")
    note = _create_exact_note(api, "süt al")
    _delete_note(api, note["id"])
    patch_status, _ = _patch(api, note["id"], {"text": "ekmek al"})
    status, body = _restore(api, note["id"])
    assert patch_status == 404  # AC-notes-084/1
    assert status == 200
    assert body.get("text") == "süt al"  # AC-notes-084/2
