"""Fixture API'si: yalnızca standart kütüphane.

Yeni endpoint eklemek için ROUTES listesine (method, regex, handler) eklenir.
Handler imzası: handler(match, body: dict | None, query: dict) -> (status, dict)
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from .calc import InvalidExpression, evaluate
from .notes import EmptyNote, NoteStore

STORE = NoteStore()


def health(match, body, query):
    return 200, {"status": "ok", "commit": os.environ.get("APP_COMMIT", "unknown")}


def create_note(match, body, query):
    try:
        return 201, STORE.create((body or {}).get("text", ""))
    except EmptyNote as e:
        return 400, {"error": str(e)}


def get_note(match, body, query):
    note = STORE.get(int(match.group(1)))
    return (200, note) if note else (404, {"error": "Not bulunamadı"})


def update_note(match, body, query):
    try:
        note = STORE.update(int(match.group(1)), (body or {}).get("text", ""))
    except EmptyNote as e:
        return 400, {"error": str(e)}
    return (200, note) if note else (404, {"error": "Not bulunamadı"})


def delete_note(match, body, query):
    if STORE.delete(int(match.group(1))):
        return 200, {"deleted": True}
    return 404, {"error": "Not bulunamadı"}


def word_count(match, body, query):
    note = STORE.get(int(match.group(1)))
    if not note:
        return 404, {"error": "Not bulunamadı"}
    return 200, {"words": len(note["text"].split())}


def reverse_note(match, body, query):
    note = STORE.get(int(match.group(1)))
    if not note:
        return 404, {"error": "Not bulunamadı"}
    return 200, {"text": note["text"][::-1]}


def count_notes(match, body, query):
    return 200, {"count": STORE.count()}


def list_notes(match, body, query):
    return 200, {"notes": STORE.list()}


def search_notes(match, body, query):
    q = ((query or {}).get("q") or "").strip()
    if not q:
        return 400, {"error": "q boş olamaz"}
    return 200, {"notes": STORE.search(q)}


MAX_NAME_LENGTH = 50


def greeting(match, body, query):
    query = query or {}
    lang = query.get("lang", "tr")
    if lang not in ("tr", "en"):
        return 400, {"error": "lang yalnızca 'en' ya da 'tr' olabilir"}
    name = query.get("name", "").strip()
    if len(name) > MAX_NAME_LENGTH:
        return 400, {"error": f"name en fazla {MAX_NAME_LENGTH} karakter olabilir"}
    if lang == "en":
        return 200, {"message": f"Hello, {name or 'world'}!"}
    return 200, {"message": f"Merhaba, {name or 'dünya'}!"}


def calc(match, body, query):
    expression = (body or {}).get("expression") if isinstance(body, dict) else None
    try:
        result = evaluate(expression)
    except InvalidExpression as e:
        return 400, {"error": str(e)}
    return 200, {"result": result}


MIN_YEAR = 1
MAX_YEAR = 9999


def leap(match, body, query):
    raw = (query or {}).get("year")
    if raw is None or raw == "":
        return 400, {"error": "year zorunludur"}
    if not re.fullmatch(r"[0-9]+", raw):
        return 400, {"error": "year tam sayı olmalı"}
    year = int(raw)
    if not MIN_YEAR <= year <= MAX_YEAR:
        return 400, {"error": f"year {MIN_YEAR}-{MAX_YEAR} aralığında olmalı"}
    is_leap = year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
    return 200, {"year": year, "leap": is_leap}


WEEKDAY_NAMES = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]


def weekday(match, body, query):
    raw = (query or {}).get("date")
    if raw is None or raw == "":
        return 400, {"error": "date zorunludur"}
    m = re.fullmatch(r"([0-9]{4})-([0-9]{2})-([0-9]{2})", raw)
    if not m:
        return 400, {"error": "date YYYY-MM-DD biçiminde olmalı"}
    try:
        parsed = datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    except ValueError:
        return 400, {"error": "date geçerli bir takvim tarihi olmalı"}
    return 200, {"date": raw, "weekday": WEEKDAY_NAMES[parsed.weekday()]}


ROUTES = [
    ("GET", re.compile(r"^/health$"), health),
    ("GET", re.compile(r"^/calendar/leap$"), leap),
    ("GET", re.compile(r"^/calendar/weekday$"), weekday),
    ("GET", re.compile(r"^/greeting$"), greeting),
    ("POST", re.compile(r"^/calc$"), calc),
    ("POST", re.compile(r"^/notes$"), create_note),
    ("GET", re.compile(r"^/notes$"), list_notes),
    ("GET", re.compile(r"^/notes/count$"), count_notes),
    ("GET", re.compile(r"^/notes/search$"), search_notes),
    ("GET", re.compile(r"^/notes/(\d+)$"), get_note),
    ("GET", re.compile(r"^/notes/(\d+)/words$"), word_count),
    ("GET", re.compile(r"^/notes/(\d+)/reverse$"), reverse_note),
    ("PUT", re.compile(r"^/notes/(\d+)$"), update_note),
    ("DELETE", re.compile(r"^/notes/(\d+)$"), delete_note),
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
                status, payload = handler(match, body, {k: v[0] for k, v in parse_qs(url.query).items()})
                return self._send(status, payload)
        self._send(404, {"error": "Bulunamadı"})

    def _send(self, status: int, payload: dict) -> None:
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):  # noqa: N802
        self._dispatch("GET")

    def do_POST(self):  # noqa: N802
        self._dispatch("POST")

    def do_PUT(self):  # noqa: N802
        self._dispatch("PUT")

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
