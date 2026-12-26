## ADDED Requirements

### Requirement: Eski notların kendiliğinden silinmesi
Sistem, oluşturulmasının üzerinden 30 gün (30 × 24 saat) geçen notu kendiliğinden ve geri getirilemez biçimde silmelidir (SHALL). Silinen süresi dolmuş not, hiç var olmayan not gibi cevaplanmalıdır (SHALL).

#### Scenario: AC-notes-020 30 günü dolan not okunamaz
- **GIVEN** bir notun oluşturulmasının üzerinden tam 30 gün geçmiş
- **WHEN** kullanıcı o not için `GET /notes/{id}` isteği gönderir
- **THEN** cevabın status'ü `404` olur
- **AND** cevabın `error` alanı `Not bulunamadı` olur

#### Scenario: AC-notes-021 Süresi dolan not listede yer almaz
- **GIVEN** bir not 31 gün önce, bir başka not ise şimdi oluşturulmuş
- **WHEN** kullanıcı `GET /notes` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** 31 günlük not listede yer almaz
- **AND** yeni not listede aynı metinle yer alır

#### Scenario: AC-notes-022 Süresi dolan notu silme
- **GIVEN** bir notun oluşturulmasının üzerinden 31 gün geçmiş ve o zamandan beri not için hiç istek gelmemiş
- **WHEN** kullanıcı o not için `DELETE /notes/{id}` isteği gönderir
- **THEN** cevabın status'ü `404` olur
- **AND** cevabın `error` alanı `Not bulunamadı` olur

#### Scenario: AC-notes-023 Süresi dolmamış not korunur
- **GIVEN** bir notun oluşturulmasının üzerinden 30 günden 1 saniye az zaman geçmiş
- **WHEN** kullanıcı o not için `GET /notes/{id}` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `text` alanı notun metninin aynısıdır

#### Scenario: AC-notes-024 Okumak süreyi uzatmaz
- **GIVEN** bir not oluşturulmasından 29 gün sonra okunmuş
- **WHEN** kullanıcı oluşturulmasının üzerinden 30 gün geçince aynı not için `GET /notes/{id}` isteği gönderir
- **THEN** cevabın status'ü `404` olur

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
