# Bütün notları tek dosya olarak indirme

## Neden

Kullanıcı bütün notlarını tek seferde bilgisayarına indirmek istiyor. Bugün notlar listelenebiliyor, ama dosya olarak indirilemiyor.

## Ne değişiyor

Yeni `GET /notes/export` isteği bütün notları `notlar.json` adlı tek bir dosya olarak indirir. Dosyanın içeriği not listesiyle aynı biçimdedir: `notes` ve `count`.

## Kullanıcı

Notlarının bir kopyasını kendi bilgisayarında saklamak isteyen kullanıcı.

## Kapsam dışı

- JSON dışındaki dosya biçimleri (düz metin, CSV, Markdown, zip).
- İndirilen dosyayı geri yükleme (import).
- Yalnızca seçilen, aranan ya da etiketli notları indirme.
- Paylaşım linklerini ve oluşturulma tarihini dosyaya ekleme.
- İndirme düğmesi ya da başka bir arayüz.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture` (tek repo).

### Mevcut durum

- `GET /notes` notları `notes` ve `count` alanlarıyla döndürür: `factory-drill-fixture:services/api/src/app/server.py:59`
- Liste, süresi dolmamış notları sabitler önce, her grup en yenisi önce verir: `factory-drill-fixture:services/api/src/app/notes.py:96`
- `GET /notes/export` için bir route yoktur: `factory-drill-fixture:services/api/src/app/server.py:134`
- Bu yüzden istek bugün `404` ve `Bulunamadı` hatası alır: `factory-drill-fixture:services/api/src/app/server.py:166`
- Cevaplara yalnızca `Content-Type` ve `Content-Length` header'ları eklenir: `factory-drill-fixture:services/api/src/app/server.py:174`
- Paylaşım anahtarları not sözlüğünün dışında tutulur: `factory-drill-fixture:services/api/src/app/notes.py:73`

### Değişecekler ve eklenecekler

- `GET /notes/export` endpoint'i eklenir.
- Server, bu cevaba dosya indirme header'ı (`Content-Disposition`) ekleyebilir hâle gelir.
- Mevcut endpoint'lerin cevapları değişmez.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

Yok
