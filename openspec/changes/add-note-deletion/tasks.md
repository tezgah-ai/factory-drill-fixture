## factory-drill-fixture

- [ ] 1.1 `services/api/src/app/notes.py`'de `NoteStore.delete(note_id)` ekle: notu kilit altında kalıcı olarak sil, silindiyse `True`, yoksa `False` döndür.
- [ ] 1.2 `services/api/src/app/server.py`'ye `delete_note` handler'ını ekle: silindiyse 200 ve `{"deleted": true}`, yoksa 404 ve `{"error": ...}` döndür.
- [ ] 1.3 `ROUTES` listesine `DELETE /notes/(\d+)` route'unu ekle.
- [ ] 1.4 `services/api/tests` altına AC-notes-003..006 için unit test'leri yaz.
- [ ] 1.5 `acceptance/notes/` altına AC-notes-003..006 için acceptance test'leri ekle ve `trace.yaml`'ı güncelle.
