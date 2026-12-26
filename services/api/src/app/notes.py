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

    def list_all(self) -> list[dict]:
        with self._lock:
            return list(self._notes.values())

    def delete(self, note_id: int) -> bool:
        with self._lock:
            return self._notes.pop(note_id, None) is not None
