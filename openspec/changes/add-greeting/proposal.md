# Selamlama endpoint'i

## Neden

Fabrikanın regression senaryosu (V9), aynı intent'i sıfırlanmış fixture repoda tekrar tekrar koşar. Bu iş o referans intent'tir.

## Ne değişiyor

API'ye `GET /greeting` endpoint'i eklenir. Endpoint, `name` query parametresindeki adla kullanıcıyı selamlayan bir mesaj döner. Ad verilmezse `dünya` selamlanır, 50 karakterden uzun ad reddedilir.

## Kullanıcı

API'yi çağıran istemci.

## Kapsam dışı

- Ad üzerinde kırpma, büyük/küçük harf düzeltme ya da karakter filtreleme.
- Farklı dillerde selamlama.
- Mevcut `notes` davranışında değişiklik.
- Yeni dependency eklemek.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture` (tek repo)

### Mevcut durum

- Endpoint'ler `ROUTES` listesinde tanımlıdır; listede yalnızca `/health` ve `/notes` yolları vardır: `factory-drill-fixture:services/api/src/app/server.py:36`
- Bugün `GET /greeting` isteği 404 ve `{"error": "Bulunamadı"}` döner: `factory-drill-fixture:services/api/src/app/server.py:58`
- Query parametreleri handler'a sözlük olarak verilir; bir parametre tekrarlanırsa ilk değeri alınır: `factory-drill-fixture:services/api/src/app/server.py:56`
- Boş değerli parametre (`?name=`) `parse_qs` varsayılanı gereği sözlüğe girmez: `factory-drill-fixture:services/api/src/app/server.py:56`
- API yalnızca standart kütüphaneyi kullanır ve dependency listesi boştur: `factory-drill-fixture:services/api/pyproject.toml:7`

### Değişecekler ve eklenecekler

- `GET /greeting` için yeni bir handler ve `ROUTES` kaydı eklenir.
- Yeni `greeting` capability'si tanımlanır.
- Mevcut endpoint'lerin davranışı değişmez.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

Yok
