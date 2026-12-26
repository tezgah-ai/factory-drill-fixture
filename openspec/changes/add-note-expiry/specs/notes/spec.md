## ADDED Requirements

### Requirement: Eski notların kendiliğinden silinmesi
Sistem, oluşturulmasının üzerinden 30 gün (30 × 24 saat) geçen notu kendiliğinden ve geri getirilemez biçimde silmelidir (SHALL). Silinen süresi dolmuş not, hiç var olmayan not gibi cevaplanmalıdır (SHALL).

#### Scenario: AC-notes-023 Süresi dolmamış not korunur
- **GIVEN** kullanıcı az önce bir not oluşturmuş
- **WHEN** o not için `GET /notes/{id}` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `text` alanı notun metninin aynısıdır

## MODIFIED Requirements

### Requirement: Notları listeleme
Sistem, süresi dolmamış bütün kayıtlı notları oluşturulma sırasıyla, en eskisi önce olacak şekilde listelemelidir (SHALL).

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
