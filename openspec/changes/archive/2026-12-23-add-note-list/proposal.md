# Notları listeleme

## Neden

İstemciler notları göstermek için kimlikleri tek tek denemek zorunda kalıyor. Tüm notların tek istekte okunması bu ihtiyacı giderir.

## Ne değişiyor

`GET /notes` endpoint'i eklenir. Yanıt 200 status'ü ve `{"notes": [{"id": <sayı>, "text": "<metin>"}, ...]}` gövdesidir. Notlar artan `id` sırasıyla listelenir; silinen not listede görünmez; hiç not yoksa liste boştur.

## Kullanıcı

API istemcileri (notları gösteren uygulamalar).

## Kapsam dışı

- Sayfalama ve filtreleme.
- Mevcut `POST /notes`, `GET /notes/{id}`, `PUT`, `DELETE` ve `GET /notes/count` davranışlarının değiştirilmesi.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

1. `factory-drill-fixture` (tek repo).

### Mevcut durum

- `GET /notes` için route yok; yalnızca `POST /notes` var: factory-drill-fixture:services/api/src/app/server.py:67
- Mevcut `GET` route'ları `/notes/count` ve `/notes/{id}`: factory-drill-fixture:services/api/src/app/server.py:68
- Notlar `NoteStore._notes` sözlüğünde `id` anahtarıyla bellekte tutulur; listeleme metodu yok: factory-drill-fixture:services/api/src/app/notes.py:14
- `id` değerleri `itertools.count(1)` ile artan verilir, silme sözlükten çıkarır: factory-drill-fixture:services/api/src/app/notes.py:15
- Hata biçimi `error` alanıdır, not gövdesi `{id, text}`: AC-notes-001

### Değişecekler ve eklenecekler

- `NoteStore`'a notları artan `id` sırasıyla veren bir listeleme metodu eklenir.
- `server.py` `ROUTES` listesine `GET /notes` handler'ı eklenir.
- `acceptance/notes` altına AC-notes-015..017 için acceptance test ve trace kaydı, `services/api/tests` altına unit test eklenir.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

Yok
