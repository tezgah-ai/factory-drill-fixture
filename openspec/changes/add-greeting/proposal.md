# Selamlama endpoint'i ekle

## Neden
Fabrikanın uçtan uca akışını küçük ve yeni bir capability ile denemek istiyoruz.

## Ne değişiyor
API'ye `GET /greeting?name=Ada` endpoint'i eklenir. Kullanıcıyı adıyla selamlayan bir mesaj döner; `name` verilmezse `Merhaba, dünya!` döner; 50 karakterden uzun `name` 400 ile reddedilir.

## Kullanıcı
API'yi çağıran istemciler ve geliştiriciler.

## Kapsam dışı
- `notes` capability'sinde ve mevcut endpoint'lerde (`/health`, `/notes`) değişiklik.
- Çok dilli selamlama, kimlik doğrulama ve `name` üzerinde karakter türü doğrulaması.
- Yeni dependency eklenmesi.

## Kısıtlar
Yok

## Başarı kriterleri
Yok

## Etki analizi

### Etkilenen repolar ve sıra
1. `factory-drill-fixture`

### Mevcut durum
- Route'lar `ROUTES` listesinde tanımlı; yeni endpoint buraya eklenir: `factory-drill-fixture:services/api/src/app/server.py:36`
- Query parametreleri handler'a `query` sözlüğü olarak (ilk değer) iletilir: `factory-drill-fixture:services/api/src/app/server.py:56`
- Yanıtlar `ensure_ascii=False` ile UTF-8 JSON yazılır, `ü` gibi karakterler korunur: `factory-drill-fixture:services/api/src/app/server.py:61`
- Hata yanıtları `{"error": ...}` biçimindedir: `factory-drill-fixture:services/api/src/app/server.py:28`
- `greeting` capability'si yok: `openspec/specs/notes/spec.md`

### Değişecekler ve eklenecekler
- `server.py`'ye `greeting` handler'ı ve `GET /greeting` route'u eklenir.
- Yeni capability: `greeting` (spec, unit test ve acceptance test).

### Etkilenen mevcut acceptance example'ler
Yok

### Protected rule'lar
Yok

## Davranış değişiklikleri
Yok
