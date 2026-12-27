## MODIFIED Requirements

### Requirement: Notları listeleme
Sistem, arama ifadesi ve etiket verilmediğinde süresi dolmamış bütün kayıtlı notları, sabit olanlar önce ve her grup kendi içinde en yenisi önce olacak şekilde listelemelidir (SHALL). Oluşturulmasının üzerinden 90 gün (90 × 24 saat) geçen notu kendiliğinden ve geri getirilemez biçimde silmelidir (SHALL); süresi dolan not, okuma ve silme isteklerinde hiç var olmayan not gibi cevaplanır. Okumak, sabitlemek ve paylaşmak süreyi uzatmaz.

#### Scenario: AC-notes-003 Oluşturulan notlar listelenir
- **GIVEN** kullanıcı sırayla iki not oluşturmuş
- **WHEN** `GET /notes` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `notes` alanındaki listede iki not da kendi `id` ve `text` değerleriyle yer alır
- **AND** listede ikinci oluşturulan not ilkinden önce gelir

#### Scenario: AC-notes-004 Hiç not yokken liste
- **GIVEN** kayıtlı hiç not yok
- **WHEN** kullanıcı `GET /notes` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `notes` alanı boş bir listedir
