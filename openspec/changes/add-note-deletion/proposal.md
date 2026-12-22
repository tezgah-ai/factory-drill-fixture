# Not silme endpoint'i ekle

## Neden
Yanlış girilen notlar şu an kaldırılamıyor.

## Ne değişiyor
API'ye `DELETE /notes/{id}` endpoint'i eklenir. Var olan bir not kalıcı olarak silinir (geri alma yok) ve `204` gövdesiz döner. Olmayan ya da daha önce silinmiş not için `404` ve mevcut hata biçimi (`{"error": ...}`) döner. Silinen not `GET /notes/{id}` ile artık okunamaz.

## Kullanıcı
API'yi çağıran istemciler ve geliştiriciler.

## Kapsam dışı
- Silinen notun geri alınması, çöp kutusu ya da soft delete.
- Toplu silme, notu güncelleme ve not listeleme.
- Kimlik doğrulama ve yetkilendirme.

## Kısıtlar
Yok

## Başarı kriterleri
Yok

## Etki analizi

### Etkilenen repolar ve sıra
1. `factory-drill-fixture`

### Mevcut durum
- Route'lar `ROUTES` listesinde tanımlıdır; `DELETE /notes/{id}` route'u yoktur: `factory-drill-fixture:services/api/src/app/server.py:46`
- `do_DELETE` zaten `_dispatch("DELETE")` çağırır: `factory-drill-fixture:services/api/src/app/server.py:85`
- Olmayan not okunurken `404` ve `{"error": "Not bulunamadı"}` döner: `factory-drill-fixture:services/api/src/app/server.py:33`
- `_send` her yanıtı JSON gövdeyle yazar; gövdesiz `204` için ayrı ele alınmalıdır: `factory-drill-fixture:services/api/src/app/server.py:71`
- `NoteStore` bellekte tutulur ve silme metodu yoktur: `factory-drill-fixture:services/api/src/app/notes.py:12`
- `notes` capability'sinde silme senaryosu yoktur: `openspec/specs/notes/spec.md`

### Değişecekler ve eklenecekler
- `NoteStore`'a kilit altında çalışan `delete` metodu eklenir.
- `server.py`'ye `delete_note` handler'ı ve `DELETE /notes/{id}` route'u eklenir; `204` yanıtı gövdesiz yazılır.
- `notes` capability'sine yeni senaryolar eklenir (unit test ve acceptance test).

### Etkilenen mevcut acceptance example'ler
Yok

### Protected rule'lar
Yok

## Davranış değişiklikleri
Yok
