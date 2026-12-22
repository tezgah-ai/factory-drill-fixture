# Not silme

## Neden
Yanlış girilen notlar şu an kaldırılamıyor.

## Ne değişiyor
API'ye `DELETE /notes/{id}` endpoint'i eklenir. Var olan not kalıcı olarak silinir ve `204` döner (gövdesiz). Silinen not artık okunamaz. Olmayan ya da daha önce silinmiş not için mevcut hata biçimiyle `404` döner.

## Kullanıcı
API'yi çağıran istemciler ve geliştiriciler.

## Kapsam dışı
- Geri alınabilir (soft) silme, geri alma ya da çöp kutusu.
- Toplu silme ve not güncelleme.
- Kimlik doğrulama ve yetkilendirme.

## Kısıtlar
Yok

## Başarı kriterleri
Yok

## Etki analizi

### Etkilenen repolar ve sıra
1. `factory-drill-fixture`

### Mevcut durum
- Route'lar `ROUTES` listesinde tanımlı; yeni route buraya eklenir: `factory-drill-fixture:services/api/src/app/server.py:46`
- `DELETE` metodu zaten `_dispatch`'e yönlendiriliyor: `factory-drill-fixture:services/api/src/app/server.py:85`
- Olmayan not için mevcut hata biçimi `404` ve `{"error": "Not bulunamadı"}`: `factory-drill-fixture:services/api/src/app/server.py:33`
- Yanıtlar her zaman JSON gövdesiyle yazılıyor; gövdesiz `204` için `_send` uyarlanmalı: `factory-drill-fixture:services/api/src/app/server.py:71`
- Notlar bellekte `NoteStore._notes` sözlüğünde tutuluyor, silme metodu yok: `factory-drill-fixture:services/api/src/app/notes.py:12`
- Mevcut not senaryoları oluşturma ve boş metin ile sınırlı: `openspec/specs/notes/spec.md`

### Değişecekler ve eklenecekler
- `NoteStore`'a `delete` metodu eklenir.
- `server.py`'ye `delete_note` handler'ı ve `DELETE /notes/{id}` route'u eklenir; `204` yanıtı gövdesiz yazılır.
- `notes` capability'sine silme gereksinimleri, unit test ve acceptance test eklenir.

### Etkilenen mevcut acceptance example'ler
Yok

### Protected rule'lar
Yok

## Davranış değişiklikleri
Yok
