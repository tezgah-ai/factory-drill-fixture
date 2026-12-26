# Not düzenleme

## Neden

Kullanıcı bugün yazdığı notu düzeltemiyor; tek yol notu silip yeniden oluşturmak. Bu durumda notun kimliği ve listedeki yeri değişiyor.

## Ne değişiyor

Var olan bir notun metni `PATCH /notes/{id}` isteğiyle değiştirilebilir. Yeni metin, not oluşturmadaki kurallara uyar. Notun kimliği, rengi, listedeki sırası ve silinme süresi aynı kalır.

## Kullanıcı

Not oluşturan ve yazdığı notu sonradan düzeltmek isteyen API kullanıcısı.

## Kapsam dışı

- Notun rengini değiştirmek, eklemek ya da kaldırmak.
- Düzenleme geçmişi, eski metne dönme ve "düzenlendi" zamanı.
- Düzenlemeyle notun 30 günlük süresini uzatmak.
- Aynı notu aynı anda düzenleyenler için çakışma uyarısı.
- Birden çok notu tek istekle düzenlemek.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture` (tek repo)

### Mevcut durum

- Notlar için oluşturma, tek not okuma, listeleme, tek not silme ve toplu silme route'ları var; düzenleme route'u yok: `factory-drill-fixture:services/api/src/app/server.py:79`
- HTTP handler'da yalnızca `GET`, `POST` ve `DELETE` metodları tanımlı; `PATCH` isteği bugün `501` hata cevabı alır: `factory-drill-fixture:services/api/src/app/server.py:115`
- Ayrıştırılamayan gövde route'tan önce `400` `Geçersiz JSON` cevabı alır: `factory-drill-fixture:services/api/src/app/server.py:96`
- Metin kırpma, boş metin ve 1000 karakter kuralları not oluşturmanın içinde: `factory-drill-fixture:services/api/src/app/notes.py:43`
- 30 günlük süre notun oluşturulma zamanından sayılır: `factory-drill-fixture:services/api/src/app/notes.py:91`
- Toplu silme bütün notları depo kilidi altında siler: `factory-drill-fixture:services/api/src/app/notes.py:82`

### Değişecekler ve eklenecekler

- `PATCH /notes/{id}` endpoint'i eklenir.
- Not deposuna metin güncelleme işlemi eklenir; metin kuralları oluşturma ile ortak kullanılır.
- Mevcut endpoint'lerin cevapları değişmez.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

Yok
