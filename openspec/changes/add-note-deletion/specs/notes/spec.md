## ADDED Requirements

### Requirement: Not silme
Sistem, var olan bir notu kimliğiyle kalıcı olarak silebilmelidir (SHALL).

#### Scenario: AC-notes-003 Var olan notu silme
- **GIVEN** API çalışıyor ve kimliği bilinen bir not var
- **WHEN** kullanıcı `DELETE /notes/{id}` ile o notu siler
- **THEN** yanıt status'ü 204'tür
- **AND** yanıtın gövdesi boştur

#### Scenario: AC-notes-004 Silinen not okunamaz
- **GIVEN** API çalışıyor ve bir not silinmiş
- **WHEN** kullanıcı `GET /notes/{id}` ile silinen notu okumak ister
- **THEN** yanıt status'ü 404'tür
- **AND** yanıt gövdesi `{"error": "Not bulunamadı"}` biçimindedir

### Requirement: Olmayan notu silme hatası
Sistem, olmayan ya da daha önce silinmiş bir not silinmek istendiğinde mevcut hata biçimiyle 404 dönmelidir (SHALL).

#### Scenario: AC-notes-005 Olmayan not
- **GIVEN** API çalışıyor ve verilen kimlikte not yoktur
- **WHEN** kullanıcı `DELETE /notes/{id}` çağırır
- **THEN** yanıt status'ü 404'tür
- **AND** yanıt gövdesi `{"error": "Not bulunamadı"}` biçimindedir

#### Scenario: AC-notes-006 Daha önce silinmiş not
- **GIVEN** API çalışıyor ve bir not `DELETE /notes/{id}` ile silinmiş
- **WHEN** kullanıcı aynı kimlikle `DELETE /notes/{id}` tekrar çağırır
- **THEN** yanıt status'ü 404'tür
- **AND** yanıt gövdesi `{"error": "Not bulunamadı"}` biçimindedir
