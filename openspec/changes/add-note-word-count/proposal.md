# Notun kelime sayısı endpoint'i ekle

## Neden
İstemciler not uzunluğunu göstermek için metnin tamamını indirip kelimeleri kendileri sayıyor.

## Ne değişiyor
API'ye `GET /notes/{id}/words` endpoint'i eklenir. Not varsa yanıt 200 ve `{"words": <sayı>}` olur; kelime, boşluk karakterleriyle ayrılmış boş olmayan parçadır. Kelimeler arasındaki boşluk sayısı sonucu değiştirmez. Olmayan not için 404 döner.

## Kullanıcı
API'yi çağıran istemciler ve geliştiriciler.

## Kapsam dışı
- Notu değiştirme ya da kelime sayısını notla birlikte saklama.
- Noktalama, harf büyüklüğü ya da dile özgü kelime ayrımı kuralları.
- Mevcut `/notes` endpoint'lerinde değişiklik.

## Kısıtlar
Yok

## Başarı kriterleri
Yok

## Etki analizi

### Etkilenen repolar ve sıra
1. `factory-drill-fixture`

### Mevcut durum
- Route'lar `ROUTES` listesinde tanımlıdır; yeni route buraya eklenir: `factory-drill-fixture:services/api/src/app/server.py:68`
- `GET /notes/(\d+)` satır sonuna kadar eşleşir (`$`), bu yüzden `/notes/{id}/words` ile çakışmaz ve bugün bu yol eşleşmeyip 404 `{"error": "Bulunamadı"}` döner: `factory-drill-fixture:services/api/src/app/server.py:74`
- Eşleşmeyen yol için genel 404 yanıtı: `factory-drill-fixture:services/api/src/app/server.py:95`
- Olmayan not için mevcut 404 biçimi `error` alanıdır: `factory-drill-fixture:services/api/src/app/server.py:33`
- Not metni oluşturulurken `strip()` ile kırpılır ve boş olamaz; yani kayıtlı notta en az bir kelime vardır: `factory-drill-fixture:services/api/src/app/notes.py:19`
- `NoteStore.get` kilitsiz okur ve kelime sayma metodu yoktur: `factory-drill-fixture:services/api/src/app/notes.py:26`
- Mevcut not senaryoları AC-notes-001..017'dir: `openspec/specs/notes/spec.md`

### Değişecekler ve eklenecekler
- `server.py`'ye `word_count` handler'ı ve `GET /notes/(\d+)/words` route'u eklenir; metin `split()` ile bölünür.
- `notes` capability'sine yeni gereksinim (AC-notes-018..021), unit test ve acceptance test eklenir.

### Etkilenen mevcut acceptance example'ler
Yok

### Protected rule'lar
Yok

## Davranış değişiklikleri
Yok
