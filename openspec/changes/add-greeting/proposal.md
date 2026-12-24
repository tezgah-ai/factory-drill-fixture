# Selamlama endpoint'i ekle

## Neden

Fabrikanın regression senaryosu (V9): aynı intent, sıfırlanmış fixture repoda tekrar tekrar koşar. Bunun için API'de basit ve deterministik bir selamlama endpoint'i gerekir.

## Ne değişiyor

API'ye `GET /greeting` endpoint'i eklenir. `name` sorgu parametresi verilirse kullanıcı adıyla (`Merhaba, <name>!`), verilmezse `Merhaba, dünya!` mesajıyla selamlanır. 50 karakterden uzun ad reddedilir.

## Kullanıcı

API'yi çağıran istemci geliştiricileri.

## Kapsam dışı

- Mevcut `notes` capability'sinin ve `/health` endpoint'inin davranışı.
- Ad üzerinde boşluk kırpma, karakter filtreleme gibi başka doğrulamalar.
- Çok dillilik; mesaj yalnızca Türkçedir.
- Yeni dependency eklenmesi.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

1. `factory-drill-fixture` (tek repo).

### Mevcut durum

- `GET /greeting` bugün 404 `{"error": "Bulunamadı"}` döner; route yoktur: factory-drill-fixture:services/api/src/app/server.py:36-40 (ROUTES), :58 (404 yanıtı).
- Yeni endpoint ROUTES listesine eklenerek tanımlanır; handler imzası `handler(match, body, query)`: factory-drill-fixture:services/api/src/app/server.py:4.
- Sorgu parametreleri `parse_qs` ile ilk değer alınarak `query` sözlüğüne verilir: factory-drill-fixture:services/api/src/app/server.py:56.
- Hata yanıtları `{"error": ...}` biçimindedir: factory-drill-fixture:services/api/src/app/server.py:28.
- `greeting` capability'si yoktur; mevcut tek capability `notes`: openspec/specs/notes/spec.md (AC-notes-001, AC-notes-002).

### Değişecekler ve eklenecekler

- Eklenir: `greeting` capability'si (`AC-greeting-001` … `AC-greeting-004`).
- Eklenir: `GET /greeting` route'u ve handler'ı (yalnızca standart kütüphane).
- Eklenir: greeting için unit test'ler ve acceptance test'leri.
- Mevcut hiçbir girdinin bugünkü cevabı değişmez; `/greeting` dışındaki yollar aynı yanıtı verir.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

Yok
