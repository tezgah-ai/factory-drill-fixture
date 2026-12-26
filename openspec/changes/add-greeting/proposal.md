# Selamlama endpoint'i

## Neden

Fabrikanın regression senaryosu (V9) aynı intent'i sıfırlanmış fixture repoda tekrar tekrar koşar. Bu intent, o senaryonun referans işidir.

## Ne değişiyor

API'ye `GET /greeting` endpoint'i eklenir. Endpoint, `name` query parametresindeki adla bir selamlama mesajı döner. `name` yoksa `Merhaba, dünya!` döner. 50 karakterden uzun ad 400 ile reddedilir.

## Kullanıcı

API'yi çağıran ve adıyla selamlanmak isteyen kullanıcı.

## Kapsam dışı

- Ad üzerinde kırpma, büyük/küçük harf düzeltme ya da karakter doğrulaması yapılmaz; ad geldiği gibi kullanılır.
- Başka dilde selamlama ya da dil seçimi eklenmez.
- `notes` davranışı değiştirilmez.
- Yeni dependency eklenmez; yalnızca standart kütüphane kullanılır.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture` (tek repo)

### Mevcut durum

- `GET /greeting` için route yoktur; tanımlı route'lar `/health` ve `/notes` içindir: `factory-drill-fixture:services/api/src/app/server.py:36`
- Eşleşmeyen istek, dolayısıyla bugün `GET /greeting?name=Ada`, 404 ve `{"error": "Bulunamadı"}` döner: `factory-drill-fixture:services/api/src/app/server.py:58`
- Handler'lar query parametrelerini sözlük olarak alır; boş değerli parametre (`name=`) sözlüğe girmez: `factory-drill-fixture:services/api/src/app/server.py:56`
- Cevap gövdesi UTF-8 JSON'dır ve ASCII dışı karakterler kaçışsız yazılır: `factory-drill-fixture:services/api/src/app/server.py:61`
- `notes` capability'sinin davranışı `openspec/specs/notes/spec.md` dosyasında tanımlıdır.

### Değişecekler ve eklenecekler

- `GET /greeting` route'u ve handler'ı eklenir.
- Yeni `greeting` capability'si ve acceptance example'leri eklenir.
- Handler için unit test'ler eklenir.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

Yok
