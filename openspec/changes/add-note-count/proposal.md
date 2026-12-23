# Not sayısı endpoint'i ekle

## Neden
İstemciler kaç not olduğunu görmek için bütün notları tek tek okumak zorunda kalıyor.

## Ne değişiyor
API'ye `GET /notes/count` endpoint'i eklenir. Yanıt 200 ve yalnızca `{"count": <sayı>}` olur; sayı o an kayıtlı not adedidir. Hiç not yokken 0 döner; not eklenince artar, silinince azalır.

## Kullanıcı
API'yi çağıran istemciler ve geliştiriciler.

## Kapsam dışı
- Notları listeleme ya da filtreleme.
- Yanıtta `count` dışında başka alan döndürme.
- Mevcut `POST`, `GET`, `PUT` ve `DELETE /notes/{id}` davranışlarında değişiklik.

## Kısıtlar
Yok

## Başarı kriterleri
Yok

## Etki analizi

### Etkilenen repolar ve sıra
1. `factory-drill-fixture`

### Mevcut durum
- Route'lar `ROUTES` listesinde tanımlı; yeni route buraya eklenir: `factory-drill-fixture:services/api/src/app/server.py:60`
- `GET /notes/(\d+)` yalnızca rakamlı kimlikle eşleşir, bu yüzden `/notes/count` ile çakışmaz: `factory-drill-fixture:services/api/src/app/server.py:64`
- Notlar `NoteStore._notes` sözlüğünde tutulur; sayıyı vermek için bir metot yoktur: `factory-drill-fixture:services/api/src/app/notes.py:14`
- Silme notu sözlükten kaldırır, bu yüzden sayı doğal olarak azalır: `factory-drill-fixture:services/api/src/app/notes.py:39`
- Mevcut not senaryoları AC-notes-001..011'dir: `openspec/specs/notes/spec.md`

### Değişecekler ve eklenecekler
- `notes.py`'ye `NoteStore.count` eklenir (kilit altında not adedi).
- `server.py`'ye `count_notes` handler'ı ve `GET /notes/count` route'u eklenir.
- `notes` capability'sine yeni gereksinim (AC-notes-012..014), unit test ve acceptance test eklenir.

### Etkilenen mevcut acceptance example'ler
Yok

### Protected rule'lar
Yok

## Davranış değişiklikleri
Yok
