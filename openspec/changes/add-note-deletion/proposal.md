# Not silme

## Neden
Yanlış girilen notlar şu an kaldırılamıyor.

## Ne değişiyor
API'ye `DELETE /notes/{id}` endpoint'i eklenir. Var olan not kalıcı olarak silinir (geri alma yok) ve 204 ile gövdesiz yanıt döner. Silinen not artık okunamaz. Olmayan ya da daha önce silinmiş not için 404 ve mevcut hata biçimi (`{"error": ...}`) döner.

## Kullanıcı
API'yi çağıran istemciler ve geliştiriciler.

## Kapsam dışı
- Silinen notu geri alma, çöp kutusu ya da yumuşak silme (soft delete).
- Notları toplu silme ve not güncelleme.
- Kimlik doğrulama ve yetkilendirme.
- `greeting` capability'sinde ve mevcut endpoint'lerde (`/health`, `POST /notes`, `GET /notes/{id}`) davranış değişikliği.

## Kısıtlar
Yok

## Başarı kriterleri
Yok

## Etki analizi

### Etkilenen repolar ve sıra
1. `factory-drill-fixture`

### Mevcut durum
- Route'lar `ROUTES` listesinde tanımlı; `DELETE` route'u yok: `factory-drill-fixture:services/api/src/app/server.py:46`
- `do_DELETE` zaten `_dispatch("DELETE")` çağırır, yeni route yeterlidir: `factory-drill-fixture:services/api/src/app/server.py:85`
- Olmayan not okunurken 404 ve `{"error": "Not bulunamadı"}` döner: `factory-drill-fixture:services/api/src/app/server.py:33`
- `_send` her zaman JSON gövde yazar; gövdesiz 204 için ayrı işlem gerekir: `factory-drill-fixture:services/api/src/app/server.py:71`
- Not deposu bellekte tutulur ve silme işlemi yoktur: `factory-drill-fixture:services/api/src/app/notes.py:26`
- `notes` capability'sinde AC-notes-001 ve AC-notes-002 kullanılmış, silme gereksinimi yok: `openspec/specs/notes/spec.md`

### Değişecekler ve eklenecekler
- `NoteStore`'a `delete` metodu eklenir.
- `server.py`'ye `delete_note` handler'ı ve `DELETE /notes/{id}` route'u eklenir; başarılı yanıt 204 ve gövdesizdir.
- `notes` capability'sine silme gereksinimleri (AC-notes-003..006), unit test ve acceptance test eklenir.

### Etkilenen mevcut acceptance example'ler
Yok

### Protected rule'lar
Yok

## Davranış değişiklikleri
Yok
