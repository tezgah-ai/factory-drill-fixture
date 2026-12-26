# notes Specification

## Purpose
Kullanıcı kısa metin notları oluşturur ve oluşturduğu notu kimliğiyle geri okur. Fixture'ın başlangıç capability'sidir.

## Requirements

### Requirement: Not oluşturma ve okuma
Sistem, metni olan bir notu kaydetmeli ve kimliğiyle geri verebilmelidir (SHALL).

#### Scenario: AC-notes-001 Not oluşturma ve okuma
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı metni olan bir not oluşturur
- **THEN** not oluşturulur ve bir kimlik alır
- **AND** not bu kimlikle aynı metinle geri okunur

### Requirement: Boş not reddi
Sistem, metni boş olan bir notu kaydetmemelidir (SHALL).

#### Scenario: AC-notes-002 Boş metin
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı yalnızca boşluktan oluşan bir metinle not oluşturmak ister
- **THEN** istek hata ile reddedilir
- **AND** not oluşturulmaz

### Requirement: Notları listeleme
Sistem, kayıtlı bütün notları oluşturulma sırasıyla, en eskisi önce olacak şekilde listelemelidir (SHALL).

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
