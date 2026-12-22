## ADDED Requirements

### Requirement: Not silme
Sistem, var olan bir notu kalıcı olarak silebilmelidir (SHALL); silinen not geri alınamaz ve artık okunamaz.

#### Scenario: AC-notes-003 Var olan notu silme
- **GIVEN** API çalışıyor ve bir not oluşturulmuş
- **WHEN** kullanıcı `DELETE /notes/{id}` ile bu notu siler
- **THEN** yanıt status'ü 204 olur
- **AND** yanıt gövdesi boştur

#### Scenario: AC-notes-004 Silinen not okunamaz
- **GIVEN** API çalışıyor ve bir not oluşturulup silinmiş
- **WHEN** kullanıcı `GET /notes/{id}` ile aynı notu okumak ister
- **THEN** yanıt status'ü 404 olur

### Requirement: Olmayan notu silme hatası
Sistem, olmayan ya da daha önce silinmiş bir not silinmek istendiğinde 404 ve mevcut hata biçimiyle yanıt vermelidir (SHALL).

#### Scenario: AC-notes-005 Olmayan notu silme
- **GIVEN** API çalışıyor ve verilen kimlikte hiç not oluşturulmamış
- **WHEN** kullanıcı `DELETE /notes/{id}` çağırır
- **THEN** yanıt status'ü 404 olur
- **AND** yanıt gövdesi `error` alanı taşıyan bir JSON nesnesidir

#### Scenario: AC-notes-006 Daha önce silinmiş notu tekrar silme
- **GIVEN** API çalışıyor ve bir not oluşturulup silinmiş
- **WHEN** kullanıcı aynı not için `DELETE /notes/{id}` çağırır
- **THEN** yanıt status'ü 404 olur
- **AND** yanıt gövdesi `error` alanı taşıyan bir JSON nesnesidir
