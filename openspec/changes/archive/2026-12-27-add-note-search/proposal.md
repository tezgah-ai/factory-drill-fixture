# Notlarda arama

## Neden

Kullanıcı notlarının içinde arama yapabilmek istiyor. Bugün yalnızca bütün notlar listelenebiliyor ya da kimliği bilinen tek not okunabiliyor.

## Ne değişiyor

`GET /notes` isteği isteğe bağlı bir `q` parametresi alır. `q` verildiğinde cevapta yalnızca metninde bu ifade geçen notlar yer alır. Büyük/küçük harf ayrımı yapılmaz.

## Kullanıcı

Not oluşturup sonra aradığı notu içindeki bir kelime ya da ifadeyle bulmak isteyen API kullanıcısı.

## Kapsam dışı

- Türkçe karakter toleransı (`s` ile `ş`, `o` ile `ö` eşleşmesi); yalnızca `i`, `İ`, `ı`, `I` birbirine eşit sayılır.
- Birden çok kelimeyi ayrı ayrı arama, joker karakter ve regex.
- Alaka düzeyine göre sıralama, sayfalama ve eşleşen kısmı vurgulama.
- Renge göre arama ya da filtreleme.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture` (tek repo).

### Mevcut durum

- `GET /notes` sorgu parametrelerine bakmadan süresi dolmamış bütün notları döner; bugün `GET /notes?q=süt` isteği de `200` ile bu notların hepsini verir: `factory-drill-fixture:services/api/src/app/server.py:38`
- Sorgu parametreleri handler'lara zaten iletiliyor: `factory-drill-fixture:services/api/src/app/server.py:81`
- Notlar bellekte tutulur ve oluşturulma sırasıyla listelenir: `factory-drill-fixture:services/api/src/app/notes.py:62`
- Süresi 30 günü dolan notlar listelemeden önce silinir: `factory-drill-fixture:services/api/src/app/notes.py:61`
- Not metni baştaki ve sondaki boşluklar atılarak saklanır: `factory-drill-fixture:services/api/src/app/notes.py:38`
- Renkli notta `color` alanı notla birlikte saklanır ve döner: `factory-drill-fixture:services/api/src/app/notes.py:49`
- Listeleme davranışı `openspec/specs/notes/spec.md` içinde AC-notes-003, AC-notes-004 ve AC-notes-013 ile tanımlı.

### Değişecekler ve eklenecekler

- Değişir: boş olmayan `q` ile gelen `GET /notes` isteği artık bütün notları değil, yalnızca eşleşen notları döner.
- Değişmez: `q` olmadan, boş ya da yalnızca boşluktan oluşan `q` ile gelen istek süresi dolmamış bütün notları döner.
- Değişmez: 30 günlük saklama süresi; süresi dolan not arama sonucunda da yer almaz.
- Eklenir: `notes` capability'sine arama gereksinimi ve senaryoları.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

- `Notları listeleme`: bugün `GET /notes?q=<ifade>` parametreyi yok sayıp bütün notları döner → bu işten sonra yalnızca metninde ifade geçen notları döner.
