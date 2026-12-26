## ADDED Requirements

### Requirement: Notlarda metin arama
Sistem, `GET /notes` isteğinde boş olmayan bir `q` değeri verildiğinde yalnızca metninde bu değer geçen notları listelemelidir (SHALL). Karşılaştırma büyük/küçük harf ayırmamalı, `i`, `İ`, `ı` ve `I` harflerini aynı saymalıdır (SHALL). `q` değerinin baştaki ve sondaki boşlukları atılmalıdır (SHALL).

#### Scenario: AC-notes-024 Metne göre arama
- **GIVEN** kullanıcı metni `Markete uğra` ve `Faturayı öde` olan iki not oluşturmuş
- **WHEN** `GET /notes?q=market` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** `notes` listesinde `Markete uğra` notu kendi `id` ve `text` değerleriyle yer alır
- **AND** `notes` listesinde `Faturayı öde` notu yer almaz

#### Scenario: AC-notes-025 Büyük/küçük harf ve Türkçe i harfleri
- **GIVEN** kullanıcı metni `İzmir BİLETİ al` ve `IŞIK faturası` olan iki not oluşturmuş
- **WHEN** `q=izmir bileti` ve `q=ışık` ile iki arama yapar
- **THEN** ilk aramanın listesinde `İzmir BİLETİ al` notu yer alır
- **AND** ikinci aramanın listesinde `IŞIK faturası` notu yer alır

#### Scenario: AC-notes-026 Eşleşen not yok
- **GIVEN** hiçbir notun metninde `zzz-yok` geçmiyor
- **WHEN** kullanıcı `GET /notes?q=zzz-yok` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `notes` alanı boş bir listedir

#### Scenario: AC-notes-027 Boş ya da yalnızca boşluk olan arama
- **GIVEN** kullanıcı iki not oluşturmuş
- **WHEN** `q` değeri boş olan ve yalnızca boşluk olan iki `GET /notes` isteği gönderir
- **THEN** her isteğin status'ü `200` olur
- **AND** her cevabın `notes` listesinde iki not da yer alır

#### Scenario: AC-notes-028 Aramanın kenar boşlukları sayılmaz
- **GIVEN** kullanıcı metni `Markete uğra` olan bir not oluşturmuş
- **WHEN** başında ve sonunda boşluk bulunan `market` değeriyle arama yapar
- **THEN** `notes` listesinde `Markete uğra` notu yer alır

#### Scenario: AC-notes-029 Arama sonucunun sırası
- **GIVEN** kullanıcı metninde `toplantı` geçen iki notu sırayla oluşturmuş
- **WHEN** `q=toplantı` ile arama yapar
- **THEN** listede ilk oluşturulan not ikinciden önce gelir

## MODIFIED Requirements

### Requirement: Notları listeleme
Sistem, notları oluşturulma sırasıyla, en eskisi önce olacak şekilde listelemelidir (SHALL). Boş olmayan bir `q` ile arama yapılmıyorsa liste kayıtlı bütün notları içermelidir (SHALL).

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
