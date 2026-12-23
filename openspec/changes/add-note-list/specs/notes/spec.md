## ADDED Requirements

### Requirement: Notları listeleme
Sistem, `GET /notes` çağrısına 200 status'ü ve `notes` alanında kayıtlı bütün notları `{"id", "text"}` biçiminde, artan `id` sırasıyla içeren bir gövde döndürmelidir (SHALL). Silinen notlar listede yer almamalıdır (MUST).

#### Scenario: AC-notes-015 Hiç not yokken liste
- **GIVEN** API çalışıyor ve kayıtlı hiç not yok
- **WHEN** kullanıcı `GET /notes` çağırır
- **THEN** yanıt status'ü 200 olur
- **AND** yanıt gövdesi `{"notes": []}` olur

#### Scenario: AC-notes-016 Notlar artan id sırasıyla listelenir
- **GIVEN** API çalışıyor ve sırasıyla iki not oluşturulmuş
- **WHEN** kullanıcı `GET /notes` çağırır
- **THEN** yanıt status'ü 200 olur
- **AND** `notes` listesinde her iki not `id` ve `text` alanlarıyla bulunur ve önce oluşturulan not önce gelir

#### Scenario: AC-notes-017 Silinen not listede görünmez
- **GIVEN** API çalışıyor ve iki not oluşturulmuş, biri `DELETE /notes/{id}` ile silinmiş
- **WHEN** kullanıcı `GET /notes` çağırır
- **THEN** `notes` listesinde silinen notun `id` değeri bulunmaz
- **AND** `notes` listesinde silinmeyen not bulunur
