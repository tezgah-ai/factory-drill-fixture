## factory-drill-fixture

- [ ] 1.1 `services/api/src/app/server.py`'ye `reverse_note` handler'ını ekle (not yoksa 404 `{"error": "Not bulunamadı"}`, varsa 200 `{"text": text[::-1]}`; store'a yazma)
- [ ] 1.2 `ROUTES` listesine `GET ^/notes/(\d+)/reverse$` route'unu ekle
- [ ] 1.3 `services/api/tests/` altına AC-notes-029..033 için unit test ekle
- [ ] 1.4 `acceptance/notes/test_notes.py` ve `acceptance/notes/trace.yaml` dosyalarına AC-notes-029..033 için acceptance test ve izleme kaydı ekle
