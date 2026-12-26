## factory-drill-fixture

- [ ] 1.1 Not deposunda not oluşturmaya `tags` alanını ekle: tip kontrolü, kenar boşluğu kırpma, boş etiket reddi, 30 karakter sınırı, aramadaki harf eşitliğiyle yinelenenleri teke indirme, ardından 10 etiket sınırı; etiketsiz notta alanı hiç ekleme; metin düzenleme etiketleri korumalı
- [ ] 1.2 `POST /notes` handler'ında `tags` alanını depoya geçir ve etiket hatalarını `400` ile döndür
- [ ] 1.3 Not deposuna etikete göre filtrelemeyi ekle (tam eşleşme, aramadaki harf eşitliği, süresi dolan notlar hariç)
- [ ] 1.4 `GET /notes` handler'ında boş olmayan `tag` parametresini uygula; `q` ile birlikte verilirse ikisine de uyan notları döndür ve `count` değerini sonuç listesinden hesapla
- [ ] 1.5 Unit test: süresi dolan etiketli not `tag` filtresinde yer almaz (saat ileri alınarak)
