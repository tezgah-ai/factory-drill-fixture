# Selamlama endpoint'i

## Neden

Fabrikanın regression senaryosu (V9), aynı intent'i sıfırlanmış fixture repoda tekrar tekrar koşar. Bu senaryo için küçük ve sonucu kesin bir davranış gerekiyor.

## Ne değişiyor

API'ye `GET /greeting` endpoint'i eklenir. `name` verilirse kullanıcı adıyla, verilmezse `Merhaba, dünya!` mesajıyla selamlanır. 50 karakterden uzun `name` reddedilir.

## Kullanıcı

API'yi çağıran istemci.

## Kapsam dışı

- `name` değerinde kırpma, büyük/küçük harf düzeltme ya da karakter filtreleme yapılmaz.
- Türkçe dışında dil desteği eklenmez.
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

- Route'lar `ROUTES` listesinde tanımlı ve `/greeting` bunların arasında yok: `factory-drill-fixture:services/api/src/app/server.py:36`
- Bugün `GET /greeting` isteği 404 ve `{"error": "Bulunamadı"}` döner: `factory-drill-fixture:services/api/src/app/server.py:58`
- Handler'a query parametreleri sözlük olarak verilir; bir parametrenin ilk değeri alınır: `factory-drill-fixture:services/api/src/app/server.py:56`
- `parse_qs` varsayılan ayarıyla boş değerli parametreyi atar, bu yüzden `?name=` handler'a `name` verilmemiş gibi ulaşır: `factory-drill-fixture:services/api/src/app/server.py:56`

### Değişecekler ve eklenecekler

- `services/api/src/app/server.py` dosyasına `GET /greeting` handler'ı ve route'u eklenir.
- `greeting` adlı yeni capability eklenir.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

Yok
