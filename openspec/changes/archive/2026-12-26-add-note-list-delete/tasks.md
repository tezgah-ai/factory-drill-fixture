## factory-drill-fixture

- [ ] 1.1 `NoteStore`'a notları oluşturulma sırasıyla döndüren listeleme ekle; listeyi mevcut lock altında kopyalayarak al.
- [ ] 1.2 `NoteStore`'a kimlikle silme ekle; silmeyi lock altında tek adımda yap, böylece aynı notu aynı anda silen isteklerden yalnızca biri başarılı olsun. Kimlik sayacını geri alma.
- [ ] 1.3 `server.py`'ye `GET /notes` route'unu ekle ve listeyi `notes` alanında döndür.
- [ ] 1.4 `server.py`'ye `DELETE /notes/{id}` route'unu ekle; not yoksa `404` ve `Not bulunamadı` döndür.
- [ ] 1.5 `_send`'in `204` cevabını gövdesiz göndermesini sağla.
