## factory-drill-fixture

- [ ] 1.1 Not deposuna arama ekle: ifadenin kenar boşluklarını at; hem ifadede hem not metninde `İ`, `I`, `ı` harflerini `i` yap ve `casefold` uygula; düz alt metin eşleşmesiyle oluşturulma sırasını koruyarak filtrele; süresi dolan notlar aramadan önce silinsin
- [ ] 1.2 `GET /notes` handler'ında `q` parametresini oku; yoksa ya da yalnızca boşluksa bütün notları, değilse arama sonucunu `notes` alanında döndür
- [ ] 1.3 Sahte saatle unit test yaz: 30 günü dolan not, metni eşleşse de arama sonucunda yer almaz
