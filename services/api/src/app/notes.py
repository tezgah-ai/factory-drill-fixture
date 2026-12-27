"""Not deposu (bellekte)."""
from __future__ import annotations

import heapq
import itertools
import secrets
import threading
import time
from collections.abc import Callable


MAX_TEXT_LENGTH = 1000
NOTE_TTL_SECONDS = 90 * 24 * 60 * 60
MAX_TAG_LENGTH = 30
MAX_TAGS = 10
_I_VARIANTS = str.maketrans("İIı", "iii")


def _fold(text: str) -> str:
    """Aramada karşılaştırma biçimi: büyük/küçük harf ve i çeşitleri eşitlenir."""
    # Çeviri önce yapılır: casefold `İ` harfini `i` + birleşen nokta olarak verir.
    return text.translate(_I_VARIANTS).casefold()


class EmptyNote(ValueError):
    pass


class NoteTooLong(ValueError):
    pass


class InvalidTags(ValueError):
    pass


def has_tag(note: dict, tag: str) -> bool:
    """Notun, ifadenin tamamıyla eşleşen bir etiketi var mı."""
    needle = _fold(tag.strip())
    return any(_fold(own) == needle for own in note.get("tags", ()))


def _clean_tags(tags: list[str] | None) -> list[str]:
    """Kırpılmış ve yinelenenleri atılmış etiketleri verir; etiket yoksa boş liste."""
    if tags is None:
        return []
    if not isinstance(tags, list) or not all(isinstance(tag, str) and tag.strip() for tag in tags):
        raise InvalidTags("Etiketler boş olmayan metinlerden oluşan bir liste olmalı")
    unique: dict[str, str] = {}
    for tag in (tag.strip() for tag in tags):
        if len(tag) > MAX_TAG_LENGTH:
            raise InvalidTags(f"Etiket en fazla {MAX_TAG_LENGTH} karakter olabilir")
        unique.setdefault(_fold(tag), tag)
    if len(unique) > MAX_TAGS:
        raise InvalidTags(f"Bir notta en fazla {MAX_TAGS} etiket olabilir")
    return list(unique.values())


def _clean_text(text: str) -> str:
    """Oluşturma ve düzenlemenin ortak metin kuralları; kırpılmış metni verir."""
    if not isinstance(text, str) or not text.strip():
        raise EmptyNote("Not metni boş olamaz")
    text = text.strip()
    if len(text) > MAX_TEXT_LENGTH:
        raise NoteTooLong(f"Not en fazla {MAX_TEXT_LENGTH} karakter olabilir")
    return text


class NoteStore:
    def __init__(self, clock: Callable[[], float] = time.monotonic) -> None:
        self._clock = clock
        self._notes: dict[int, dict] = {}
        # Çöp kutusu silinme sırasını korur.
        self._trash: dict[int, dict] = {}
        # (oluşturulma zamanı, kimlik) yığını: en eski not en üsttedir. Çöp kutusu büyüdükçe
        # süre kontrolü yavaşlamasın diye bütün notlar taranmaz.
        self._by_age: list[tuple[float, int]] = []
        # Paylaşım anahtarları not sözlüğünün dışında tutulur; not cevaplarında görünmez.
        self._tokens: dict[int, str] = {}
        self._shared_ids: dict[str, int] = {}
        self._ids = itertools.count(1)
        self._lock = threading.Lock()

    def create(self, text: str, tags: list[str] | None = None) -> dict:
        text = _clean_text(text)
        tags = _clean_tags(tags)
        with self._lock:
            self._purge_expired()
            note = {"id": next(self._ids), "text": text}
            if tags:
                note["tags"] = tags
            self._notes[note["id"]] = note
            heapq.heappush(self._by_age, (self._clock(), note["id"]))
        return note

    def get(self, note_id: int) -> dict | None:
        with self._lock:
            self._purge_expired()
            return self._notes.get(note_id)

    def list_all(self) -> list[dict]:
        """Bütün notları sabit olanlar önce, her grup en yenisi önce olacak şekilde verir."""
        with self._lock:
            self._purge_expired()
            # Sözlük eklenme sırasını korur; düzenleme ve sabitleme notun yerini değiştirmez.
            newest_first = reversed(self._notes.values())
            # Sıralama kararlıdır: her grupta en yenisi önce sırası korunur.
            return sorted(newest_first, key=lambda note: not note.get("pinned", False))

    def search(self, query: str) -> list[dict]:
        """Metninde ifade geçen notları `list_all` sırasıyla verir."""
        needle = _fold(query.strip())
        return [note for note in self.list_all() if needle in _fold(note["text"])]

    def filter_by_tag(self, tag: str) -> list[dict]:
        """Verilen etiketi taşıyan notları `list_all` sırasıyla verir."""
        return [note for note in self.list_all() if has_tag(note, tag)]

    def pin(self, note_id: int) -> dict | None:
        """Notu sabitler; not yoksa None döner. Oluşturulma zamanı değişmez."""
        with self._lock:
            self._purge_expired()
            note = self._notes.get(note_id)
            if note is None:
                return None
            # Daha önce döndürülen sözlük değişmesin diye yenisi yazılır.
            pinned = {**note, "pinned": True}
            self._notes[note_id] = pinned
        return pinned

    def unpin(self, note_id: int) -> bool:
        """Notun sabitliğini kaldırır. Not yoksa False döner."""
        with self._lock:
            self._purge_expired()
            note = self._notes.get(note_id)
            if note is None:
                return False
            self._notes[note_id] = {key: value for key, value in note.items() if key != "pinned"}
        return True

    def update_text(self, note_id: int, text: str) -> dict | None:
        """Notun metnini değiştirir; not yoksa None döner. Oluşturulma zamanı değişmez."""
        text = _clean_text(text)
        with self._lock:
            self._purge_expired()
            note = self._notes.get(note_id)
            if note is None:
                return None
            # Daha önce döndürülen sözlük değişmesin diye yenisi yazılır; sıradaki yeri korunur.
            updated = {**note, "text": text}
            self._notes[note_id] = updated
        return updated

    def delete(self, note_id: int) -> bool:
        """Notu çöp kutusuna taşır. Not yoksa False döner."""
        with self._lock:
            self._purge_expired()
            if note_id not in self._notes:
                return False
            self._move_to_trash(note_id)
        return True

    def delete_all(self) -> None:
        """Bütün notları çöp kutusuna taşır. Kimlik sayacı sıfırlanmaz."""
        with self._lock:
            self._purge_expired()
            # Eskiden yeniye taşınır: birlikte silinenlerde en yeni oluşturulan önce listelenir.
            for note_id in list(self._notes):
                self._move_to_trash(note_id)

    def list_trash(self) -> list[dict]:
        """Çöp kutusundaki notları son silinen önce olacak şekilde verir."""
        with self._lock:
            self._purge_expired()
            return list(reversed(self._trash.values()))

    def restore(self, note_id: int) -> dict | None:
        """Notu çöp kutusundan geri getirir; çöp kutusunda yoksa None döner."""
        with self._lock:
            self._purge_expired()
            note = self._trash.pop(note_id, None)
            if note is None:
                return None
            self._notes[note_id] = note
            # Kimlikler oluşturulma sırasıyla artar; not eski sırasına döner.
            self._notes = dict(sorted(self._notes.items()))
        return note

    def share(self, note_id: int) -> tuple[str, bool] | None:
        """(paylaşım anahtarı, yeni mi oluşturuldu) verir; not yoksa None döner."""
        with self._lock:
            self._purge_expired()
            if note_id not in self._notes:
                return None
            token = self._tokens.get(note_id)
            if token is not None:
                return token, False
            token = secrets.token_urlsafe(32)
            self._tokens[note_id] = token
            self._shared_ids[token] = note_id
        return token, True

    def unshare(self, note_id: int) -> bool:
        """Notun paylaşım linkini iptal eder; not kalır. Not yoksa False döner."""
        with self._lock:
            self._purge_expired()
            if note_id not in self._notes:
                return False
            self._drop_token(note_id)
        return True

    def get_shared(self, token: str) -> dict | None:
        """Paylaşım anahtarının notunu verir; anahtar geçersizse None döner."""
        with self._lock:
            self._purge_expired()
            note_id = self._shared_ids.get(token)
            return None if note_id is None else self._notes[note_id]

    def _move_to_trash(self, note_id: int) -> None:
        """Var olan notu çöp kutusuna taşır ve paylaşım linkini iptal eder. Kilit altında çağrılır."""
        self._trash[note_id] = self._notes.pop(note_id)
        self._drop_token(note_id)

    def _drop_token(self, note_id: int) -> None:
        """Notun paylaşım anahtarı varsa siler. Kilit altında çağrılır."""
        token = self._tokens.pop(note_id, None)
        if token is not None:
            del self._shared_ids[token]

    def _purge_expired(self) -> None:
        """Süresi dolan notları, çöp kutusundakiler dahil, kalıcı olarak siler. Kilit altında çağrılır."""
        now = self._clock()
        while self._by_age and now - self._by_age[0][0] >= NOTE_TTL_SECONDS:
            _, note_id = heapq.heappop(self._by_age)
            self._notes.pop(note_id, None)
            self._trash.pop(note_id, None)
            self._drop_token(note_id)
