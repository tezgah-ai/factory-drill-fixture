# Selamlama endpoint'i

## Neden

Fabrikanın regression senaryosu (V9), aynı intent'i sıfırlanmış fixture repoda tekrar tekrar koşar. Bu intent, API'ye bir selamlama endpoint'i ekler.

## Ne değişiyor

API'ye `GET /greeting` endpoint'i eklenir. `name` query parametresi verilirse cevap kullanıcıyı adıyla selamlar, verilmezse `Merhaba, dünya!` döner. 50 karakterden uzun ad 400 ile reddedilir.

## Kullanıcı

API'yi çağıran istemci.

## Kapsam dışı

- Adın kırpılması (trim), büyük/küçük harf düzeltmesi ya da başka bir normalizasyon.
- Selamlama mesajının başka dillerde dönmesi.
- Selamlamaların kaydedilmesi.
- `notes` davranışında herhangi bir değişiklik.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture` (tek repo).

### Mevcut durum

- Route'lar `ROUTES` listesinde tanımlıdır ve `/greeting` için bir kayıt yoktur: `factory-drill-fixture:services/api/src/app/server.py:36`
- Eşleşen route olmadığı için `GET /greeting` bugün 404 ve `{"error": "Bulunamadı"}` döner: `factory-drill-fixture:services/api/src/app/server.py:58`
- Query parametreleri `parse_qs` ile okunur ve her parametrenin ilk değeri handler'a verilir; boş değerli parametre (`?name=`) handler'a ulaşmaz: `factory-drill-fixture:services/api/src/app/server.py:56`
- API yalnızca standart kütüphaneyi kullanır: `factory-drill-fixture:services/api/src/app/server.py:1`

### Değişecekler ve eklenecekler

- `GET /greeting` route'u ve handler'ı eklenir.
- `greeting` capability'si eklenir.
- Yeni dependency eklenmez.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

Yok
