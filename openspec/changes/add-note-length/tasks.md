## factory-drill-fixture

- [ ] 1.1 `server.py`'ye `note_length` handler'ını ekle: not yoksa 404 `{"error": ...}`, varsa 200 `{"length": len(note["text"])}`
- [ ] 1.2 `ROUTES` listesine `GET ^/notes/(\d+)/length$` route'unu ekle
- [ ] 1.3 `services/api/tests/` altına AC-notes-022..026 için unit test ekle
- [ ] 1.4 `acceptance/notes/` altına AC-notes-022..026 için acceptance test ve `trace.yaml` kaydı ekle
