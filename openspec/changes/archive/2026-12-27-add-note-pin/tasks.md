## factory-drill-fixture

- [ ] 1.1 `NoteStore`'a kilit altında çalışan sabitleme ve sabitliği kaldırma işlemlerini ekle; süresi dolan ya da olmayan not için "bulunamadı" dönsün, daha önce döndürülen not sözlüğü yerinde değiştirilmesin, oluşturulma zamanı aynı kalsın.
- [ ] 1.2 Listelemede sabit notları öne al, her grupta bugünkü sırayı (en yenisi önce) koru; arama ve etiket filtresi de bu sırayı izlesin.
- [ ] 1.3 `POST /notes/{id}/pin` ve `DELETE /notes/{id}/pin` endpoint'lerini ekle.
- [ ] 1.4 Unit test: sabit not da 30 gün sonunda silinir ve sabitleme süreyi uzatmaz (saat ileri alınarak).
- [ ] 1.5 Unit test: sabit notun paylaşım adresi cevabında `pinned` alanı yoktur; silme ve toplu silme sabit notu da siler.
