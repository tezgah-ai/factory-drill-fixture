## factory-drill-fixture

- [ ] 1.1 Depoya çöp kutusu ekle: tek not silme ve toplu silme notu silinme sırasıyla çöp kutusuna taşısın; paylaşım linki bugünkü gibi iptal edilsin
- [ ] 1.2 Süre dolumunu çöp kutusundaki notlara da uygula: süre oluşturulma anından sayılsın, süresi dolan not çöp kutusundan ve geri getirmeden kalıcı olarak çıksın
- [ ] 1.3 Geri getirmeyi ekle: notu kimlik, metin, etiket, sabitlik ve oluşturulma zamanıyla geri koy; liste oluşturulma sırasını korusun
- [ ] 1.4 Taşıma ve geri getirmeyi aynı kilit altında yap; aynı nota eşzamanlı geri getirme isteklerinden yalnızca biri başarılı olsun
- [ ] 1.5 `GET /trash` ve `POST /trash/{id}/restore` endpoint'lerini ekle
- [ ] 1.6 Unit test: çöp kutusundaki not 90 gün sonunda kalıcı silinir, geri getirilen notun süresi uzamaz, boş çöp kutusu boş liste ve `count` 0 döner
