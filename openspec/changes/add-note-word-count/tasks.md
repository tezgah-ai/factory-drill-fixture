## factory-drill-fixture

- [ ] 1.1 `server.py`'ye `word_count` handler'ını ekle: not yoksa 404 `{"error": ...}`, varsa `{"words": len(text.split())}`
- [ ] 1.2 `ROUTES` listesine `GET /notes/(\d+)/words` route'unu ekle
- [ ] 1.3 `services/api/tests/test_note_word_count.py` unit testlerini yaz (AC-notes-018..021)
- [ ] 1.4 `acceptance/notes/test_notes.py` ve `trace.yaml` dosyalarına AC-notes-018..021'i ekle
