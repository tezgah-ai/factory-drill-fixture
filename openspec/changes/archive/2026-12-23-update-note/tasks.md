## factory-drill-fixture

- [ ] 1.1 `services/api/src/app/notes.py`'de `NoteStore.update(note_id, text)` ekle: `create` ile aynı doğrulamayı uygula (boşsa `EmptyNote`), notu kilit altında güncelle, metni `strip()` ile kaydet; not yoksa `None` döndür, kimlik değişmez.
- [ ] 1.2 `services/api/src/app/server.py`'ye `update_note` handler'ını ekle: güncellendiyse 200 ve not, yoksa 404 ve `{"error": ...}`, boş metinde 400 ve `{"error": ...}` döndür.
- [ ] 1.3 `ROUTES` listesine `PUT /notes/(\d+)` route'unu ve `Handler`'a `do_PUT` ekle.
- [ ] 1.4 `services/api/tests` altına AC-notes-007..011 için unit test'leri yaz.
- [ ] 1.5 `acceptance/notes/` altına AC-notes-007..011 için acceptance test'leri ekle ve `trace.yaml`'ı güncelle.
