# Selamlama endpoint'i ekle

## Neden

Fabrikanın regression senaryosu (V9): aynı intent, sıfırlanmış fixture repoda tekrar tekrar koşar. Bunun için API'de basit bir selamlama endpoint'i gerekir.

## Ne değişiyor

API'ye `GET /greeting?name=<ad>` endpoint'i eklenir. Ad verilirse `Merhaba, <ad>!`, verilmezse `Merhaba, dünya!` mesajı döner; 50 karakterden uzun ad 400 ile reddedilir.

## Kullanıcı

API'yi çağıran istemciler ve fabrikanın regression senaryosu.

## Kapsam dışı

- Mevcut `notes` capability'sinin davranışı değişmez.
- Yeni dependency eklenmez; yalnızca standart kütüphane kullanılır.
- Ad üzerinde boşluk kırpma, karakter temizleme ya da dil/yerelleştirme seçeneği yoktur.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

1. `factory-drill-fixture` (tek repo)

### Mevcut durum

- `GET /greeting` için route yoktur; bugün istek 404 `{"error": "Bulunamadı"}` döner: factory-drill-fixture:services/api/src/app/server.py:58
- Route'lar `ROUTES` listesine `(method, regex, handler)` olarak eklenir: factory-drill-fixture:services/api/src/app/server.py:36
- Handler query parametrelerini üçüncü argüman olarak alır: factory-drill-fixture:services/api/src/app/server.py:56
- Hata cevapları `{"error": ...}` gövdesiyle 400 döner: factory-drill-fixture:services/api/src/app/server.py:28
- Cevaplar `ensure_ascii=False` ile UTF-8 yazılır, Türkçe karakterler korunur: factory-drill-fixture:services/api/src/app/server.py:61
- `openspec/specs/greeting/` yoktur; capability yenidir: openspec/specs/notes/spec.md
- `notes` senaryoları AC-notes-001 ve AC-notes-002 bu change'den etkilenmez.

### Değişecekler ve eklenecekler

- `services/api/src/app/server.py`'ye `greeting` handler'ı ve `GET /greeting` route'u eklenir.
- Yeni `greeting` capability'si ve AC-greeting-001..005 senaryoları eklenir.
- `GET /greeting` bugün 404 dönüyor, artık 200/400 dönecek; bu yeni endpoint'tir, başarılı cevap veren hiçbir mevcut girdi değişmez.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

Yok
