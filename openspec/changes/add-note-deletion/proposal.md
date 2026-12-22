# Not silme endpoint'i ekle

## Neden
Yanlış girilen notlar şu an kaldırılamıyor.

## Ne değişiyor
API'ye `DELETE /notes/{id}` endpoint'i eklenir. Var olan bir not kalıcı olarak silinir ve 200 ve `{"deleted": true}` gövdesi döner; silinen not artık okunamaz. Olmayan ya da daha önce silinmiş bir not için mevcut hata biçimiyle 404 döner. Geri alma yoktur.

## Kullanıcı
API'yi çağıran istemciler ve geliştiriciler.

## Kapsam dışı
- Silinen notu geri alma (soft delete, çöp kutusu).
- Not güncelleme, notları listeleme ve toplu silme.
- Mevcut `POST /notes` ve `GET /notes/{id}` davranışlarında değişiklik.

## Kısıtlar
Yok

## Başarı kriterleri
Yok

## Etki analizi

### Etkilenen repolar ve sıra
1. `factory-drill-fixture`

### Mevcut durum
- Route'lar `ROUTES` listesinde tanımlı; yeni route buraya eklenir: `factory-drill-fixture:services/api/src/app/server.py:46`
- `do_DELETE` zaten `_dispatch("DELETE")` çağırır, ancak DELETE route'u yoktur: `factory-drill-fixture:services/api/src/app/server.py:85`
- Eşleşmeyen istekler 404 ve `{"error": "Bulunamadı"}` döner: `factory-drill-fixture:services/api/src/app/server.py:69`
- Olmayan not okuma 404 ve `{"error": "Not bulunamadı"}` döner (mevcut hata biçimi): `factory-drill-fixture:services/api/src/app/server.py:33`
- Yanıt her zaman JSON gövdesi yazar; `{"deleted": true}` gövdesi mevcut `_send` ile yazılabilir: `factory-drill-fixture:services/api/src/app/server.py:71`
- `NoteStore` bellekte `_notes` sözlüğü tutar, silme metodu yoktur: `factory-drill-fixture:services/api/src/app/notes.py:13`
- Mevcut not senaryoları AC-notes-001 ve AC-notes-002'dir: `openspec/specs/notes/spec.md`

### Değişecekler ve eklenecekler
- `notes.py`'ye `NoteStore.delete` eklenir.
- `server.py`'ye `delete_note` handler'ı ve `DELETE /notes/{id}` route'u eklenir.
- `notes` capability'sine yeni gereksinimler (AC-notes-003..006), unit test ve acceptance test eklenir.

### Etkilenen mevcut acceptance example'ler
Yok

### Protected rule'lar
Yok

## Davranış değişiklikleri
Yok
