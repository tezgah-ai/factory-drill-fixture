# notes Specification

## Purpose
Kullanıcı kısa metin notları oluşturur ve oluşturduğu notu kimliğiyle geri okur. Fixture'ın başlangıç capability'sidir.

## Requirements

### Requirement: Not oluşturma ve okuma
Sistem, metni olan ve metni en çok 1000 karakter olan bir notu, `color` alanı geçersiz değilse, kaydetmeli ve kimliğiyle geri verebilmelidir (SHALL). Daha uzun metinli notu kaydetmemelidir (SHALL NOT). Uzunluk, baştaki ve sondaki boşluklar atıldıktan sonra karakter olarak sayılır.

#### Scenario: AC-notes-001 Not oluşturma ve okuma
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı metni olan bir not oluşturur
- **THEN** not oluşturulur ve bir kimlik alır
- **AND** not bu kimlikle aynı metinle geri okunur

#### Scenario: AC-notes-008 Tam 1000 karakterlik not
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı tam 1000 karakterlik bir metinle not oluşturur
- **THEN** cevabın status'ü `201` olur
- **AND** not kimliğiyle okunduğunda `text` alanı gönderilen 1000 karakterin aynısıdır

#### Scenario: AC-notes-009 1001 karakterlik not reddi
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı 1001 karakterlik bir metinle not oluşturmak ister
- **THEN** cevabın status'ü `400` olur
- **AND** cevabın `error` alanı `Not en fazla 1000 karakter olabilir` olur
- **AND** cevapta `id` alanı yoktur
- **AND** gönderilen metin `GET /notes` listesinde yer almaz

#### Scenario: AC-notes-010 Kenar boşlukları sınıra sayılmaz
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı başında ve sonunda boşluk bulunan, bu boşluklar dışında 1000 karakter olan bir metinle not oluşturur
- **THEN** cevabın status'ü `201` olur
- **AND** cevabın `text` alanı baştaki ve sondaki boşluklar olmadan 1000 karakterdir

#### Scenario: AC-notes-011 Sınır byte değil karakter sayar
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı 1000 adet `ş` harfinden oluşan bir metinle not oluşturur
- **THEN** cevabın status'ü `201` olur
- **AND** cevabın `text` alanı gönderilen metnin aynısıdır

### Requirement: Boş not reddi
Sistem, metni boş olan bir notu kaydetmemelidir (SHALL).

#### Scenario: AC-notes-002 Boş metin
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı yalnızca boşluktan oluşan bir metinle not oluşturmak ister
- **THEN** istek hata ile reddedilir
- **AND** not oluşturulmaz

### Requirement: Notları listeleme
Sistem, süresi dolmamış bütün kayıtlı notları oluşturulma sırasıyla, en eskisi önce olacak şekilde listelemelidir (SHALL). Oluşturulmasının üzerinden 30 gün (30 × 24 saat) geçen notu kendiliğinden ve geri getirilemez biçimde silmelidir (SHALL); süresi dolan not, okuma ve silme isteklerinde hiç var olmayan not gibi cevaplanır. Okumak süreyi uzatmaz.

#### Scenario: AC-notes-003 Oluşturulan notlar listelenir
- **GIVEN** kullanıcı sırayla iki not oluşturmuş
- **WHEN** `GET /notes` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `notes` alanındaki listede iki not da kendi `id` ve `text` değerleriyle yer alır
- **AND** listede ilk oluşturulan not ikinciden önce gelir

#### Scenario: AC-notes-004 Hiç not yokken liste
- **GIVEN** kayıtlı hiç not yok
- **WHEN** kullanıcı `GET /notes` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `notes` alanı boş bir listedir

### Requirement: Not silme
Sistem, kimliği verilen notu silmeli, diğer notları korumalı ve silinen notun kimliğini yeni bir nota vermemelidir (SHALL).

#### Scenario: AC-notes-005 Not silme
- **GIVEN** kullanıcı iki not oluşturmuş
- **WHEN** birincisi için `DELETE /notes/{id}` isteği gönderir
- **THEN** cevabın status'ü `204` olur
- **AND** cevabın gövdesi boştur
- **AND** silinen not için `GET /notes/{id}` isteği `404` döner
- **AND** silinen not `GET /notes` listesinde yer almaz
- **AND** ikinci not `GET /notes` listesinde aynı metinle yer alır

#### Scenario: AC-notes-006 Olmayan ya da silinmiş notu silme
- **GIVEN** verilen kimlikte bir not yok, çünkü hiç oluşturulmamış ya da daha önce silinmiş
- **WHEN** kullanıcı o kimlik için `DELETE /notes/{id}` isteği gönderir
- **THEN** cevabın status'ü `404` olur
- **AND** cevabın `error` alanı `Not bulunamadı` olur

#### Scenario: AC-notes-007 Silinen kimlik yeniden kullanılmaz
- **GIVEN** kullanıcı son oluşturduğu notu silmiş
- **WHEN** yeni bir not oluşturur
- **THEN** yeni notun `id` değeri silinen notun `id` değerinden farklı olur

### Requirement: Not rengi
Sistem, not oluştururken isteğe bağlı `color` alanında `yellow`, `blue`, `green` ya da `red` değerini büyük/küçük harf ayırmadan kabul etmeli, küçük harfle saklamalı ve notla birlikte döndürmelidir (SHALL). `color` verilmemiş ya da `null` ise not renksizdir. Başka bir değer taşıyan notu kaydetmemelidir (SHALL NOT).

#### Scenario: AC-notes-012 Renkli not oluşturma ve okuma
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `color` alanı `yellow` olan bir not oluşturur
- **THEN** cevabın status'ü `201` olur
- **AND** cevabın `color` alanı `yellow` olur
- **AND** not kimliğiyle okunduğunda `color` alanı `yellow` olur

#### Scenario: AC-notes-013 Listede renk
- **GIVEN** kullanıcı `color` alanı `blue` olan bir not oluşturmuş
- **WHEN** `GET /notes` isteği gönderir
- **THEN** listedeki o notun `color` alanı `blue` olur

#### Scenario: AC-notes-014 Geçerli renklerin tamamı
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `yellow`, `blue`, `green` ve `red` renkleriyle birer not oluşturur
- **THEN** dört isteğin de status'ü `201` olur
- **AND** her cevabın `color` alanı gönderilen renktir

#### Scenario: AC-notes-015 Büyük harfle yazılan renk
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `color` alanı `Green` olan bir not oluşturur
- **THEN** cevabın status'ü `201` olur
- **AND** cevabın `color` alanı `green` olur

#### Scenario: AC-notes-016 Renk verilmeden oluşturulan not
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `color` alanı olmadan bir not oluşturur
- **THEN** cevabın status'ü `201` olur
- **AND** cevapta `color` alanı yoktur
- **AND** not kimliğiyle okunduğunda cevapta `color` alanı yoktur

#### Scenario: AC-notes-017 `null` renk
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `color` alanı `null` olan bir not oluşturur
- **THEN** cevabın status'ü `201` olur
- **AND** cevapta `color` alanı yoktur

#### Scenario: AC-notes-018 Listede olmayan renk
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `color` alanı `purple` olan bir not oluşturmak ister
- **THEN** cevabın status'ü `400` olur
- **AND** cevabın `error` alanı `Renk yellow, blue, green ya da red olmalı` olur
- **AND** cevapta `id` alanı yoktur
- **AND** gönderilen metin `GET /notes` listesinde yer almaz

#### Scenario: AC-notes-019 Metin olmayan ya da boş renk
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `color` alanı `5`, `["red"]`, `""` ya da yalnızca boşluk olan not oluşturma istekleri gönderir
- **THEN** her isteğin status'ü `400` olur
- **AND** her cevabın `error` alanı `Renk yellow, blue, green ya da red olmalı` olur
