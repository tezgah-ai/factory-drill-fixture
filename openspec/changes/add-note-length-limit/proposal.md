# Not uzunluğu sınırı

## Neden

Çok uzun notlar geliyor; not metnine bir üst sınır konması isteniyor.

## Ne değişiyor

Not metni en çok 1000 karakter olabilir. Daha uzun metinle not oluşturma isteği `400` ve hata mesajıyla reddedilir, not kaydedilmez. Uzunluk, baştaki ve sondaki boşluklar atıldıktan sonra sayılır.

## Kullanıcı

API ile not oluşturan kullanıcı.

## Kapsam dışı

- HTTP istek gövdesinin byte cinsinden boyutunu sınırlamak.
- Uzun metni kırparak kaydetmek.
- Daha önce kaydedilmiş notları değiştirmek ya da silmek.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture`

### Mevcut durum

- Not oluştururken yalnızca metnin string olduğu ve boş olmadığı kontrol ediliyor, uzunluk sınırı yok: `factory-drill-fixture:services/api/src/app/notes.py:19`
- Bu yüzden 1000 karakterden uzun bir metin bugün `201` ile kaydediliyor: `factory-drill-fixture:services/api/src/app/server.py:26`
- Metin, baştaki ve sondaki boşluklar atılarak saklanıyor: `factory-drill-fixture:services/api/src/app/notes.py:22`
- Boş metin `400` ve `error` alanıyla reddediliyor: `factory-drill-fixture:services/api/src/app/server.py:28`
- Notlar yalnızca bellekte tutuluyor: `factory-drill-fixture:services/api/src/app/notes.py:14`

### Değişecekler ve eklenecekler

- Değişir: boşlukları atıldıktan sonra 1000 karakterden uzun olan metin bugün `201` alırken bu işten sonra `400` alacak.
- Eklenir: sınır ve sınır değerleri için `AC-notes-003`, `AC-notes-004`, `AC-notes-005` ve `AC-notes-006`.
- Değişmez: 1000 karaktere kadar olan notların oluşturulması, okunması ve boş metnin reddi.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

- Not oluşturma ve okuma: bugün metni olan her not uzunluğuna bakılmadan kaydediliyor → bu işten sonra yalnızca en çok 1000 karakterlik not kaydedilecek, daha uzunu `400` alacak.
