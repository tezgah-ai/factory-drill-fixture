## factory-drill-fixture

- [ ] 1.1 `NoteStore`'a paylaşım anahtarı ekle: standart kütüphanedeki `secrets.token_urlsafe(32)` ile üret, not sözlüğünün dışında tut ki mevcut not cevapları değişmesin.
- [ ] 1.2 Anahtar oluşturma ve anahtardan okumayı depo kilidi altında, süresi dolanları temizledikten sonra yap; aynı nota eşzamanlı paylaşım istekleri tek anahtar üretsin, o sırada silinen not `404` versin.
- [ ] 1.3 Not tek tek silindiğinde, toplu silindiğinde ve süresi dolduğunda anahtarını da sil.
- [ ] 1.4 `POST /notes/{id}/share` endpoint'ini ekle: ilk istekte `201`, tekrarında `200`, not yoksa `404` ve `Not bulunamadı`.
- [ ] 1.5 `GET /shared/{token}` endpoint'ini ekle: yalnızca `text` ve varsa `color` döndür; anahtar geçersizse `404` ve `Not bulunamadı`.
- [ ] 1.6 Unit test yaz: süresi dolan notun linki `404` verir ve paylaşım süresi 30 günü uzatmaz (sahte saatle).
- [ ] 1.7 Unit test yaz: paylaşımdan sonra `get` ve `list_all` cevaplarında yeni alan yoktur.
- [ ] 1.8 `NoteStore`'a paylaşım anahtarını iptal etmeyi ekle: depo kilidi altında, süresi dolanları temizledikten sonra yalnızca anahtarı sil; not ve 30 günlük süresi değişmesin.
- [ ] 1.9 `DELETE /notes/{id}/share` endpoint'ini ekle: not varsa etkin link olsun olmasın `204`, not yoksa `404` ve `Not bulunamadı`.
