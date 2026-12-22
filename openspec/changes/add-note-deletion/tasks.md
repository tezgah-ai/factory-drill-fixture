## factory-drill-fixture

- [ ] 1.1 `NoteStore`'a kilit altında çalışan, notu kalıcı silen ve silinip silinmediğini dönen `delete` metodu ekle
- [ ] 1.2 `server.py`'ye `delete_note` handler'ı ve `DELETE /notes/(\d+)` route'u ekle; olmayan not için `404` ve `{"error": "Not bulunamadı"}` dön
- [ ] 1.3 Başarılı silmede `204` ve gövdesiz yanıt yaz (`_send` gövdesiz yanıtı desteklemeli)
- [ ] 1.4 `NoteStore.delete` ve handler için unit test'leri ekle
- [ ] 1.5 AC-notes-003..006 için acceptance test'lerini ve `acceptance/notes/trace.yaml` kayıtlarını ekle
