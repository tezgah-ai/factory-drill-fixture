"""Fixture API'si: yalnızca standart kütüphane.

Yeni endpoint eklemek için ROUTES listesine (method, regex, handler) eklenir.
Handler imzası: handler(match, body: dict | None, query: Query) -> (status, dict | None)
Ek cevap header'ı gerekiyorsa üçüncü eleman olarak {ad: değer} sözlüğü döndürülür.
"""
from __future__ import annotations

import argparse
import json
import os
import re
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from .notes import EmptyNote, InvalidTags,NoteStore, NoteTooLong, has_tag

STORE = NoteStore()

ISTANBUL = timezone(timedelta(hours=3))


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class Query(dict):
    """Sorgu parametreleri (değeri boş olanlar hariç); `raw` ham sorgu metnidir."""

    def __init__(self, raw: str) -> None:
        super().__init__({k: v[0] for k, v in parse_qs(raw).items()})
        self.raw = raw


def health(match, body, query):
    return 200, {"status": "ok", "commit": os.environ.get("APP_COMMIT", "unknown")}


def create_note(match, body, query):
    body = body or {}
    try:
        return 201, STORE.create(body.get("text", ""), tags=body.get("tags"))
    except (EmptyNote, NoteTooLong, InvalidTags) as e:
        return 400, {"error": str(e)}


def get_note(match, body, query):
    note = STORE.get(int(match.group(1)))
    return (200, note) if note else (404, {"error": "Not bulunamadı"})


def list_notes(match, body, query):
    q = query.get("q", "")
    notes = STORE.search(q) if q.strip() else STORE.list_all()
    # Depoya tek kez bakılır; etiket filtresi aynı sonuç listesine uygulanır.
    tag = query.get("tag", "")
    if tag.strip():
        notes = [note for note in notes if has_tag(note, tag)]
    return 200, {"notes": notes, "count": len(notes)}


def export_notes(match, body, query):
    # Sorgu parametreleri indirmeyi daraltmaz; depoya tek kez bakılır.
    notes = STORE.list_all()
    headers = {"Content-Disposition": 'attachment; filename="notlar.json"'}
    return 200, {"notes": notes, "count": len(notes)}, headers


def update_note(match, body, query):
    # Nesne olmayan gövdede `text` alanı yoktur; boş metin hatası döner.
    text = body.get("text") if isinstance(body, dict) else None
    try:
        note = STORE.update_text(int(match.group(1)), text)
    except (EmptyNote, NoteTooLong) as e:
        return 400, {"error": str(e)}
    return (200, note) if note else (404, {"error": "Not bulunamadı"})


def delete_note(match, body, query):
    if STORE.delete(int(match.group(1))):
        return 204, None
    return 404, {"error": "Not bulunamadı"}


def delete_all_notes(match, body, query):
    # `?q=` gibi değeri boş parametreler sözlükte yer almaz; ham metne bakılır.
    if query.raw:
        return 400, {"error": "Toplu silme sorgu parametresi kabul etmez"}
    STORE.delete_all()
    return 204, None


def list_trash(match, body, query):
    notes = STORE.list_trash()
    return 200, {"notes": notes, "count": len(notes)}


def restore_note(match, body, query):
    note = STORE.restore(int(match.group(1)))
    return (200, note) if note else (404, {"error": "Not bulunamadı"})


def pin_note(match, body, query):
    note = STORE.pin(int(match.group(1)))
    return (200, note) if note else (404, {"error": "Not bulunamadı"})


def unpin_note(match, body, query):
    if STORE.unpin(int(match.group(1))):
        return 204, None
    return 404, {"error": "Not bulunamadı"}


def share_note(match, body, query):
    shared = STORE.share(int(match.group(1)))
    if shared is None:
        return 404, {"error": "Not bulunamadı"}
    token, is_new = shared
    return 201 if is_new else 200, {"path": f"/shared/{token}"}


def unshare_note(match, body, query):
    if STORE.unshare(int(match.group(1))):
        return 204, None
    return 404, {"error": "Not bulunamadı"}


def get_shared_note(match, body, query):
    note = STORE.get_shared(match.group(1))
    if note is None:
        return 404, {"error": "Not bulunamadı"}
    # Linki alan kişi yalnızca metni görür.
    return 200, {"text": note["text"]}


def greeting(match, body, query):
    name = query.get("name", "")
    if len(name) > 80:
        return 400, {"error": "Ad en fazla 80 karakter olabilir"}
    english = query.get("lang", "").lower() == "en"
    if english:
        salutation = "Hello"
    else:
        morning = 5 <= utc_now().astimezone(ISTANBUL).hour < 12
        salutation = "Günaydın" if morning else "Selam"
    if not name.strip():
        return 200, {"message": f"{salutation}, {'visitor' if english else 'ziyaretçi'}!"}
    return 200, {"message": f"{salutation}, {name}!"}


ROUTES = [
    ("GET", re.compile(r"^/health$"), health),
    ("GET", re.compile(r"^/greeting$"), greeting),
    ("POST", re.compile(r"^/notes$"), create_note),
    ("GET", re.compile(r"^/notes/(\d+)$"), get_note),
    ("GET", re.compile(r"^/notes$"), list_notes),
    ("GET", re.compile(r"^/notes/export$"), export_notes),
    ("PATCH", re.compile(r"^/notes/(\d+)$"), update_note),
    ("DELETE", re.compile(r"^/notes/(\d+)$"), delete_note),
    ("DELETE", re.compile(r"^/notes$"), delete_all_notes),
    ("GET", re.compile(r"^/trash$"), list_trash),
    ("POST", re.compile(r"^/trash/(\d+)/restore$"), restore_note),
    ("POST", re.compile(r"^/notes/(\d+)/pin$"), pin_note),
    ("DELETE", re.compile(r"^/notes/(\d+)/pin$"), unpin_note),
    ("POST", re.compile(r"^/notes/(\d+)/share$"), share_note),
    ("DELETE", re.compile(r"^/notes/(\d+)/share$"), unshare_note),
    ("GET", re.compile(r"^/shared/([^/]+)$"), get_shared_note),
]


class Handler(BaseHTTPRequestHandler):
    def _dispatch(self, method: str) -> None:
        url = urlparse(self.path)
        body = None
        length = int(self.headers.get("Content-Length") or 0)
        if length:
            try:
                body = json.loads(self.rfile.read(length))
            except json.JSONDecodeError:
                return self._send(400, {"error": "Geçersiz JSON"})
        for m, pattern, handler in ROUTES:
            match = pattern.match(url.path)
            if match and m == method:
                status, payload, *headers = handler(match, body, Query(url.query))
                return self._send(status, payload, *headers)
        self._send(404, {"error": "Bulunamadı"})

    def _send(self, status: int, payload: dict | None, headers: dict[str, str] | None = None) -> None:
        self.send_response(status)
        if status == 204:  # 204 cevabının gövdesi olmaz
            self.end_headers()
            return
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        for name, value in (headers or {}).items():
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):  # noqa: N802
        self._dispatch("GET")

    def do_POST(self):  # noqa: N802
        self._dispatch("POST")

    def do_PATCH(self):  # noqa: N802
        self._dispatch("PATCH")

    def do_DELETE(self):  # noqa: N802
        self._dispatch("DELETE")

    def log_message(self, fmt, *args):  # sessiz
        pass


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8100)
    ap.add_argument("--host", default="127.0.0.1")
    args = ap.parse_args()
    ThreadingHTTPServer((args.host, args.port), Handler).serve_forever()


if __name__ == "__main__":
    main()
