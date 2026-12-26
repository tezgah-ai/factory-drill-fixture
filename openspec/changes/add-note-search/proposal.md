# Notlarda metin arama

## Neden

Not sayısı arttıkça kullanıcı aradığı notu bulamıyor. Bugün tek seçenek bütün listeyi gözle taramak.

## Ne değişiyor

- `GET /notes` isteğe bağlı `q` parametresi alır ve yalnızca metninde `q` değeri geçen notları döner.
- Arama büyük/küçük harf ayırmaz; `i`, `İ`, `ı` ve `I` aynı harf sayılır.
- `q` verilmemiş, boş ya da yalnızca boşluksa bütün notlar listelenir.

## Kullanıcı

API ile not oluşturan ve okuyan kullanıcı.

## Kapsam dışı

- Renge ya da tarihe göre süzme, etiket ya da klasör.
- Sıralamayı değiştirmek, alaka düzeyine göre sıralama, sayfalama.
- Yazım hatasına toleranslı arama, kelime kökü eşleştirme, birden çok kelimeyi ayrı ayrı arama.
- `ş`/`s`, `ğ`/`g` gibi aksanlı ve aksansız harfleri aynı saymak.
- Eşleşen bölümü cevapta işaretlemek.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture`: tek repo.

### Mevcut durum

- `GET /notes` bütün kayıtlı notları döner; query parametrelerine bakmaz. `factory-drill-fixture:services/api/src/app/server.py:37`
- Bugün `GET /notes?q=süt` isteği `200` ve metninde `süt` geçmeyenler dahil bütün notları döner. `factory-drill-fixture:services/api/src/app/server.py:38`
- Notlar oluşturulma sırasıyla döner. `factory-drill-fixture:services/api/src/app/notes.py:50`
- Query string'deki boş değerli parametre handler'a ulaşmaz; aynı parametre tekrarlanırsa ilk değer kullanılır. `factory-drill-fixture:services/api/src/app/server.py:85`
- Not metni baştaki ve sondaki boşluklar atılarak saklanır. `factory-drill-fixture:services/api/src/app/notes.py:33`

### Değişecekler ve eklenecekler

- Not listesine metin araması eklenecek.
- Boş olmayan `q` taşıyan `GET /notes` isteğinin cevabı değişecek: bugün bütün notlar dönüyor, bu işten sonra yalnızca eşleşen notlar dönecek.
- `q` taşımayan `GET /notes` isteğinin cevabı değişmeyecek.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

- `Notları listeleme`: bugün `q` parametresi yok sayılır ve bütün notlar listelenir → bu işten sonra boş olmayan `q` verilirse yalnızca metni eşleşen notlar listelenir.
