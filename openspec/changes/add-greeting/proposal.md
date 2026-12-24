# Selamlama endpoint'i ekle

## Neden

Fabrikanın regression senaryosu (V9): aynı intent, sıfırlanmış fixture repoda tekrar tekrar koşar. Bunun için API'ye basit bir selamlama endpoint'i gerekir.

## Ne değişiyor

API'ye `GET /greeting?name=<ad>` endpoint'i eklenir. Ad verilirse `Merhaba, <ad>!`, verilmezse `Merhaba, dünya!` mesajı döner. Ad 50 karakterden uzunsa 400 ve `error` alanı döner.

## Kullanıcı

API'yi çağıran istemci ya da geliştirici.

## Kapsam dışı

- Mevcut `notes` endpoint'lerinin ve davranışının değiştirilmesi.
- Yeni dependency eklenmesi (yalnızca standart kütüphane).
- Çoklu dil desteği ya da `name` içeriğinin normalize edilmesi (boşluk kırpma vb.).

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

1. `factory-drill-fixture`

### Mevcut durum

- `GET /greeting` için route yoktur; bugün 404 `{"error": "Bulunamadı"}` döner: `factory-drill-fixture:services/api/src/app/server.py:58`
- Route'lar `ROUTES` listesinde tanımlıdır ve handler imzası `handler(match, body, query)` biçimindedir: `factory-drill-fixture:services/api/src/app/server.py:36`
- Query parametreleri handler'a sözlük olarak geçer: `factory-drill-fixture:services/api/src/app/server.py:56`
- Hata cevapları `{"error": ...}` biçimindedir: `factory-drill-fixture:services/api/src/app/server.py:28`
- Mevcut capability yalnızca `notes`'tur; `greeting` capability'si yoktur: `openspec/specs/notes/spec.md`

### Değişecekler ve eklenecekler

- `services/api/src/app/server.py` içine `greeting` handler'ı ve `GET /greeting` route'u eklenir.
- Yeni `greeting` capability'si için spec ve acceptance example'ler eklenir (AC-greeting-001 … AC-greeting-004).
- Bugün 404 dönen `/greeting` yolu yeni endpoint olur; bu mevcut başarılı bir cevabı değiştirmez.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

Yok
