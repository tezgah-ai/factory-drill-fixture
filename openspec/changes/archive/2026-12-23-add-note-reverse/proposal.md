# Notun ters metni endpoint'i ekle

## Neden
İstemci tarafındaki bir oyun özelliği, notun metnini ters çevrilmiş olarak almak istiyor.

## Ne değişiyor
API'ye `GET /notes/{id}/reverse` endpoint'i eklenir. Not varsa yanıt 200 ve `{"text": "<ters metin>"}` olur; metin karakter karakter ters çevrilir. Saklanan not değişmez. Olmayan not için 404 döner.

## Kullanıcı
API'yi çağıran istemciler ve geliştiriciler.

## Kapsam dışı
- Notu değiştirme ya da ters metni saklama.
- Kelime bazında ters çevirme, Unicode grapheme cluster (birleşik karakter) kuralları.
- Mevcut `/notes` endpoint'lerinde değişiklik.

## Kısıtlar
Yok

## Başarı kriterleri
Yok

## Etki analizi

### Etkilenen repolar ve sıra
1. `factory-drill-fixture`

### Mevcut durum
- Route'lar `ROUTES` listesinde tanımlıdır; yeni route buraya eklenir: `factory-drill-fixture:services/api/src/app/server.py:98`
- `GET /notes/(\d+)` satır sonuna kadar eşleşir (`$`), bu yüzden `/notes/{id}/reverse` ile çakışmaz; bu yol bugün hiçbir route ile eşleşmez ve 404 `{"error": "Bulunamadı"}` döner: `factory-drill-fixture:services/api/src/app/server.py:106`
- Eşleşmeyen yol için genel 404 yanıtı: `factory-drill-fixture:services/api/src/app/server.py:128`
- Olmayan not için mevcut 404 biçimi `error` alanıdır: `factory-drill-fixture:services/api/src/app/server.py:34`
- Not metni `strip()` ile kırpılarak saklanır ve boş olamaz: `factory-drill-fixture:services/api/src/app/notes.py:22`
- Benzer bir alt-yol endpoint'i örneği (`/words`): `factory-drill-fixture:services/api/src/app/server.py:51`
- Mevcut not senaryoları AC-notes-001..028'dir: `openspec/specs/notes/spec.md`

### Değişecekler ve eklenecekler
- `server.py`'ye `reverse_note` handler'ı ve `GET /notes/(\d+)/reverse` route'u eklenir; metin Python `[::-1]` ile (code point bazında) ters çevrilir, store'a yazılmaz.
- `notes` capability'sine yeni gereksinimler (AC-notes-029..033), unit test ve acceptance test eklenir.

### Etkilenen mevcut acceptance example'ler
Yok

### Protected rule'lar
Yok

## Davranış değişiklikleri
Yok
