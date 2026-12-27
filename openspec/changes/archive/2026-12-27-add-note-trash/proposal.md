# Çöp kutusu

## Neden

Kullanıcı notlarını yanlışlıkla siliyor ve bugün silinen not geri getirilemiyor.

## Ne değişiyor

Silinen not kalıcı olarak yok olmak yerine çöp kutusuna taşınır. Kullanıcı çöp kutusunu `GET /trash` ile görür ve bir notu `POST /trash/{id}/restore` ile geri getirir. Tek not silme ve toplu silme aynı şekilde davranır.

## Kullanıcı

Not tutan ve yanlışlıkla sildiği notu geri almak isteyen kullanıcı.

## Kapsam dışı

- Çöp kutusundan kalıcı silme ve çöp kutusunu boşaltma.
- Birden çok notu tek istekle geri getirme.
- Çöp kutusunda arama ve etikete göre süzme.
- Süresi dolan notları çöp kutusuna alma; süre dolunca not bugünkü gibi kalıcı olarak silinir.
- Sunucu yeniden başlayınca notların ve çöp kutusunun korunması (depo bellektedir).

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture`

### Mevcut durum

- `DELETE /notes/{id}` notu depodan ve paylaşım linkiyle birlikte kalıcı olarak çıkarır: `factory-drill-fixture:services/api/src/app/notes.py:149`
- `DELETE /notes` bütün notları ve paylaşım linklerini kalıcı olarak siler: `factory-drill-fixture:services/api/src/app/notes.py:156`
- Oluşturulmasının üzerinden 90 gün geçen not kalıcı olarak silinir: `factory-drill-fixture:services/api/src/app/notes.py:200`
- Liste sırası deponun eklenme sırasına dayanır: `factory-drill-fixture:services/api/src/app/notes.py:100`
- `GET /notes/export` listedeki bütün notları dosya olarak verir: `factory-drill-fixture:services/api/src/app/server.py:63`
- Çöp kutusu ya da geri getirme endpoint'i yoktur: `factory-drill-fixture:services/api/src/app/server.py:142`

### Değişecekler ve eklenecekler

- Tek not silme ve toplu silme notu kalıcı olarak silmek yerine çöp kutusuna taşır; cevapları değişmez.
- `GET /trash` ve `POST /trash/{id}/restore` eklenir.
- Silinen notun paylaşım linki bugünkü gibi geçersiz olur ve geri getirmeyle canlanmaz.
- Çöp kutusundaki notlar listeye, aramaya ve indirilen dosyaya girmez.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

- `Bütün notları silme`: bugün notlar geri getirilemez biçimde silinir → bu işten sonra çöp kutusuna taşınır ve geri getirilebilir.
