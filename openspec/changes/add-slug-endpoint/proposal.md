# Metinden slug üretimi

## Neden
Not başlıklarından bağlantı üretilecek; istemcilerin URL'de kullanılabilir bir slug'a ihtiyacı var.

## Ne değişiyor
API'ye `GET /slug?text=<metin>` endpoint'i eklenir; başarılı yanıt 200 ve `{"slug": "<slug>"}` olur. Kurallar: harfler küçültülür; Türkçe harfler ASCII karşılığına çevrilir (`ç→c`, `ğ→g`, `ı→i`, `İ→i`, `ö→o`, `ş→s`, `ü→u`); harf ve rakam dışındaki her karakter dizisi tek bir `-` olur; baştaki ve sondaki `-` atılır. `text` verilmezse ya da slug boş çıkarsa yanıt 400 ve `error` alanı olan bir gövde olur.

## Kullanıcı
API'yi çağıran istemciler ve geliştiriciler.

## Kapsam dışı
- Mevcut endpoint'lerin (`/health`, `/greeting`, `/calc`, `/notes...`) davranışında değişiklik.
- Slug'ın saklanması, benzersizliğinin sağlanması ya da uzunluk sınırı.
- Türkçe dışındaki aksanlı harflerin (`é`, `ß` vb.) ASCII karşılığına çevrilmesi.

## Kısıtlar
Yok

## Başarı kriterleri
Yok

## Etki analizi

### Etkilenen repolar ve sıra
1. `factory-drill-fixture`

### Mevcut durum
- Route'lar `ROUTES` listesinde tanımlı; yeni route buraya eklenir: `factory-drill-fixture:services/api/src/app/server.py:85`
- `/slug` için route yoktur; bugün `GET /slug` 404 ve `{"error": "Bulunamadı"}` döner: `factory-drill-fixture:services/api/src/app/server.py:114`
- Query parametreleri handler'a `query` sözlüğü olarak gelir (ilk değer alınır): `factory-drill-fixture:services/api/src/app/server.py:112`
- Hata yanıtları `{"error": ...}` biçimindedir: `factory-drill-fixture:services/api/src/app/server.py:72`
- `slug` capability'si yoktur; mevcut capability'ler `greeting` ve `notes`'tur: `openspec/specs/greeting/spec.md`

### Değişecekler ve eklenecekler
- `server.py`'ye `slug` handler'ı ve `GET /slug` route'u eklenir; slug üretimi ayrı bir yardımcı fonksiyonla yapılır.
- Yeni `slug` capability'si (AC-slug-001..), unit test ve acceptance test eklenir.
- `GET /slug` bugün 404 dönerken 200/400 dönecek; 404 başarılı bir cevap olmadığı için bu bir davranış değişikliği sayılmaz, yine de not edilir.

### Etkilenen mevcut acceptance example'ler
Yok

### Protected rule'lar
Yok

## Davranış değişiklikleri
Yok
