# Selamlama endpoint'i

## Neden

Fabrikanın regression senaryosu (V9) aynı intent'i sıfırlanmış fixture repoda tekrar tekrar koşar. Bu intent, API'ye küçük ve gözlenebilir bir davranış ekler.

## Ne değişiyor

API'ye `GET /greeting` endpoint'i eklenir. `name` query parametresiyle verilen adı selamlayan bir mesaj döner; ad verilmezse `Merhaba, dünya!` döner. 50 karakterden uzun ad 400 ile reddedilir.

## Kullanıcı

API'yi çağıran istemci.

## Kapsam dışı

- Başka dillerde selamlama ya da dil seçimi.
- Adın saklanması ya da kayıt altına alınması.
- `notes` davranışında herhangi bir değişiklik.
- Yeni dependency eklenmesi; yalnızca standart kütüphane kullanılır.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture` (tek repo).

### Mevcut durum

- Endpoint'ler `ROUTES` listesinde tanımlıdır; listede `/greeting` yoktur (`factory-drill-fixture:services/api/src/app/server.py:36`).
- `GET /greeting` bugün 404 ve `{"error": "Bulunamadı"}` döner (`factory-drill-fixture:services/api/src/app/server.py:58`).
- Query parametreleri handler'a `parse_qs` ile verilir: değeri boş parametre (`name=`) handler'a ulaşmaz, tekrarlanan parametrede ilk değer alınır (`factory-drill-fixture:services/api/src/app/server.py:56`).
- Cevaplar UTF-8 JSON olarak yazılır (`factory-drill-fixture:services/api/src/app/server.py:61`).

### Değişecekler ve eklenecekler

- `GET /greeting` için yeni bir handler ve `ROUTES` kaydı eklenir.
- Yeni `greeting` capability'si ve acceptance example'leri eklenir.
- Mevcut endpoint'lerin davranışı değişmez.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

Yok
