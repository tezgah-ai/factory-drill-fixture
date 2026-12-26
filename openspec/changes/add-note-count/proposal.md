# Not sayısı görünsün

## Neden

Kullanıcı kaç notu olduğunu görmek istiyor.

## Ne değişiyor

- `GET /notes` cevabına, kayıtlı not sayısını veren tam sayı `count` alanı eklenir.
- `count`, aynı cevaptaki `notes` listesinin eleman sayısıdır; hiç not yoksa `0` olur.

## Kullanıcı

API ile not oluşturan ve okuyan kullanıcı.

## Kapsam dışı

- Yalnızca sayıyı döndüren ayrı bir endpoint.
- Filtreye göre sayım (örnek: renge göre).
- Silinen notların ya da bugüne kadar oluşturulan toplam notların sayısı.
- Sayfalama ve not sayısına sınır.
- Görsel arayüz.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture`: tek repo.

### Mevcut durum

- Bugün `GET /notes` `200` ile yalnızca `notes` alanını döner; not sayısı alanı yoktur. `factory-drill-fixture:services/api/src/app/server.py:38`
- Liste, süresi dolan notlar silindikten sonra kalan notların o anki kopyasıdır. `factory-drill-fixture:services/api/src/app/notes.py:59`
- Not sayısını veren ayrı bir endpoint yoktur. `factory-drill-fixture:services/api/src/app/server.py:58`
- Mevcut liste senaryoları `notes` alanını tarif eder, cevapta başka alan olmasını yasaklamaz. `AC-notes-003`, `AC-notes-004`

### Değişecekler ve eklenecekler

- `GET /notes` cevabı değişecek: `notes` alanının yanına `count` alanı eklenecek.
- `notes` alanı, status ve diğer endpoint'ler değişmeyecek.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

- `Notları listeleme`: bugün `GET /notes` cevabında yalnızca `notes` alanı var → bu işten sonra `count` alanı da var.
