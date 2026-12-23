## ADDED Requirements

### Requirement: Not sayısı
Sistem, `GET /notes/count` çağrısına 200 status'ü ve yalnızca `count` alanı içeren, kayıtlı not adedini veren bir gövde döndürmelidir (SHALL).

#### Scenario: AC-notes-012 Hiç not yokken sayı
- **GIVEN** API çalışıyor ve kayıtlı hiç not yok
- **WHEN** kullanıcı `GET /notes/count` çağırır
- **THEN** yanıt status'ü 200 olur
- **AND** yanıt gövdesi `{"count": 0}` olur

#### Scenario: AC-notes-013 Not eklenince sayı artar
- **GIVEN** API çalışıyor ve `GET /notes/count` yanıtındaki `count` değeri N
- **WHEN** kullanıcı metni olan bir not oluşturur ve ardından `GET /notes/count` çağırır
- **THEN** yanıt gövdesindeki `count` değeri N + 1 olur
- **AND** yanıt gövdesinde `count` dışında alan bulunmaz

#### Scenario: AC-notes-014 Not silinince sayı azalır
- **GIVEN** API çalışıyor ve en az bir not var; `GET /notes/count` yanıtındaki `count` değeri N
- **WHEN** kullanıcı bir notu `DELETE /notes/{id}` ile siler ve ardından `GET /notes/count` çağırır
- **THEN** yanıt gövdesindeki `count` değeri N - 1 olur
