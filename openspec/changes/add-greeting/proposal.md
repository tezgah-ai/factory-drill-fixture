# Selamlama endpoint'i

## Neden

Fabrikanın regression senaryosu (V9), aynı intent'i sıfırlanmış fixture repoda tekrar tekrar koşar. Bu iş o senaryonun referans intent'idir.

## Ne değişiyor

API'ye `GET /greeting` endpoint'i eklenir. `name` query parametresi verilirse kullanıcı adıyla, verilmezse `Merhaba, dünya!` mesajıyla selamlanır. 50 karakterden uzun adlar 400 ile reddedilir.

## Kullanıcı

API'yi çağıran istemci ve regression senaryosunu koşan fabrika.

## Kapsam dışı

- `name` değerinde kırpma (trim), büyük/küçük harf düzeltme ya da karakter filtreleme.
- Başka dillerde selamlama.
- `notes` davranışında herhangi bir değişiklik.
- Yeni dependency eklenmesi.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture`: tek repo.

### Mevcut durum

- Endpoint'ler `ROUTES` listesinde tanımlıdır; `/greeting` için kayıt yoktur: `factory-drill-fixture:services/api/src/app/server.py:36`
- Bugün `GET /greeting` isteği 404 ve `{"error": "Bulunamadı"}` döner: `factory-drill-fixture:services/api/src/app/server.py:58`
- Handler'a query parametrelerinin her biri için ilk değer verilir: `factory-drill-fixture:services/api/src/app/server.py:56`
- `parse_qs` varsayılan ayarıyla çağrıldığı için boş değerli parametre (`?name=`) handler'a hiç ulaşmaz: `factory-drill-fixture:services/api/src/app/server.py:56`
- API yalnızca standart kütüphane kullanır: `factory-drill-fixture:services/api/src/app/server.py:1`

### Değişecekler ve eklenecekler

- `GET /greeting` endpoint'i eklenir.
- `greeting` capability'si eklenir.
- Mevcut endpoint'lerin davranışı değişmez.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

Yok
