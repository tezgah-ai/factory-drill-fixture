# Not silme (`DELETE /notes/{id}`)

## Ne isteniyor
Yanlış girilen notların silinebilmesi. Issue'daki kararlar: silme kalıcıdır, başarıda `204` gövdesiz, olmayan/daha önce silinmiş not için `404` ve mevcut hata biçimi.

## Yazılan acceptance example'ler (`notes` capability)
- `AC-notes-003`: var olan not silinir, 204 ve boş gövde.
- `AC-notes-004`: silinen not `GET` ile okunamaz (404).
- `AC-notes-005`: hiç olmamış not silinmek istenince 404 ve `error` alanı.
- `AC-notes-006`: daha önce silinmiş not tekrar silinmek istenince 404 ve `error` alanı.

## Varsayımlar
- 404 hata mesajının metni sabitlenmedi; yalnızca `error` alanının varlığı doğrulanır (mevcut mesaj: `Not bulunamadı`).
- Silinen notun kimliği yeniden kullanılmaz (kimlikler sayaçla üretilir, mevcut davranış).
- Mevcut acceptance example'lerde değişiklik yoktur.
