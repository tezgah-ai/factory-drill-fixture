# Haftanın günü endpoint'i ekle

## Neden
Takvim yardımcılarının ikincisi: istemciler bir tarihin haftanın hangi günü olduğunu kendileri hesaplamasın. Ayrıca orchestrator'ın kendi App'iyle uçtan uca denemesidir.

## Ne değişiyor
API'ye `GET /calendar/weekday?date=YYYY-MM-DD` endpoint'i eklenir. Geçerli bir takvim tarihi için yanıt 200 ve `{"date": "<tarih>", "weekday": "<gün>"}` olur; `weekday` İngilizce küçük harfli gün adıdır (`monday` … `sunday`). `date` verilmezse, boşsa, biçimi `YYYY-MM-DD` değilse ya da takvimde olmayan bir tarihse yanıt 400 ve boş olmayan `error` alanı olan bir gövde olur.

## Kullanıcı
API'yi çağıran istemciler ve geliştiriciler.

## Kapsam dışı
- `GET /calendar/leap` ve diğer mevcut endpoint'lerin davranışında değişiklik.
- Gün adının başka dillerde döndürülmesi ya da `lang` parametresi.
- Zaman dilimi, saat içeren (ISO 8601 tam) ya da `YYYY-MM-DD` dışındaki tarih biçimleri.

## Kısıtlar
Yok

## Başarı kriterleri
Yok

## Etki analizi

### Etkilenen repolar ve sıra
1. `factory-drill-fixture`

### Mevcut durum
- Route'lar `ROUTES` listesinde tanımlı; yeni route buraya eklenir: `factory-drill-fixture:services/api/src/app/server.py:122`
- Handler'lar query'yi `{anahtar: ilk değer}` sözlüğü olarak alır: `factory-drill-fixture:services/api/src/app/server.py:152`
- `GET /calendar/weekday` için route yoktur; bugün bu istek 404 ve `{"error": "Bulunamadı"}` döner: `factory-drill-fixture:services/api/src/app/server.py:154`
- Mevcut `leap` handler'ı yıl doğrulamasında 400 + `{"error": ...}` kullanır ve değişmeyecektir: `factory-drill-fixture:services/api/src/app/server.py:109`
- `calendar` capability'si mevcut, AC-calendar-001..011 kullanılmış: `openspec/specs/calendar/spec.md`

### Değişecekler ve eklenecekler
- `server.py`'ye `weekday` handler'ı ve `GET /calendar/weekday` route'u eklenir.
- `calendar` capability'sine AC-calendar-012.. senaryoları, unit test ve acceptance test eklenir.
- `GET /calendar/weekday` bugün 404 dönerken 200/400 dönecek; 404 başarılı bir cevap olmadığı için bu bir davranış değişikliği sayılmaz, yine de not edilir.

### Etkilenen mevcut acceptance example'ler
Yok

### Protected rule'lar
Yok

## Davranış değişiklikleri
Yok
