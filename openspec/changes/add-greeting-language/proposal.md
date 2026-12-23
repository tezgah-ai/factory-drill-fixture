# Selamlamada dil seçimi

## Neden

İngilizce arayüz eklenecek; selamlama endpoint'inin İngilizce cevap verebilmesi gerekiyor.

## Ne değişiyor

`GET /greeting` endpoint'i yeni `lang` sorgu parametresini kabul eder. `lang=en` İngilizce (`Hello, Ada!`, isimsizse `Hello, world!`), `lang=tr` ya da `lang` yokken bugünkü Türkçe cevap döner. Desteklenmeyen `lang` değeri 400 ve `error` alanıyla reddedilir. İsim kırpma ve 50 karakter sınırı iki dilde de geçerlidir.

## Kullanıcı

`/greeting` endpoint'ini çağıran istemciler ve yeni İngilizce arayüz.

## Kapsam dışı

- `en` ve `tr` dışında dil desteği eklemek.
- `lang` değerinde büyük/küçük harf duyarsızlığı ya da `Accept-Language` başlığı desteği.
- Boş `lang` (`lang=`) için özel davranış tanımlamak; desteklenmeyen değer kuralının dışında ayrıca ele alınmaz.
- Hata mesajlarının dile göre çevrilmesi.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

1. `factory-drill-fixture` (tek repo).

### Mevcut durum

- `greeting` handler'ı yalnızca `name` okur, `lang` sorgu parametresini hiç okumaz; cevap her zaman Türkçedir: `factory-drill-fixture:services/api/src/app/server.py:76`
- Bugün `lang=en` ile gelen istek `Merhaba, Ada!` döner (200); `lang` yok sayılır: `factory-drill-fixture:services/api/src/app/server.py:80`
- Bugün `lang=de` (ve herhangi bir değer) ile gelen istek de 200 ve Türkçe mesaj döner: `factory-drill-fixture:services/api/src/app/server.py:80`
- Ad kırpma ve 50 karakter sınırı mevcut: `factory-drill-fixture:services/api/src/app/server.py:77`
- Mevcut Türkçe senaryolar: AC-greeting-001, AC-greeting-002, AC-greeting-003, AC-greeting-004, AC-greeting-005, AC-greeting-006, AC-greeting-007, AC-greeting-008, AC-greeting-009 (`openspec/specs/greeting/spec.md`)

### Değişecekler ve eklenecekler

- `greeting` handler'ı `lang` okur ve doğrular; `en` için İngilizce mesaj üretir.
- Mevcut davranış değişir: bugün 200 ve Türkçe mesaj dönen `lang=de` gibi desteklenmeyen değerler artık 400 döner. `lang=en` bugün Türkçe dönerken artık İngilizce döner.
- `greeting` capability'sine AC-greeting-010 ... AC-greeting-016 senaryoları eklenir.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

Yok
