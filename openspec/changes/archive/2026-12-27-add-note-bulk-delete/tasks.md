## factory-drill-fixture

- [ ] 1.1 `NoteStore`'a bütün notları ve oluşturulma zamanlarını aynı kilit altında temizleyen bir işlem ekle; kimlik sayacını sıfırlama.
- [ ] 1.2 `server.py`'ye `DELETE /notes` route'unu ekle; başarıda gövdesiz `204` döndür.
- [ ] 1.3 İstekte sorgu parametresi varsa, değeri boş olsa da (`?q=`), hiçbir şey silmeden `400` ve `Toplu silme sorgu parametresi kabul etmez` döndür. Handler'a gelen `query` değeri boş parametreleri içermediği için ham sorgu metnine bak.
- [ ] 1.4 Toplu silme, sorgu parametresi reddi ve kimlik sayacının korunması için unit test ekle.
