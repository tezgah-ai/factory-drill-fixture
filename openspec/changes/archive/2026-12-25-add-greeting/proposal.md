# Selamlama endpoint'i

## Neden

Fabrikanın regression senaryosu (V9) için aynı intent, sıfırlanmış fixture repoda tekrar tekrar koşar. Bu iş o senaryonun referans intent'idir.

## Ne değişiyor

API'ye `GET /greeting` endpoint'i eklenir. `name` query parametresiyle gelen ad `Merhaba, <ad>!` mesajıyla selamlanır. `name` verilmezse ya da boşsa mesaj `Merhaba, dünya!` olur. 50 karakterden uzun ad 400 ile reddedilir.

## Kullanıcı

API'yi çağıran kullanıcı.

## Kapsam dışı

- Mevcut `notes` ve `health` endpoint'lerinin davranışı değişmez.
- Yeni dependency eklenmez; yalnızca standart kütüphane kullanılır.
- Ad üzerinde kırpma, boşluk düzeltme ya da büyük/küçük harf dönüşümü yapılmaz.
- Başka dilde selamlama desteklenmez.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

1. `factory-drill-fixture`

### Mevcut durum

- `GET /greeting` için route yoktur; route listesinde yalnızca `/health`, `/notes` ve `/notes/<id>` vardır: `factory-drill-fixture:services/api/src/app/server.py:36`
- Bu nedenle `GET /greeting?name=Ada` bugün 404 ve `{"error": "Bulunamadı"}` döner: `factory-drill-fixture:services/api/src/app/server.py:58`
- Query parametreleri `parse_qs` varsayılanıyla okunur; boş değerli `name=` handler'a hiç ulaşmaz, tekrarlanan parametrede ilk değer alınır: `factory-drill-fixture:services/api/src/app/server.py:56`
- Mevcut `notes` davranışı AC-notes-001 ve AC-notes-002 ile tanımlıdır.

### Değişecekler ve eklenecekler

- `GET /greeting` route'u ve handler'ı eklenir.
- Yeni `greeting` capability'si AC-greeting-001 – AC-greeting-005 senaryolarıyla eklenir.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

Yok
