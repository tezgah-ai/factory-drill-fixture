# Selamlama endpoint'i ekle

## Neden

Fabrikanın regression senaryosu (V9): aynı intent, sıfırlanmış fixture repoda tekrar tekrar koşar. Bunun için API'de küçük, deterministik bir selamlama endpoint'i gerekir.

## Ne değişiyor

API'ye `GET /greeting` endpoint'i eklenir. `name` sorgu parametresi verilirse `Merhaba, <name>!`, verilmezse `Merhaba, dünya!` mesajı döner. `name` 50 karakterden uzunsa 400 ve `error` alanı döner.

## Kullanıcı

API tüketicisi: kendisini adıyla selamlayan bir mesaj almak isteyen istemci.

## Kapsam dışı

- Mevcut `notes` capability'sinin davranışı değiştirilmez.
- Yeni dependency eklenmez; yalnızca standart kütüphane kullanılır.
- Çok dilli selamlama, kimlik doğrulama ve selamlamanın kalıcı saklanması yapılmaz.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

1. `factory-drill-fixture` (tek repo)

### Mevcut durum

- `GET /greeting` bugün tanımlı bir route'a sahip değildir; istek 404 `{"error": "Bulunamadı"}` döner: `factory-drill-fixture:services/api/src/app/server.py:58`
- Route'lar `ROUTES` listesinde tutulur; yeni endpoint buraya eklenir: `factory-drill-fixture:services/api/src/app/server.py:36`
- Handler'a sorgu parametreleri `query` sözlüğü olarak (ilk değer) geçer: `factory-drill-fixture:services/api/src/app/server.py:56`
- Hata cevapları `{"error": ...}` biçimindedir: `factory-drill-fixture:services/api/src/app/server.py:28`
- Mevcut tek capability `notes`'tur: `openspec/specs/notes/spec.md`; `greeting` capability'si yoktur.

### Değişecekler ve eklenecekler

- Eklenecek: `greeting` handler'ı ve `GET /greeting` route'u (`services/api/src/app/server.py`).
- Eklenecek: `greeting` capability'si için acceptance example'ler (`AC-greeting-001`..`AC-greeting-006`) ve unit test'ler.
- Mevcut hiçbir girdinin bugünkü cevabı değişmez; yalnızca daha önce 404 dönen `/greeting` yeni cevap verir (daha önce hiçbir başarılı cevap yoktu).

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

Yok
