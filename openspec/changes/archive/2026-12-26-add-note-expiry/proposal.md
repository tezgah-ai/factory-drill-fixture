# Eski notların kendiliğinden silinmesi

## Neden

Notlar birikiyor. Kullanıcı eski notları tek tek silmek zorunda kalmadan, eskilerin kendiliğinden silinmesini istiyor.

## Ne değişiyor

- Oluşturulmasının üzerinden 30 gün geçen not kendiliğinden ve geri getirilemez biçimde silinir.
- Süresi dolan not listede görünmez; okuma ve silme istekleri `404` ve `Not bulunamadı` döner.
- Süre notun oluşturulmasından sayılır; okumak süreyi uzatmaz.

## Kullanıcı

API ile not oluşturan ve okuyan kullanıcı.

## Kapsam dışı

- Not sayısına sınır ("yalnızca en yeni N not kalsın").
- Süreyi kullanıcıya ya da ortama göre ayarlamak; bir notu süreden muaf tutmak.
- Silinen notu geri alma, arşivleme ya da silinmeden önce uyarı.
- Cevaplara oluşturulma ya da son kullanma tarihi alanı eklemek.
- Notların kalıcı saklanması: notlar bugünkü gibi bellekte tutulur.
- Test amaçlı saat kontrolü ya da geçmiş tarihli not oluşturma yolu (preview dahil hiçbir environment'ta).

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture`: tek repo.

### Mevcut durum

- Bir not `id`, `text` ve verilmişse `color` tutar; oluşturulma zamanı kaydedilmez. `factory-drill-fixture:services/api/src/app/notes.py:41`
- Notlar bellekte tutulur. `factory-drill-fixture:services/api/src/app/notes.py:26`
- Bir not yalnızca `DELETE /notes/{id}` isteğiyle silinir. `factory-drill-fixture:services/api/src/app/notes.py:54`
- Bugün `GET /notes/{id}` notun yaşı ne olursa olsun `200` ve notu döner. `factory-drill-fixture:services/api/src/app/server.py:32`
- Bugün `GET /notes` yaşı ne olursa olsun bütün kayıtlı notları döner. `factory-drill-fixture:services/api/src/app/server.py:37`
- Bugün eski bir not için `DELETE /notes/{id}` `204` döner. `factory-drill-fixture:services/api/src/app/server.py:41`
- Acceptance test'ler uygulamaya yalnızca preview URL'i üzerinden erişir. `factory-drill-fixture:acceptance/conftest.py:42`
- Not oluşturma isteği yalnızca `text` ve `color` değerlerini kullanır; HTTP üzerinden geçmiş tarihli not oluşturulamaz. `factory-drill-fixture:services/api/src/app/server.py:27`

### Değişecekler ve eklenecekler

- Her notun oluşturulma zamanı saklanacak.
- Süresi dolan notlar depodan silinecek.
- 30 günü dolan bir not için bugünkü cevaplar değişecek: `GET /notes/{id}` `200` yerine `404`, `DELETE /notes/{id}` `204` yerine `404` dönecek; not `GET /notes` listesinden çıkacak.
- 30 günden yeni notların davranışı değişmeyecek.
- Süre dolunca olanlar acceptance test'le değil, saati ileri alan unit test'lerle doğrulanacak. Yeni acceptance example yazılmayacak: süresi dolmamış notun okunması bugün de çalışıyor ve `AC-notes-001` bunu kapsıyor.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

- `Notları listeleme`: bugün kayıtlı bütün notlar listelenir, okunur ve silinebilir → bu işten sonra oluşturulmasının üzerinden 30 gün geçen notlar silinir, listelenmez; okuma ve silme istekleri `404` döner.
