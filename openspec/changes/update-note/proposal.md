# Not güncelleme endpoint'i ekle

## Neden
Yanlış yazılan bir notu düzeltmek için şu an notu silip yeniden eklemek gerekiyor.

## Ne değişiyor
API'ye `PUT /notes/{id}` endpoint'i eklenir. Var olan bir notun metni gövdedeki `text` alanıyla değiştirilir; yanıt 200 ve güncel not (`id`, `text`) olur, güncel hâl `GET /notes/{id}` ile okunur. Notun kimliği değişmez. Olmayan not için 404 ve mevcut `error` biçimi döner. Boş ya da yalnızca boşluktan oluşan metin, not eklemedeki doğrulamayla aynı kuralla 400 ile reddedilir.

## Kullanıcı
API'yi çağıran istemciler ve geliştiriciler.

## Kapsam dışı
- Not metni dışında başka alan ekleme ya da güncelleme.
- Kısmi güncelleme (PATCH), notları listeleme ve toplu güncelleme.
- Mevcut `POST /notes`, `GET /notes/{id}` ve `DELETE /notes/{id}` davranışlarında değişiklik.

## Kısıtlar
Yok

## Başarı kriterleri
Yok

## Etki analizi

### Etkilenen repolar ve sıra
1. `factory-drill-fixture`

### Mevcut durum
- Route'lar `ROUTES` listesinde tanımlı; yeni route buraya eklenir: `factory-drill-fixture:services/api/src/app/server.py:52`
- `Handler` yalnızca `do_GET`, `do_POST`, `do_DELETE` tanımlar; `do_PUT` yoktur: `factory-drill-fixture:services/api/src/app/server.py:86`
- Not oluşturma boş metni 400 ve `error` ile reddeder: `factory-drill-fixture:services/api/src/app/server.py:24`
- Boş metin doğrulaması `NoteStore.create` içindedir (`strip()` sonrası boşsa `EmptyNote`): `factory-drill-fixture:services/api/src/app/notes.py:19`
- Olmayan not 404 ve `{"error": "Not bulunamadı"}` döner (mevcut hata biçimi): `factory-drill-fixture:services/api/src/app/server.py:33`
- `NoteStore` güncelleme metodu içermez; not sözlüğü kilit altında değiştirilir: `factory-drill-fixture:services/api/src/app/notes.py:29`
- Mevcut not senaryoları AC-notes-001..006'dır: `openspec/specs/notes/spec.md`

### Değişecekler ve eklenecekler
- `notes.py`'ye `NoteStore.update` eklenir (create ile aynı doğrulama).
- `server.py`'ye `update_note` handler'ı, `PUT /notes/{id}` route'u ve `do_PUT` eklenir.
- `notes` capability'sine yeni gereksinimler (AC-notes-007..011), unit test ve acceptance test eklenir.

### Etkilenen mevcut acceptance example'ler
Yok

### Protected rule'lar
Yok

## Davranış değişiklikleri
Yok
