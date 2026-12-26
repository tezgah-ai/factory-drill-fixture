# Not sayısı görünsün

## Neden

Kullanıcı kaç notu olduğunu görmek istiyor.

## Ne değişiyor

- `GET /notes` cevabına, not sayısını veren tam sayı `count` alanı eklenir.
- `count`, aynı cevaptaki `notes` listesinin eleman sayısıdır; liste boşsa `0` olur.
- Arama yapıldığında (`q`) `count` eşleşen notların sayısıdır.

## Kullanıcı

API ile not oluşturan ve okuyan kullanıcı.

## Kapsam dışı

- Yalnızca sayıyı döndüren ayrı bir endpoint.
- Arama sırasında eşleşenlerin yanında toplam not sayısını da vermek.
- Renge göre ayrı sayım.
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

- Bugün `GET /notes` `200` ile yalnızca `notes` alanını döner; not sayısı alanı yoktur. `factory-drill-fixture:services/api/src/app/server.py:40`
- Boş olmayan bir `q` verilirse aynı cevapta yalnızca eşleşen notlar döner; yalnızca boşluktan oluşan `q` bütün notları verir. `factory-drill-fixture:services/api/src/app/server.py:39`
- Liste, süresi dolan notlar silindikten sonra kalan notların o anki kopyasıdır. `factory-drill-fixture:services/api/src/app/notes.py:66`
- Not sayısını veren ayrı bir endpoint yoktur. `factory-drill-fixture:services/api/src/app/server.py:60`
- Mevcut liste ve arama senaryoları `notes` alanını tarif eder, cevapta başka alan olmasını yasaklamaz. `AC-notes-003`, `AC-notes-004`, `AC-notes-020`, `AC-notes-023`

### Değişecekler ve eklenecekler

- `GET /notes` cevabı, aramalı ve aramasız, değişecek: `notes` alanının yanına `count` alanı eklenecek.
- `notes` alanı, status ve diğer endpoint'ler değişmeyecek.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

- `Notları listeleme`: bugün `GET /notes` cevabında yalnızca `notes` alanı var → bu işten sonra `count` alanı da var.
- `Notlarda arama`: bugün `GET /notes?q=...` cevabında yalnızca `notes` alanı var → bu işten sonra eşleşen not sayısını veren `count` alanı da var.
