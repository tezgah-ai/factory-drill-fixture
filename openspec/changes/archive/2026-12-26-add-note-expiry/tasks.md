## factory-drill-fixture

- [ ] 1.1 Not deposunda her notun oluşturulma zamanını sakla; zamanı testte değiştirilebilen bir saatten al. Cevaplardaki alanlar (`id`, `text`, `color`) değişmesin.
- [ ] 1.2 Oluşturma, okuma, listeleme ve silme işlemlerinden önce yaşı 30 gün ya da daha fazla olan notları depodan kalıcı olarak sil.
- [ ] 1.3 Bu temizliği mevcut kilit altında yap; aynı anda gelen okuma, listeleme ve silme istekleri sunucu hatası vermesin.
- [ ] 1.4 Saati ileri alan unit test'lerle 30 günlük davranışı doğrula: tam 30 günlük not okunamaz (`404`, `Not bulunamadı`); 30 günden 1 saniye az olan not aynı metinle okunur; 31 günlük not listede yer almaz, yeni not yer alır; 31 gün boyunca hiç istek almamış notu silme `404` ve `Not bulunamadı` döner; 29. günde okunan not 30. günde okunamaz (okumak süreyi uzatmaz).
