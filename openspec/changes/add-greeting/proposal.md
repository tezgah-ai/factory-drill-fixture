# Selamlama endpoint'i ekle

## Neden

Fabrikanın regression senaryosu (V9): aynı intent, sıfırlanmış fixture repoda tekrar tekrar koşar. Bunun için API'de küçük ve deterministik bir selamlama endpoint'i gerekir.

## Ne değişiyor

API'ye `GET /greeting?name=<ad>` endpoint'i eklenir. `name` verilirse `{"message": "Merhaba, <ad>!"}`, verilmezse `{"message": "Merhaba, dünya!"}` döner. `name` 50 karakterden uzunsa 400 ve `error` alanı döner. Yeni capability: `greeting`.

## Kullanıcı

API'yi çağıran istemciler.

## Kapsam dışı

- `notes` capability'sinin davranışı değişmez.
- Yeni dependency eklenmez; yalnızca standart kütüphane kullanılır.
- `name` boş string (`name=`) ya da yalnızca boşluk olduğunda davranış tanımlanmaz.
- Dil seçimi, kimlik doğrulama ve `name` içeriğinin temizlenmesi (trim, kaçış) bu işin dışındadır.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

1. `factory-drill-fixture`

### Mevcut durum

- `GET /greeting` için route yoktur; bugün 404 `{"error": "Bulunamadı"}` döner: `factory-drill-fixture:services/api/src/app/server.py:58`
- Route'lar `ROUTES` listesinde tutulur; handler imzası `handler(match, body, query)`: `factory-drill-fixture:services/api/src/app/server.py:36`
- Query parametreleri handler'a `query` sözlüğü olarak (ilk değer) geçer: `factory-drill-fixture:services/api/src/app/server.py:56`
- Cevaplar `ensure_ascii=False` ile JSON'a çevrilir, Türkçe karakterler korunur: `factory-drill-fixture:services/api/src/app/server.py:61`
- `greeting` capability'si mevcut değildir; yalnızca `notes` vardır: `openspec/specs/notes/spec.md`

### Değişecekler ve eklenecekler

- `server.py`'ye `greeting` handler'ı ve `GET /greeting` route'u eklenir.
- Yeni `greeting` spec'i (AC-greeting-001..004) ve acceptance testleri eklenir.
- Mevcut hiçbir girdinin cevabı değişmez; `/greeting` yeni bir yoldur.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

Yok
