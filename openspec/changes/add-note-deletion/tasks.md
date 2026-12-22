## factory-drill-fixture

- [ ] 1.1 `services/api/src/app/notes.py`'deki `NoteStore`'a kilit altında çalışan `delete(note_id)` metodu ekle; not varsa kalıcı olarak kaldırıp `True`, yoksa `False` döndür.
- [ ] 1.2 `services/api/src/app/server.py`'ye `delete_note` handler'ını ekle: başarılıysa 204 ve gövdesiz yanıt, not yoksa 404 ve `{"error": "Not bulunamadı"}` döndür.
- [ ] 1.3 `_send`'i 204 yanıtında gövde yazmayacak (Content-Length 0) şekilde uyarla.
- [ ] 1.4 `ROUTES` listesine `DELETE /notes/(\d+)` route'unu ekle.
- [ ] 1.5 `services/api/tests` altına AC-notes-003..006 için unit test'leri yaz.
- [ ] 1.6 `acceptance/notes/` altına AC-notes-003..006 için acceptance test'leri ekle ve `trace.yaml`'ı güncelle.
