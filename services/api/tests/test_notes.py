import json
import re
import socket
import threading
from concurrent.futures import ThreadPoolExecutor
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer
from urllib.parse import urlencode

import pytest

from app.notes import EmptyNote, NoteStore
from app.server import Handler


def test_create_assigns_increasing_ids():
    store = NoteStore()
    assert store.create("a")["id"] == 1
    assert store.create("b")["id"] == 2


def test_create_strips_text():
    assert NoteStore().create("  süt al  ")["text"] == "süt al"


def test_empty_text_is_rejected():
    with pytest.raises(EmptyNote):
        NoteStore().create("   ")


def test_get_unknown_returns_none():
    assert NoteStore().get(99) is None


def test_list_all_returns_notes_newest_first(record_property):
    record_property("wi", "add-note-list-delete#1.1")
    store = NoteStore()
    assert store.list_all() == []
    created = [store.create(text) for text in ("c", "a", "b")]
    assert store.list_all() == created[::-1]


def test_list_all_returns_a_copy(record_property):
    record_property("wi", "add-note-list-delete#1.1")
    store = NoteStore()
    first = store.create("a")
    listed = store.list_all()
    store.create("b")
    assert listed == [first]


def test_delete_removes_only_the_given_note(record_property):
    record_property("wi", "add-note-list-delete#1.2")
    store = NoteStore()
    first = store.create("a")
    second = store.create("b")
    assert store.delete(first["id"]) is True
    assert store.get(first["id"]) is None
    assert store.list_all() == [second]
    assert store.delete(first["id"]) is False
    assert store.delete(99) is False


def test_delete_does_not_rewind_ids(record_property):
    record_property("wi", "add-note-list-delete#1.2")
    store = NoteStore()
    store.create("a")
    last = store.create("b")
    store.delete(last["id"])
    assert store.create("c")["id"] > last["id"]


def test_concurrent_delete_succeeds_only_once(record_property):
    record_property("wi", "add-note-list-delete#1.2")
    store = NoteStore()
    note_id = store.create("a")["id"]
    barrier = threading.Barrier(8)

    def delete(_):
        barrier.wait(timeout=10)
        return store.delete(note_id)

    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(delete, range(8)))
    assert results.count(True) == 1


@pytest.fixture
def server_port():
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield server.server_address[1]
    server.shutdown()
    server.server_close()
    thread.join()


@pytest.fixture
def request_json(server_port):
    def request(method, path, body=None):
        conn = HTTPConnection("127.0.0.1", server_port, timeout=10)
        try:
            conn.request(method, path, body=json.dumps(body) if body is not None else None)
            response = conn.getresponse()
            raw = response.read()
            return response.status, json.loads(raw) if raw else None
        finally:
            conn.close()

    return request


def test_get_notes_returns_notes_field(request_json, record_property):
    record_property("wi", "add-note-list-delete#1.3")
    _, first = request_json("POST", "/notes", {"text": "a"})
    _, second = request_json("POST", "/notes", {"text": "b"})
    status, body = request_json("GET", "/notes")
    assert status == 200
    assert [note for note in body["notes"] if note["id"] in (first["id"], second["id"])] == [second, first]


def test_delete_route_removes_note(request_json, record_property):
    record_property("wi", "add-note-list-delete#1.4")
    _, note = request_json("POST", "/notes", {"text": "a"})
    path = f"/notes/{note['id']}"
    assert request_json("DELETE", path) == (204, None)
    assert request_json("GET", path)[0] == 404
    assert request_json("DELETE", path) == (404, {"error": "Not bulunamadı"})


def test_delete_response_has_no_body(server_port, request_json, record_property):
    record_property("wi", "add-note-list-delete#1.5")
    _, note = request_json("POST", "/notes", {"text": "a"})
    # http.client 204 gövdesini okumaz; gövdeyi görmek için ham socket kullanılır.
    with socket.create_connection(("127.0.0.1", server_port), timeout=10) as sock:
        sock.sendall(
            f"DELETE /notes/{note['id']} HTTP/1.1\r\nHost: 127.0.0.1\r\nConnection: close\r\n\r\n".encode("ascii")
        )
        raw = b""
        while chunk := sock.recv(4096):
            raw += chunk
    head, _, body = raw.partition(b"\r\n\r\n")
    assert head.split()[1] == b"204"
    assert body == b""


def test_too_long_text_is_rejected_without_using_an_id(record_property):
    record_property("wi", "add-note-length-limit#1.1")
    # Import burada: hata henüz yokken dosyadaki öteki testler çalışmaya devam eder.
    from app.notes import NoteTooLong

    store = NoteStore()
    for text in ("a" * 1001, f"  {'ş' * 1001}  "):
        with pytest.raises(NoteTooLong) as error:
            store.create(text)
        assert not isinstance(error.value, EmptyNote)
    assert store.list_all() == []
    created = store.create(f"  {'ş' * 1000}\n ")
    assert created == {"id": 1, "text": "ş" * 1000}


def test_post_too_long_text_returns_400(request_json, record_property):
    record_property("wi", "add-note-length-limit#1.2")
    text = "b" * 1001
    assert request_json("POST", "/notes", {"text": text}) == (400, {"error": "Not en fazla 1000 karakter olabilir"})
    _, listed = request_json("GET", "/notes")
    assert text not in [note["text"] for note in listed["notes"]]


def test_invalid_color_is_rejected(record_property):
    record_property("wi", "add-note-color#1.1")
    # Import burada: hata sınıfı henüz yokken dosyadaki öteki testler çalışmaya devam eder.
    from app.notes import InvalidColor

    store = NoteStore()
    for color in ("purple", "", "   ", 5, ["red"], {}):
        with pytest.raises(InvalidColor) as error:
            store.create("a", color=color)
        assert str(error.value) == "Renk yellow, blue, green ya da red olmalı"
    assert store.list_all() == []


def test_valid_color_is_stored_lowercase(record_property):
    record_property("wi", "add-note-color#1.2")
    store = NoteStore()
    for color in ("yellow", "Blue", "GREEN", "red"):
        note = store.create("a", color=color)
        assert note == {"id": note["id"], "text": "a", "color": color.lower()}
        assert store.get(note["id"]) == note


def test_note_without_color_has_no_color_field(record_property):
    record_property("wi", "add-note-color#1.2")
    store = NoteStore()
    assert store.create("a", color=None) == {"id": 1, "text": "a"}
    assert store.create("b") == {"id": 2, "text": "b"}


def test_post_note_with_color(request_json, record_property):
    record_property("wi", "add-note-color#1.3")
    status, note = request_json("POST", "/notes", {"text": "a", "color": "Red"})
    assert (status, note.get("color")) == (201, "red")
    assert request_json("GET", f"/notes/{note['id']}") == (200, note)


def test_post_invalid_color_returns_400(request_json, record_property):
    record_property("wi", "add-note-color#1.3")
    text = "geçersiz renkli not"
    response = request_json("POST", "/notes", {"text": text, "color": "purple"})
    assert response == (400, {"error": "Renk yellow, blue, green ya da red olmalı"})
    _, listed = request_json("GET", "/notes")
    assert text not in [note["text"] for note in listed["notes"]]


DAY = 24 * 60 * 60
NOT_FOUND = (404, {"error": "Not bulunamadı"})


class FakeClock:
    """Saniye döndüren, testin ileri (ve geri) alabildiği saat."""

    def __init__(self):
        self.now = 1_000_000_000.0

    def __call__(self):
        return self.now


@pytest.fixture
def clock():
    return FakeClock()


def _clocked_store(clock):
    """Verilen saati kullanan depo. Fixture değil: saat desteği yokken test error değil failure verir."""
    try:
        return NoteStore(clock=clock)
    except TypeError:
        pytest.fail("NoteStore henüz `clock` parametresini kabul etmiyor")


def _serve_clocked_store(clock, monkeypatch):
    """HTTP sunucusu bu testte saati değiştirilebilen depoyu kullanır."""
    monkeypatch.setattr("app.server.STORE", _clocked_store(clock))


def test_age_is_counted_from_each_notes_creation(clock, record_property):
    record_property("wi", "add-note-expiry#1.1")
    clocked_store = _clocked_store(clock)
    old = clocked_store.create("eski", color="blue")
    assert old == {"id": old["id"], "text": "eski", "color": "blue"}
    clock.now += 10 * DAY
    new = clocked_store.create("yeni")
    assert new == {"id": new["id"], "text": "yeni"}
    clock.now += 20 * DAY
    assert clocked_store.get(old["id"]) is None
    assert clocked_store.get(new["id"]) == new
    assert clocked_store.list_all() == [new]


@pytest.mark.parametrize(
    "operation",
    [
        lambda store, note_id: store.create("başka"),
        lambda store, note_id: store.get(note_id),
        lambda store, note_id: store.list_all(),
        lambda store, note_id: store.delete(note_id),
    ],
    ids=["create", "get", "list", "delete"],
)
def test_every_operation_permanently_removes_expired_notes(operation, clock, record_property):
    record_property("wi", "add-note-expiry#1.2")
    clocked_store = _clocked_store(clock)
    created_at = clock.now
    expired = clocked_store.create("a")
    other = clocked_store.create("b")
    clock.now += 30 * DAY
    # İşlem `other` notunu hedefler; `expired` notu da temizlenmiş olmalı.
    operation(clocked_store, other["id"])
    # Saat geri alınsa da silinen not geri gelmez.
    clock.now = created_at
    assert clocked_store.get(expired["id"]) is None
    assert expired["id"] not in [note["id"] for note in clocked_store.list_all()]


def test_concurrent_access_to_expired_notes(clock, record_property):
    record_property("wi", "add-note-expiry#1.3")
    clocked_store = _clocked_store(clock)
    workers = 8
    for _ in range(20):
        ids = [clocked_store.create("a")["id"] for _ in range(100)]
        clock.now += 31 * DAY
        barrier = threading.Barrier(workers)

        def access(worker):
            barrier.wait(timeout=10)
            note_id = ids[worker]
            return clocked_store.list_all(), clocked_store.get(note_id), clocked_store.delete(note_id)

        with ThreadPoolExecutor(max_workers=workers) as pool:
            results = list(pool.map(access, range(workers)))
        assert results == [([], None, False)] * workers


def test_note_exactly_30_days_old_is_not_readable(clock, monkeypatch, request_json, record_property):
    record_property("wi", "add-note-expiry#1.4")
    _serve_clocked_store(clock, monkeypatch)
    _, note = request_json("POST", "/notes", {"text": "a"})
    clock.now += 30 * DAY
    assert request_json("GET", f"/notes/{note['id']}") == NOT_FOUND


def test_note_one_second_short_of_30_days_is_readable(clock, monkeypatch, request_json, record_property):
    record_property("wi", "add-note-expiry#1.4")
    _serve_clocked_store(clock, monkeypatch)
    _, note = request_json("POST", "/notes", {"text": "a"})
    clock.now += 30 * DAY - 1
    assert request_json("GET", f"/notes/{note['id']}") == (200, note)


def test_list_omits_31_day_old_note_and_keeps_new_one(clock, monkeypatch, request_json, record_property):
    record_property("wi", "add-note-expiry#1.4")
    _serve_clocked_store(clock, monkeypatch)
    request_json("POST", "/notes", {"text": "eski"})
    clock.now += 31 * DAY
    _, new = request_json("POST", "/notes", {"text": "yeni"})
    assert request_json("GET", "/notes") == (200, {"notes": [new], "count": 1})


def test_deleting_untouched_31_day_old_note_returns_404(clock, monkeypatch, request_json, record_property):
    record_property("wi", "add-note-expiry#1.4")
    _serve_clocked_store(clock, monkeypatch)
    _, note = request_json("POST", "/notes", {"text": "a"})
    clock.now += 31 * DAY
    assert request_json("DELETE", f"/notes/{note['id']}") == NOT_FOUND


def test_reading_does_not_extend_lifetime(clock, monkeypatch, request_json, record_property):
    record_property("wi", "add-note-expiry#1.4")
    _serve_clocked_store(clock, monkeypatch)
    _, note = request_json("POST", "/notes", {"text": "a"})
    path = f"/notes/{note['id']}"
    clock.now += 29 * DAY
    assert request_json("GET", path) == (200, note)
    clock.now += DAY
    assert request_json("GET", path) == NOT_FOUND


def _search(store, query):
    """Depoda arama. Arama yokken test error değil failure verir."""
    if not hasattr(store, "search"):
        pytest.fail("NoteStore henüz `search` metodunu sunmuyor")
    return store.search(query)


def test_search_returns_matching_notes_newest_first(record_property):
    record_property("wi", "add-note-search#1.1")
    store = NoteStore()
    first = store.create("süt al", color="blue")
    store.create("fatura öde")
    second = store.create("yarın süt iade et")
    assert _search(store, "süt") == [second, first]
    assert _search(store, " \t süt \n ") == [second, first]
    assert _search(store, "ekmek") == []
    assert _search(store, "blue") == []


@pytest.mark.parametrize(
    "text, query",
    [
        ("Şeker Al", "şEKER"),
        ("İZMİR", "izmir"),
        ("izmir", "İZMİR"),
        ("ILIK SU", "ılık"),
        ("ılık su", "ILIK"),
        ("API notu", "api"),
        ("kapı", "KAPİ"),
        ("Straße", "STRASSE"),
    ],
)
def test_search_ignores_case_and_i_variants(text, query, record_property):
    record_property("wi", "add-note-search#1.1")
    store = NoteStore()
    note = store.create(text)
    assert _search(store, query) == [note]
    assert note["text"] == text


def test_search_treats_query_as_plain_text(record_property):
    record_property("wi", "add-note-search#1.1")
    store = NoteStore()
    literal = store.create("a.b (c*")
    store.create("axb c")
    assert _search(store, "a.b") == [literal]
    assert _search(store, "(c*") == [literal]


def test_get_notes_with_query_returns_matching_notes(clock, monkeypatch, request_json, record_property):
    record_property("wi", "add-note-search#1.2")
    _serve_clocked_store(clock, monkeypatch)
    _, match = request_json("POST", "/notes", {"text": "süt al"})
    request_json("POST", "/notes", {"text": "fatura"})
    assert request_json("GET", "/notes?" + urlencode({"q": " SÜT "})) == (200, {"notes": [match], "count": 1})
    assert request_json("GET", "/notes?q=ekmek") == (200, {"notes": [], "count": 0})


@pytest.mark.parametrize("path", ["/notes", "/notes?q=", "/notes?q=+++", "/notes?q=%20%09"])
def test_get_notes_without_query_returns_all_notes(path, clock, monkeypatch, request_json, record_property):
    record_property("wi", "add-note-search#1.2")
    _serve_clocked_store(clock, monkeypatch)
    _, first = request_json("POST", "/notes", {"text": "süt al"})
    _, second = request_json("POST", "/notes", {"text": "fatura"})
    assert request_json("GET", path) == (200, {"notes": [second, first], "count": 2})


def test_search_omits_expired_matching_note(clock, record_property):
    record_property("wi", "add-note-search#1.3")
    clocked_store = _clocked_store(clock)
    created_at = clock.now
    clocked_store.create("süt eski")
    clock.now += 10 * DAY
    new = clocked_store.create("süt yeni")
    clock.now += 20 * DAY
    assert _search(clocked_store, "süt") == [new]
    # Süresi dolan not kalıcı olarak silinmiştir: saat geri alınsa da geri gelmez.
    clock.now = created_at
    assert _search(clocked_store, "süt") == [new]


@pytest.mark.parametrize("path, expected", [("/notes", 3), ("/notes?q=ekmek", 1), ("/notes?q=yok", 0)])
def test_get_notes_returns_count(path, expected, clock, monkeypatch, request_json, record_property):
    record_property("wi", "add-note-count#1.1")
    _serve_clocked_store(clock, monkeypatch)
    for text in ("süt al", "süt iade et", "ekmek al"):
        request_json("POST", "/notes", {"text": text})
    status, body = request_json("GET", path)
    assert status == 200
    assert type(body.get("count")) is int
    assert (body["count"], len(body["notes"])) == (expected, expected)


@pytest.mark.parametrize("path", ["/notes", "/notes?q=a"])
def test_count_matches_notes_when_notes_vanish_during_request(path, clock, monkeypatch, request_json, record_property):
    record_property("wi", "add-note-count#1.2")
    # Saat ilk okumadan sonra 31 gün ileri sıçrar: depoya ikinci kez bakılırsa notlar silinmiş olur.
    reads = []

    def jumping_clock():
        reads.append(None)
        return clock.now if len(reads) == 1 else clock.now + 31 * DAY

    monkeypatch.setattr("app.server.STORE", _clocked_store(jumping_clock))
    request_json("POST", "/notes", {"text": "a"})
    reads.clear()
    status, body = request_json("GET", path)
    assert status == 200
    assert body.get("count") == len(body["notes"])


@pytest.mark.parametrize("path", ["/notes", "/notes?q=a"])
def test_count_matches_notes_during_concurrent_changes(path, clock, monkeypatch, request_json, record_property):
    record_property("wi", "add-note-count#1.2")
    store = _clocked_store(clock)
    monkeypatch.setattr("app.server.STORE", store)
    for _ in range(50):
        store.create("a")
    stop = threading.Event()

    def churn():
        while not stop.is_set():
            store.delete(store.create("a")["id"])

    writers = [threading.Thread(target=churn, daemon=True) for _ in range(4)]
    for writer in writers:
        writer.start()
    try:
        for _ in range(100):
            status, body = request_json("GET", path)
            assert status == 200
            assert body.get("count") == len(body["notes"])
    finally:
        stop.set()
        for writer in writers:
            writer.join(timeout=10)


@pytest.mark.parametrize("path", ["/notes", "/notes?q=s%C3%BCt"])
def test_expired_note_is_not_counted(path, clock, monkeypatch, request_json, record_property):
    record_property("wi", "add-note-count#1.3")
    _serve_clocked_store(clock, monkeypatch)
    request_json("POST", "/notes", {"text": "süt eski"})
    clock.now += 10 * DAY
    _, new = request_json("POST", "/notes", {"text": "süt yeni"})
    clock.now += 20 * DAY
    assert request_json("GET", path) == (200, {"notes": [new], "count": 1})


def _delete_all(store):
    """Depodaki bütün notları siler. İşlem yokken test error değil failure verir."""
    if not hasattr(store, "delete_all"):
        pytest.fail("NoteStore henüz `delete_all` metodunu sunmuyor")
    store.delete_all()


def test_delete_all_removes_every_note(clock, record_property):
    record_property("wi", "add-note-bulk-delete#1.1")
    store = _clocked_store(clock)
    _delete_all(store)
    assert store.list_all() == []
    created = [store.create("a"), store.create("b", color="blue")]
    _delete_all(store)
    assert store.list_all() == []
    assert [store.get(note["id"]) for note in created] == [None, None]
    # Silinen notların oluşturulma zamanları da temizlenmiştir: süreleri dolunca depo çalışmaya devam eder.
    clock.now += 31 * DAY
    assert store.list_all() == []
    new = store.create("c")
    assert new["id"] > created[-1]["id"]
    assert store.list_all() == [new]


def test_delete_all_is_safe_with_concurrent_creates(clock, record_property):
    record_property("wi", "add-note-bulk-delete#1.1")
    store = _clocked_store(clock)
    workers = 8
    barrier = threading.Barrier(workers)

    def work(worker):
        barrier.wait(timeout=10)
        for _ in range(200):
            if worker % 2:
                _delete_all(store)
            else:
                store.create("a")

    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(work, range(workers)))
    # Not ile oluşturulma zamanı birbirinden ayrı kalmışsa süre dolumu hata verir ya da not kalır.
    clock.now += 31 * DAY
    assert store.list_all() == []


def test_delete_notes_route_removes_all_notes(clock, monkeypatch, request_json, record_property):
    record_property("wi", "add-note-bulk-delete#1.2")
    _serve_clocked_store(clock, monkeypatch)
    _, first = request_json("POST", "/notes", {"text": "a"})
    _, second = request_json("POST", "/notes", {"text": "b", "color": "red"})
    assert request_json("DELETE", "/notes") == (204, None)
    assert request_json("GET", "/notes") == (200, {"notes": [], "count": 0})
    for note in (first, second):
        assert request_json("GET", f"/notes/{note['id']}") == NOT_FOUND
    assert request_json("DELETE", "/notes") == (204, None)


def test_delete_notes_response_has_no_body(clock, monkeypatch, server_port, record_property):
    record_property("wi", "add-note-bulk-delete#1.2")
    _serve_clocked_store(clock, monkeypatch)
    # http.client 204 gövdesini okumaz; gövdeyi görmek için ham socket kullanılır.
    with socket.create_connection(("127.0.0.1", server_port), timeout=10) as sock:
        sock.sendall(b"DELETE /notes HTTP/1.1\r\nHost: 127.0.0.1\r\nConnection: close\r\n\r\n")
        raw = b""
        while chunk := sock.recv(4096):
            raw += chunk
    head, _, body = raw.partition(b"\r\n\r\n")
    assert head.split()[1] == b"204"
    assert body == b""


@pytest.mark.parametrize("path", ["/notes?q=s%C3%BCt", "/notes?q=", "/notes?q", "/notes?q=+++", "/notes?confirm=true"])
def test_delete_notes_with_query_is_rejected(path, clock, monkeypatch, request_json, record_property):
    record_property("wi", "add-note-bulk-delete#1.3")
    _serve_clocked_store(clock, monkeypatch)
    _, first = request_json("POST", "/notes", {"text": "süt al"})
    _, second = request_json("POST", "/notes", {"text": "fatura"})
    assert request_json("DELETE", path) == (400, {"error": "Toplu silme sorgu parametresi kabul etmez"})
    assert request_json("GET", "/notes") == (200, {"notes": [second, first], "count": 2})


def test_delete_notes_route_does_not_reset_ids(clock, monkeypatch, request_json, record_property):
    record_property("wi", "add-note-bulk-delete#1.4")
    _serve_clocked_store(clock, monkeypatch)
    _, deleted = request_json("POST", "/notes", {"text": "a"})
    assert request_json("DELETE", "/notes") == (204, None)
    status, created = request_json("POST", "/notes", {"text": "b"})
    assert status == 201
    assert created["id"] > deleted["id"]
    assert request_json("GET", "/notes") == (200, {"notes": [created], "count": 1})


def _update_text(store, note_id, text):
    """Notun metnini değiştirir. İşlem yokken test error değil failure verir."""
    if not hasattr(store, "update_text"):
        pytest.fail("NoteStore henüz `update_text` metodunu sunmuyor")
    return store.update_text(note_id, text)


def test_update_text_applies_the_same_text_rules_as_create(record_property):
    record_property("wi", "add-note-edit#1.1")
    from app.notes import NoteTooLong

    store = NoteStore()
    note_id = store.create("süt al")["id"]
    for text in ("", "   ", None, 5, ["ekmek"], {}):
        with pytest.raises(EmptyNote) as empty:
            _update_text(store, note_id, text)
        assert str(empty.value) == "Not metni boş olamaz"
    for text in ("a" * 1001, f"  {'ş' * 1001}  "):
        with pytest.raises(NoteTooLong) as too_long:
            _update_text(store, note_id, text)
        assert str(too_long.value) == "Not en fazla 1000 karakter olabilir"
    assert store.get(note_id) == {"id": note_id, "text": "süt al"}
    assert _update_text(store, note_id, f"  {'ş' * 1000}\n ") == {"id": note_id, "text": "ş" * 1000}


def test_update_text_keeps_id_color_and_order(record_property):
    record_property("wi", "add-note-edit#1.2")
    store = NoteStore()
    first = store.create("süt al", color="blue")
    second = store.create("fatura öde")
    expected = {"id": first["id"], "text": "ekmek al", "color": "blue"}
    assert _update_text(store, first["id"], "ekmek al") == expected
    assert store.get(first["id"]) == expected
    assert store.list_all() == [second, expected]
    assert store.search("ekmek") == [expected]
    assert store.search("süt") == []
    assert _update_text(store, second["id"], "su al") == {"id": second["id"], "text": "su al"}
    assert store.create("yeni")["id"] > second["id"]


def test_update_text_of_missing_note_returns_none(record_property):
    record_property("wi", "add-note-edit#1.2")
    store = NoteStore()
    deleted = store.create("a")
    store.delete(deleted["id"])
    for note_id in (deleted["id"], 99):
        assert _update_text(store, note_id, "ekmek al") is None
        assert store.get(note_id) is None
    assert store.list_all() == []


def test_update_text_does_not_mutate_returned_notes(record_property):
    record_property("wi", "add-note-edit#1.3")
    store = NoteStore()
    created = store.create("süt al", color="red")
    note_id = created["id"]
    read = store.get(note_id)
    listed = store.list_all()
    _update_text(store, note_id, "ekmek al")
    original = {"id": note_id, "text": "süt al", "color": "red"}
    assert created == original
    assert read == original
    assert listed == [original]


def test_concurrent_delete_and_update_do_not_restore_notes(clock, record_property):
    record_property("wi", "add-note-edit#1.3")
    store = _clocked_store(clock)
    for _ in range(20):
        ids = [store.create("a")["id"] for _ in range(100)]
        barrier = threading.Barrier(4)

        def update():
            barrier.wait(timeout=10)
            for note_id in ids:
                _update_text(store, note_id, "b")

        def delete_each():
            barrier.wait(timeout=10)
            for note_id in ids:
                store.delete(note_id)

        def delete_all():
            barrier.wait(timeout=10)
            store.delete_all()

        with ThreadPoolExecutor(max_workers=4) as pool:
            futures = [pool.submit(work) for work in (update, update, delete_each, delete_all)]
            for future in futures:
                future.result()
        assert store.list_all() == []
        assert [store.get(note_id) for note_id in ids] == [None] * len(ids)


def test_patch_route_updates_note_text(clock, monkeypatch, request_json, record_property):
    record_property("wi", "add-note-edit#1.4")
    _serve_clocked_store(clock, monkeypatch)
    _, note = request_json("POST", "/notes", {"text": "süt al", "color": "blue"})
    path = f"/notes/{note['id']}"
    expected = {"id": note["id"], "text": "ekmek al", "color": "blue"}
    assert request_json("PATCH", path, {"text": "  ekmek al ", "color": "red"}) == (200, expected)
    assert request_json("GET", path) == (200, expected)
    assert request_json("PATCH", f"/notes/{note['id'] + 1}", {"text": "su"}) == NOT_FOUND


@pytest.mark.parametrize("body", [None, {}, [], ["ekmek"], "ekmek", 5, 0, False, True])
def test_patch_without_json_object_returns_empty_note_error(
    body, clock, monkeypatch, request_json, record_property
):
    record_property("wi", "add-note-edit#1.4")
    _serve_clocked_store(clock, monkeypatch)
    _, note = request_json("POST", "/notes", {"text": "süt al"})
    path = f"/notes/{note['id']}"
    assert request_json("PATCH", path, body) == (400, {"error": "Not metni boş olamaz"})
    assert request_json("GET", path) == (200, note)


def test_patch_too_long_text_returns_400(clock, monkeypatch, request_json, record_property):
    record_property("wi", "add-note-edit#1.4")
    _serve_clocked_store(clock, monkeypatch)
    _, note = request_json("POST", "/notes", {"text": "süt al"})
    path = f"/notes/{note['id']}"
    response = request_json("PATCH", path, {"text": "a" * 1001})
    assert response == (400, {"error": "Not en fazla 1000 karakter olabilir"})
    assert request_json("GET", path) == (200, note)


def test_update_does_not_extend_lifetime(clock, record_property):
    record_property("wi", "add-note-edit#1.5")
    store = _clocked_store(clock)
    note_id = store.create("a")["id"]
    clock.now += 29 * DAY
    assert _update_text(store, note_id, "b") == {"id": note_id, "text": "b"}
    clock.now += DAY
    assert store.get(note_id) is None


def test_update_of_expired_note_returns_none(clock, record_property):
    record_property("wi", "add-note-edit#1.5")
    store = _clocked_store(clock)
    created_at = clock.now
    note_id = store.create("a")["id"]
    clock.now += 30 * DAY
    # Güncelleme, süresi dolan nota dokunan ilk işlemdir.
    assert _update_text(store, note_id, "b") is None
    # Not kalıcı olarak silinmiştir: saat geri alınsa da geri gelmez.
    clock.now = created_at
    assert store.get(note_id) is None


def test_patch_of_expired_note_returns_404(clock, monkeypatch, request_json, record_property):
    record_property("wi", "add-note-edit#1.5")
    _serve_clocked_store(clock, monkeypatch)
    _, note = request_json("POST", "/notes", {"text": "a"})
    clock.now += 30 * DAY
    assert request_json("PATCH", f"/notes/{note['id']}", {"text": "b"}) == NOT_FOUND


def _share(store, note_id):
    """-> (anahtar, yeni mi) ya da not yoksa None. İşlem yokken test error değil failure verir."""
    if not hasattr(store, "share"):
        pytest.fail("NoteStore henüz `share` metodunu sunmuyor")
    return store.share(note_id)


def _get_shared(store, token):
    """Anahtarın notu ya da None. İşlem yokken test error değil failure verir."""
    if not hasattr(store, "get_shared"):
        pytest.fail("NoteStore henüz `get_shared` metodunu sunmuyor")
    return store.get_shared(token)


def test_share_token_is_unguessable_and_unique(record_property):
    record_property("wi", "add-note-share-link#1.1")
    store = NoteStore()
    notes = [store.create("süt al") for _ in range(20)]
    tokens = [_share(store, note["id"])[0] for note in notes]
    # secrets.token_urlsafe(32) 43 URL güvenli karakter verir.
    assert all(re.fullmatch(r"[A-Za-z0-9_-]{43,}", token) for token in tokens)
    assert len(set(tokens)) == len(tokens)


def test_share_does_not_change_the_note_dict(record_property):
    record_property("wi", "add-note-share-link#1.1")
    store = NoteStore()
    created = store.create("süt al", color="blue")
    original = dict(created)
    _share(store, created["id"])
    assert created == original


def test_share_returns_the_same_token_and_reads_the_note(record_property):
    record_property("wi", "add-note-share-link#1.2")
    store = NoteStore()
    note_id = store.create("süt al", color="blue")["id"]
    token, is_new = _share(store, note_id)
    assert is_new is True
    assert _share(store, note_id) == (token, False)
    shared = _get_shared(store, token)
    assert (shared["text"], shared.get("color")) == ("süt al", "blue")
    assert _get_shared(store, "a" * 43) is None
    assert _share(store, note_id + 1) is None


def test_share_of_expired_note_returns_none(clock, record_property):
    record_property("wi", "add-note-share-link#1.2")
    store = _clocked_store(clock)
    created_at = clock.now
    note_id = store.create("a")["id"]
    clock.now += 30 * DAY
    # Paylaşım, süresi dolan nota dokunan ilk işlemdir.
    assert _share(store, note_id) is None
    clock.now = created_at
    assert store.get(note_id) is None


def test_concurrent_shares_create_a_single_token(record_property):
    record_property("wi", "add-note-share-link#1.2")
    store = NoteStore()
    workers = 8
    for _ in range(50):
        note_id = store.create("a")["id"]
        barrier = threading.Barrier(workers)

        def share(_):
            barrier.wait(timeout=10)
            return _share(store, note_id)

        with ThreadPoolExecutor(max_workers=workers) as pool:
            results = list(pool.map(share, range(workers)))
        assert len({token for token, _ in results}) == 1
        assert [is_new for _, is_new in results].count(True) == 1


def test_share_concurrent_with_delete_leaves_no_working_token(record_property):
    record_property("wi", "add-note-share-link#1.2")
    store = NoteStore()
    for _ in range(20):
        ids = [store.create("a")["id"] for _ in range(100)]
        barrier = threading.Barrier(2)

        def share():
            barrier.wait(timeout=10)
            return [_share(store, note_id) for note_id in ids]

        def delete():
            barrier.wait(timeout=10)
            for note_id in ids:
                store.delete(note_id)

        with ThreadPoolExecutor(max_workers=2) as pool:
            shared = pool.submit(share)
            deleted = pool.submit(delete)
            results = shared.result()
            deleted.result()
        assert [_get_shared(store, result[0]) for result in results if result] == [None] * sum(map(bool, results))
        assert [_share(store, note_id) for note_id in ids] == [None] * len(ids)


@pytest.mark.parametrize(
    "remove",
    [
        lambda store, note_id: store.delete(note_id),
        lambda store, note_id: store.delete_all(),
    ],
    ids=["delete", "delete_all"],
)
def test_removing_a_note_removes_its_token(remove, record_property):
    record_property("wi", "add-note-share-link#1.3")
    store = NoteStore()
    note_id = store.create("a")["id"]
    token, _ = _share(store, note_id)
    remove(store, note_id)
    assert _get_shared(store, token) is None
    new_id = store.create("b")["id"]
    assert _get_shared(store, token) is None
    assert _share(store, new_id)[0] != token


def test_expiry_removes_the_token(clock, record_property):
    record_property("wi", "add-note-share-link#1.3")
    store = _clocked_store(clock)
    created_at = clock.now
    token, _ = _share(store, store.create("a")["id"])
    clock.now += 30 * DAY
    assert _get_shared(store, token) is None
    # Saat geri alınsa da anahtar geri gelmez.
    clock.now = created_at
    assert _get_shared(store, token) is None


def test_post_share_route(clock, monkeypatch, request_json, record_property):
    record_property("wi", "add-note-share-link#1.4")
    _serve_clocked_store(clock, monkeypatch)
    _, note = request_json("POST", "/notes", {"text": "a"})
    path = f"/notes/{note['id']}/share"
    status, first = request_json("POST", path)
    assert status == 201
    assert re.fullmatch(r"/shared/[A-Za-z0-9_-]{43,}", first["path"])
    assert request_json("POST", path) == (200, first)
    assert request_json("POST", f"/notes/{note['id'] + 1}/share") == NOT_FOUND


@pytest.mark.parametrize("color", [None, "red"])
def test_get_shared_route_returns_only_text_and_color(color, clock, monkeypatch, request_json, record_property):
    record_property("wi", "add-note-share-link#1.5")
    _serve_clocked_store(clock, monkeypatch)
    expected = {"text": "süt al"} if color is None else {"text": "süt al", "color": color}
    _, note = request_json("POST", "/notes", expected)
    status, share = request_json("POST", f"/notes/{note['id']}/share")
    assert status == 201
    assert request_json("GET", share["path"]) == (200, expected)


def test_get_shared_route_with_unknown_token_returns_404(clock, monkeypatch, request_json, record_property):
    record_property("wi", "add-note-share-link#1.5")
    _serve_clocked_store(clock, monkeypatch)
    assert request_json("GET", "/shared/" + "a" * 43) == NOT_FOUND


def test_shared_link_expires_with_the_note(clock, monkeypatch, request_json, record_property):
    record_property("wi", "add-note-share-link#1.6")
    _serve_clocked_store(clock, monkeypatch)
    _, note = request_json("POST", "/notes", {"text": "a"})
    clock.now += 29 * DAY
    status, share = request_json("POST", f"/notes/{note['id']}/share")
    assert status == 201
    assert request_json("GET", share["path"]) == (200, {"text": "a"})
    clock.now += DAY
    assert request_json("GET", share["path"]) == NOT_FOUND
    assert request_json("GET", f"/notes/{note['id']}") == NOT_FOUND


def test_sharing_adds_no_field_to_get_and_list(record_property):
    record_property("wi", "add-note-share-link#1.7")
    store = NoteStore()
    note_id = store.create("süt al", color="blue")["id"]
    _share(store, note_id)
    expected = {"id": note_id, "text": "süt al", "color": "blue"}
    assert store.get(note_id) == expected
    assert store.list_all() == [expected]


def _unshare(store, note_id):
    """-> not varsa True, yoksa False. İşlem yokken test error değil failure verir."""
    if not hasattr(store, "unshare"):
        pytest.fail("NoteStore henüz `unshare` metodunu sunmuyor")
    return store.unshare(note_id)


def test_unshare_revokes_only_the_token_of_the_given_note(record_property):
    record_property("wi", "add-note-share-link#1.8")
    store = NoteStore()
    note = store.create("süt al", color="blue")
    note_id = note["id"]
    original = dict(note)
    other_id = store.create("b")["id"]
    token, _ = _share(store, note_id)
    other_token, _ = _share(store, other_id)

    assert _unshare(store, note_id) is True
    assert _get_shared(store, token) is None
    assert store.get(note_id) == original
    assert _get_shared(store, other_token) is not None
    # Etkin link yokken de not vardır.
    assert _unshare(store, note_id) is True
    assert _unshare(store, other_id + 1) is False

    new_token, is_new = _share(store, note_id)
    assert is_new is True
    assert new_token != token
    assert _get_shared(store, token) is None


def test_unshare_does_not_change_the_note_lifetime(clock, record_property):
    record_property("wi", "add-note-share-link#1.8")
    store = _clocked_store(clock)
    created_at = clock.now
    note_id = store.create("a")["id"]
    _share(store, note_id)
    clock.now += 29 * DAY
    assert _unshare(store, note_id) is True
    assert store.get(note_id) == {"id": note_id, "text": "a"}
    clock.now += DAY
    # İptal, süresi dolan nota dokunan ilk işlemdir.
    assert _unshare(store, note_id) is False
    clock.now = created_at
    assert store.get(note_id) is None


def test_delete_share_route(clock, monkeypatch, request_json, record_property):
    record_property("wi", "add-note-share-link#1.9")
    _serve_clocked_store(clock, monkeypatch)
    _, note = request_json("POST", "/notes", {"text": "a"})
    path = f"/notes/{note['id']}/share"
    # Link hiç oluşturulmamışken de 204.
    assert request_json("DELETE", path) == (204, None)
    _, share = request_json("POST", path)
    assert request_json("DELETE", path) == (204, None)
    assert request_json("GET", share["path"]) == NOT_FOUND
    assert request_json("DELETE", path) == (204, None)
    assert request_json("GET", f"/notes/{note['id']}") == (200, note)
    assert request_json("DELETE", f"/notes/{note['id'] + 1}/share") == NOT_FOUND
    clock.now += 30 * DAY
    assert request_json("DELETE", path) == NOT_FOUND


TAGS_TYPE_ERROR = "Etiketler boş olmayan metinlerden oluşan bir liste olmalı"
TAG_LENGTH_ERROR = "Etiket en fazla 30 karakter olabilir"
TAG_COUNT_ERROR = "Bir notta en fazla 10 etiket olabilir"


def test_create_stores_cleaned_tags(record_property):
    record_property("wi", "add-note-tags#1.1")
    store = NoteStore()
    note = store.create("a", tags=[" İş ", "iş", "ev", "IŞ", "EV\t"])
    assert note == {"id": note["id"], "text": "a", "tags": ["İş", "ev"]}
    assert store.get(note["id"]) == note
    assert store.list_all() == [note]


def test_note_without_tags_has_no_tags_field(record_property):
    record_property("wi", "add-note-tags#1.1")
    store = NoteStore()
    assert store.create("a", tags=None) == {"id": 1, "text": "a"}
    assert store.create("b", tags=[]) == {"id": 2, "text": "b"}
    assert store.create("c") == {"id": 3, "text": "c"}


@pytest.mark.parametrize(
    "tags, message",
    [
        ("iş", TAGS_TYPE_ERROR),
        ("", TAGS_TYPE_ERROR),
        (5, TAGS_TYPE_ERROR),
        (0, TAGS_TYPE_ERROR),
        (False, TAGS_TYPE_ERROR),
        ({}, TAGS_TYPE_ERROR),
        ([5], TAGS_TYPE_ERROR),
        ([None], TAGS_TYPE_ERROR),
        ([""], TAGS_TYPE_ERROR),
        (["ev", "   "], TAGS_TYPE_ERROR),
        (["a" * 31], TAG_LENGTH_ERROR),
        ([str(number) for number in range(11)], TAG_COUNT_ERROR),
    ],
)
def test_invalid_tags_are_rejected(tags, message, record_property):
    record_property("wi", "add-note-tags#1.1")
    # Import burada: hata sınıfı henüz yokken dosyadaki öteki testler çalışmaya devam eder.
    from app.notes import InvalidTags

    store = NoteStore()
    with pytest.raises(InvalidTags) as error:
        store.create("a", tags=tags)
    assert str(error.value) == message
    assert store.list_all() == []


def test_tag_limits_apply_after_stripping_and_deduplication(record_property):
    record_property("wi", "add-note-tags#1.1")
    store = NoteStore()
    long_tag = "ş" * 30
    assert store.create("a", tags=[f"  {long_tag}  "])["tags"] == [long_tag]
    tags = [str(number) for number in range(10)]
    assert store.create("b", tags=[*tags, " 0 "])["tags"] == tags


def test_update_text_keeps_tags(record_property):
    record_property("wi", "add-note-tags#1.1")
    store = NoteStore()
    note_id = store.create("süt al", tags=["ev"])["id"]
    expected = {"id": note_id, "text": "ekmek al", "tags": ["ev"]}
    assert store.update_text(note_id, "ekmek al") == expected
    assert store.get(note_id) == expected


def test_post_note_with_tags(clock, monkeypatch, request_json, record_property):
    record_property("wi", "add-note-tags#1.2")
    _serve_clocked_store(clock, monkeypatch)
    status, note = request_json("POST", "/notes", {"text": "a", "tags": [" iş ", "acil"]})
    assert (status, note.get("tags")) == (201, ["iş", "acil"])
    assert request_json("GET", f"/notes/{note['id']}") == (200, note)


@pytest.mark.parametrize(
    "tags, message",
    [
        ("iş", TAGS_TYPE_ERROR),
        (["a" * 31], TAG_LENGTH_ERROR),
        ([str(number) for number in range(11)], TAG_COUNT_ERROR),
    ],
)
def test_post_invalid_tags_returns_400(tags, message, clock, monkeypatch, request_json, record_property):
    record_property("wi", "add-note-tags#1.2")
    _serve_clocked_store(clock, monkeypatch)
    assert request_json("POST", "/notes", {"text": "a", "tags": tags}) == (400, {"error": message})
    assert request_json("GET", "/notes") == (200, {"notes": [], "count": 0})


def _filter_by_tag(store, tag):
    """Depoda etikete göre filtre. İşlem yokken test error değil failure verir."""
    if not hasattr(store, "filter_by_tag"):
        pytest.fail("NoteStore henüz `filter_by_tag` metodunu sunmuyor")
    return store.filter_by_tag(tag)


def test_filter_by_tag_matches_whole_tag_newest_first(record_property):
    record_property("wi", "add-note-tags#1.3")
    store = NoteStore()
    first = store.create("a", tags=["İş", "ev"])
    store.create("iş")
    store.create("b", tags=["evrak"])
    second = store.create("c", tags=["iş"])
    assert _filter_by_tag(store, "  ış ") == [second, first]
    assert _filter_by_tag(store, "ev") == [first]
    assert _filter_by_tag(store, "evr") == []


@pytest.mark.parametrize(
    "params, expected",
    [
        ({"tag": " EV "}, [1, 0]),
        ({"tag": "ev", "q": "süt"}, [0]),
        ({"tag": "yok"}, []),
        ({"tag": ""}, [2, 1, 0]),
        ({"tag": "   "}, [2, 1, 0]),
        ({"tag": "  ", "q": "süt"}, [2, 0]),
    ],
)
def test_get_notes_filters_by_tag(params, expected, clock, monkeypatch, request_json, record_property):
    record_property("wi", "add-note-tags#1.4")
    _serve_clocked_store(clock, monkeypatch)
    created = [
        request_json("POST", "/notes", {"text": text, "tags": [tag]})[1]
        for text, tag in (("süt al", "ev"), ("fatura öde", "ev"), ("süt raporu", "iş"))
    ]
    notes = [created[index] for index in expected]
    assert request_json("GET", "/notes?" + urlencode(params)) == (200, {"notes": notes, "count": len(notes)})


def test_tag_filter_omits_expired_note(clock, record_property):
    record_property("wi", "add-note-tags#1.5")
    store = _clocked_store(clock)
    created_at = clock.now
    store.create("eski", tags=["ev"])
    clock.now += 10 * DAY
    new = store.create("yeni", tags=["ev"])
    clock.now += 20 * DAY
    assert _filter_by_tag(store, "ev") == [new]
    # Süresi dolan not kalıcı olarak silinmiştir: saat geri alınsa da geri gelmez.
    clock.now = created_at
    assert _filter_by_tag(store, "ev") == [new]


@pytest.mark.parametrize(
    "params",
    [{}, {"q": "süt"}, {"tag": "ev"}, {"q": "süt", "tag": "ev"}],
    ids=["list", "search", "tag", "search_and_tag"],
)
def test_get_notes_returns_newest_first(params, clock, monkeypatch, request_json, record_property):
    record_property("wi", "sort-notes-newest-first#1.1")
    _serve_clocked_store(clock, monkeypatch)
    created = []
    for text in ("süt al", "süt iade et", "süt raporu"):
        created.append(request_json("POST", "/notes", {"text": text, "tags": ["ev"]})[1])
        clock.now += DAY
    path = "/notes?" + urlencode(params) if params else "/notes"
    assert request_json("GET", path) == (200, {"notes": created[::-1], "count": 3})


def test_store_reads_share_the_newest_first_order(clock, record_property):
    record_property("wi", "sort-notes-newest-first#1.2")
    store = _clocked_store(clock)
    # Saat ilerlemez: aynı anda oluşturulan notlarda da sonradan oluşturulan önce gelir.
    created = [store.create(text, tags=["ev"]) for text in ("süt c", "süt a", "süt b")]
    newest_first = created[::-1]
    assert store.list_all() == newest_first
    assert store.search("süt") == newest_first
    assert store.filter_by_tag("ev") == newest_first


def test_editing_a_note_keeps_its_place_in_newest_first_order(clock, record_property):
    record_property("wi", "sort-notes-newest-first#1.3")
    store = _clocked_store(clock)
    first = store.create("süt al", tags=["ev"])
    clock.now += DAY
    second = store.create("süt iade et", tags=["ev"])
    clock.now += DAY
    edited = store.update_text(first["id"], "süt raporu")
    assert store.list_all() == [second, edited]
    assert store.search("süt") == [second, edited]
    assert store.filter_by_tag("ev") == [second, edited]
