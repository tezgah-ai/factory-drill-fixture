## factory-drill-fixture

- [ ] 1.1 `services/api/src/app/server.py` içindeki `greeting` handler'ında verilen adın boşluk olmayan ilk karakterini büyük harfe çevir; adın geri kalanını ve boşluklarını değiştirme
- [ ] 1.2 Türkçe mesajda `i` → `İ`, `ı` → `I` eşlemesini uygula; İngilizce mesajda standart büyük harf dönüşümünü kullan
- [ ] 1.3 Büyük harfi tek karakter olmayan baş karakteri (örnek: `ß`) aynen bırak ve bunu unit test ile doğrula
- [ ] 1.4 80 karakter sınırı ile varsayılan ad davranışının değişmediğini koru
- [ ] 1.5 Küçük harfli ad bekleyen mevcut unit test'leri (80 adet `ş` kullananlar) yeni davranışa göre güncelle ve yeni senaryolar için unit test ekle
