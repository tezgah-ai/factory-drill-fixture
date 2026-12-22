## factory-drill-fixture

- [ ] 1.1 `NoteStore`'a kilit altında notu silen ve silinip silinmediğini döndüren `delete` metodu ekle (`services/api/src/app/notes.py`)
- [ ] 1.2 `server.py`'de gövdesiz 204 yanıtı yazabilmesi için `_send`'i uyarla (Content-Length: 0, JSON gövdesi yok)
- [ ] 1.3 `delete_note` handler'ını ve `DELETE /notes/(\d+)` route'unu ekle; olmayan not için `404` ve `{"error": ...}` dön
- [ ] 1.4 AC-notes-003..006 için unit test'leri yaz (`services/api/tests/test_notes.py`)
- [ ] 1.5 AC-notes-003..006 için acceptance test'lerini ve `acceptance/notes/trace.yaml` kayıtlarını ekle
