## factory-drill-fixture

- [ ] 1.1 `services/api/src/app/server.py` içindeki `greeting` handler'ında Türkçe selamı İstanbul saatine göre seç: 05:00 (dahil) – 12:00 (hariç) `Günaydın`, diğer saatler `Merhaba`. Saati sunucunun yerel saat diliminden bağımsız, standart kütüphaneyle sabit UTC+3 olarak hesapla; İngilizce selamı değiştirme
- [ ] 1.2 Şimdiki zamanı veren kısmı unit test'te sabitlenebilecek biçimde ayır
- [ ] 1.3 `services/api/tests/test_greeting.py` içinde `Merhaba` bekleyen mevcut test'leri saati sabitleyerek günün her saatinde aynı sonucu verecek hâle getir
- [ ] 1.4 Sınır saatleri için unit test ekle: İstanbul saatiyle 04:59 `Merhaba`, 05:00 `Günaydın`, 11:59 `Günaydın`, 12:00 `Merhaba`
- [ ] 1.5 Unit test ekle: sabah saatinde ad verilmeden `Günaydın, ziyaretçi!`, `lang=en` ile `Hello, Ada!`
