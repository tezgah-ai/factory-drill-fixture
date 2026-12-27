# Notların saklama süresini 90 güne çıkarma

## Neden

Notlar oluşturulduktan 30 gün sonra siliniyor. Issue bu süreyi çok kısa buluyor.

## Ne değişiyor

- Not, oluşturulmasının üzerinden 30 gün yerine 90 gün (90 × 24 saat) geçince silinir.
- Sürenin geri kalan kuralları aynı kalır: süre oluşturmadan sayılır; okumak, düzenlemek, sabitlemek ya da paylaşmak süreyi uzatmaz; süresi dolan not geri getirilemez.

## Kullanıcı

API ile not oluşturan, okuyan ve paylaşan kullanıcı.

## Kapsam dışı

- Süreyi tamamen kaldırmak (notları süresiz saklamak).
- Süreyi kullanıcıya, nota ya da ortama göre ayarlanabilir yapmak; sabit notları süreden muaf tutmak.
- Notların kalıcı saklanması: notlar bugünkü gibi bellekte tutulur.
- Cevaplara oluşturulma ya da son kullanma tarihi eklemek, silinmeden önce uyarmak.
- Daha önce silinmiş notları geri getirmek.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture`: tek repo.

### Mevcut durum

- Saklama süresi tek bir sabittir ve 30 gündür. `factory-drill-fixture:services/api/src/app/notes.py:12`
- Yaşı bu süreye ulaşan not, paylaşım anahtarıyla birlikte depodan kalıcı olarak silinir. `factory-drill-fixture:services/api/src/app/notes.py:200`
- Bugün 30 günlük ya da daha eski bir not için `GET /notes/{id}` `404` ve `Not bulunamadı` döner. `factory-drill-fixture:services/api/src/app/server.py:49`
- Gereksinim metni süreyi 30 gün (30 × 24 saat) olarak yazar. `openspec/specs/notes/spec.md:53`
- Notlar bellekte tutulur; süreç yeniden başlayınca süreden bağımsız olarak kaybolur. `factory-drill-fixture:services/api/src/app/notes.py:71`
- `GET /notes/export` notları listeyle aynı depodan alır; süresi dolan not indirilen dosyada yer almaz. `factory-drill-fixture:services/api/src/app/server.py:65`
- Sabitlemek süreyi uzatmaz. `factory-drill-fixture:services/api/tests/test_notes.py:1338`
- Unit test'ler 30 günlük sınırı saati ileri alarak doğrular. `factory-drill-fixture:services/api/tests/test_notes.py:290`

### Değişecekler ve eklenecekler

- Saklama süresi 90 güne çıkacak.
- Yaşı 30 gün ile 90 gün arasında olan bir notun cevabı değişecek: bugün `404` dönen okuma, düzenleme, silme, sabitleme ve paylaşma istekleri notu bulacak; not listede, aramada, etiket filtresinde, indirilen dosyada ve paylaşım linkinde görünecek.
- 30 günden yeni notların davranışı değişmeyecek.
- 30 günlük sınıra bağlı unit test'ler 90 güne göre güncellenecek.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

- `Notları listeleme`: bugün not oluşturulmasının üzerinden 30 gün geçince silinir → bu işten sonra 90 gün geçince silinir.
