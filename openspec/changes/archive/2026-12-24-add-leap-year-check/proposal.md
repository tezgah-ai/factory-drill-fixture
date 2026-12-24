# Artık yıl kontrolü endpoint'i ekle

## Neden
Takvim özellikleri için küçük bir yardımcı endpoint gerekiyor; istemciler artık yıl kuralını kendileri uygulamayacak.

## Ne değişiyor
API'ye `GET /calendar/leap?year=YYYY` endpoint'i eklenir. Geçerli yıl (1–9999 arası tam sayı) için yanıt 200 ve `{"year": <yıl>, "leap": <true|false>}` olur. Artık yıl kuralı Gregoryen'dir: 4'e bölünen yıl artıktır; ancak 100'e bölünen yıl, 400'e de bölünmüyorsa artık değildir. `year` verilmezse, tam sayı değilse ya da 1–9999 aralığı dışındaysa yanıt 400 ve `error` alanı olan bir gövde olur.

## Kullanıcı
API'yi çağıran istemciler ve geliştiriciler.

## Kapsam dışı
- Mevcut endpoint'lerin (`/health`, `/greeting`, `/calc`, `/notes...`) davranışında değişiklik.
- Tarih doğrulama, ay uzunluğu ya da başka takvim hesapları.
- 1–9999 dışındaki yıllar (negatif yıl, 0, proleptik takvim) için sonuç üretmek.

## Kısıtlar
Yok

## Başarı kriterleri
Yok

## Etki analizi

### Etkilenen repolar ve sıra
1. `factory-drill-fixture`

### Mevcut durum
- Route'lar `ROUTES` listesinde tanımlı; yeni route buraya eklenir: `factory-drill-fixture:services/api/src/app/server.py:105`
- Handler'lar query'yi `{anahtar: ilk değer}` sözlüğü olarak alır: `factory-drill-fixture:services/api/src/app/server.py:134`
- `GET /calendar/leap` için route yoktur; bugün bu istek 404 ve `{"error": "Bulunamadı"}` döner: `factory-drill-fixture:services/api/src/app/server.py:136`
- Hata yanıtları `{"error": ...}` biçimindedir: `factory-drill-fixture:services/api/src/app/server.py:76`
- `calendar` capability'si yoktur; mevcut capability'ler `calc`, `greeting` ve `notes`'tur: `openspec/specs/greeting/spec.md`

### Değişecekler ve eklenecekler
- `server.py`'ye `leap` handler'ı ve `GET /calendar/leap` route'u eklenir.
- Yeni `calendar` capability'si (AC-calendar-001..), unit test ve acceptance test eklenir.
- `GET /calendar/leap` bugün 404 dönerken 200/400 dönecek; 404 başarılı bir cevap olmadığı için bu bir davranış değişikliği sayılmaz, yine de not edilir.

### Etkilenen mevcut acceptance example'ler
Yok

### Protected rule'lar
Yok

## Davranış değişiklikleri
Yok
