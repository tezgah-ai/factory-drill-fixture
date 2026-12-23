"""Not deposu (bellekte)."""
from __future__ import annotations

import itertools
import threading


class EmptyNote(ValueError):
    pass


class NoteStore:
    def __init__(self) -> None:
        self._notes: dict[int, dict] = {}
        self._ids = itertools.count(1)
        self._lock = threading.Lock()

    def create(self, text: str) -> dict:
        if not isinstance(text, str) or not text.strip():
            raise EmptyNote("Not metni boş olamaz")
        with self._lock:
            note = {"id": next(self._ids), "text": text.strip()}
            self._notes[note["id"]] = note
        return note

    def get(self, note_id: int) -> dict | None:
        return self._notes.get(note_id)

    def count(self) -> int:
        with self._lock:
            return len(self._notes)

    def list(self) -> list[dict]:
        with self._lock:
            return [dict(n) for _, n in sorted(self._notes.items())]

    def search(self, q: str) -> list[dict]:
        needle = q.casefold()
        with self._lock:
            return [
                dict(n)
                for _, n in sorted(self._notes.items())
                if needle in n["text"].casefold()
            ]

    def update(self, note_id: int, text: str) -> dict | None:
        if not isinstance(text, str) or not text.strip():
            raise EmptyNote("Not metni boş olamaz")
        with self._lock:
            note = self._notes.get(note_id)
            if note is None:
                return None
            note["text"] = text.strip()
            return dict(note)

    def delete(self, note_id: int) -> bool:
        with self._lock:
            return self._notes.pop(note_id, None) is not None
