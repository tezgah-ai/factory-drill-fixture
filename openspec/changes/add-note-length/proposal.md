# Notun karakter sayısı endpoint'i ekle

## Neden
İstemciler karakter sınırına yaklaşan notları işaretlemek istiyor; bunun için notun karakter sayısını sunucudan öğrenmeleri gerekiyor.

## Ne değişiyor
API'ye `GET /notes/{id}/length` endpoint'i eklenir. Not varsa yanıt 200 ve `{"length": <sayı>}` olur; sayı, notun saklanan metnindeki karakter sayısıdır (boşluklar dahil). Olmayan not için 404 ve mevcut `error` alanlı gövde döner.

## Kullanıcı
API'yi çağıran istemciler ve geliştiriciler.

## Kapsam dışı
- Notu değiştirme ya da karakter sayısını notla birlikte saklama.
- Karakter sınırı koyma veya sınır aşımını reddetme.
- Mevcut `/notes` endpoint'lerinde değişiklik.

## Kısıtlar
Yok

## Başarı kriterleri
Yok

## Etki analizi

### Etkilenen repolar ve sıra
1. `factory-drill-fixture`

### Mevcut durum
- Route'lar `ROUTES` listesinde tanımlıdır; yeni route buraya eklenir: `factory-drill-fixture:services/api/src/app/server.py:85`
- `GET /notes/(\d+)` satır sonuna kadar eşleşir (`$`), bu yüzden `/notes/{id}/length` ile çakışmaz; bugün bu yol eşleşmez ve 404 `{"error": "Bulunamadı"}` döner: `factory-drill-fixture:services/api/src/app/server.py:92`
- Eşleşmeyen yol için genel 404 yanıtı: `factory-drill-fixture:services/api/src/app/server.py:114`
- Olmayan not için mevcut 404 biçimi `error` alanıdır: `factory-drill-fixture:services/api/src/app/server.py:34`
- Benzer endpoint (`/words`) not yoksa 404, varsa notun `text` alanından hesaplanan değeri döndürür: `factory-drill-fixture:services/api/src/app/server.py:51`
- Not metni kaydedilirken `strip()` ile kırpılır; saklanan metin baştaki/sondaki boşluk içermez: `factory-drill-fixture:services/api/src/app/notes.py:22`
- Mevcut not senaryoları AC-notes-001..021'dir: `openspec/specs/notes/spec.md`

### Değişecekler ve eklenecekler
- `server.py`'ye `note_length` handler'ı ve `GET /notes/(\d+)/length` route'u eklenir; sayı saklanan metnin `len()` değeridir.
- `notes` capability'sine yeni gereksinim (AC-notes-022..026), unit test ve acceptance test eklenir.

### Etkilenen mevcut acceptance example'ler
Yok

### Protected rule'lar
Yok

## Davranış değişiklikleri
Yok
