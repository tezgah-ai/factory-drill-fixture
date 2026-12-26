"""Not deposu (bellekte)."""
from __future__ import annotations

import itertools
import threading


MAX_TEXT_LENGTH = 1000
COLORS = ("yellow", "blue", "green", "red")


class EmptyNote(ValueError):
    pass


class NoteTooLong(ValueError):
    pass


class InvalidColor(ValueError):
    pass


class NoteStore:
    def __init__(self) -> None:
        self._notes: dict[int, dict] = {}
        self._ids = itertools.count(1)
        self._lock = threading.Lock()

    def create(self, text: str, color: str | None = None) -> dict:
        if not isinstance(text, str) or not text.strip():
            raise EmptyNote("Not metni boş olamaz")
        text = text.strip()
        if len(text) > MAX_TEXT_LENGTH:
            raise NoteTooLong(f"Not en fazla {MAX_TEXT_LENGTH} karakter olabilir")
        if color is not None:
            if not isinstance(color, str) or color.lower() not in COLORS:
                raise InvalidColor("Renk yellow, blue, green ya da red olmalı")
            color = color.lower()
        with self._lock:
            note = {"id": next(self._ids), "text": text}
            if color is not None:
                note["color"] = color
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
