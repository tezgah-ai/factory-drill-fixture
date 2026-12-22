## ADDED Requirements

### Requirement: Not silme
Sistem, var olan bir notu `DELETE /notes/{id}` ile kalıcı olarak silmeli ve gövdesiz 204 ile yanıtlamalıdır (SHALL).

#### Scenario: AC-notes-003 Var olan notu silme
- **GIVEN** API çalışıyor ve metni olan bir not oluşturulmuş
- **WHEN** kullanıcı `DELETE /notes/{id}` ile bu notu siler
- **THEN** yanıt status'ü 204 olur
- **AND** yanıt gövdesi boştur

#### Scenario: AC-notes-004 Silinen not okunamaz
- **GIVEN** API çalışıyor ve bir not oluşturulup `DELETE /notes/{id}` ile silinmiş
- **WHEN** kullanıcı `GET /notes/{id}` ile aynı notu okumak ister
- **THEN** yanıt status'ü 404 olur
- **AND** yanıt gövdesi `error` alanı içeren mevcut hata biçimindedir

### Requirement: Olmayan notu silme hatası
Sistem, olmayan ya da daha önce silinmiş bir not silinmek istendiğinde 404 ve mevcut hata biçimiyle yanıt vermelidir (SHALL).

#### Scenario: AC-notes-005 Olmayan notu silme
- **GIVEN** API çalışıyor ve verilen kimlikle bir not yok
- **WHEN** kullanıcı `DELETE /notes/{id}` çağırır
- **THEN** yanıt status'ü 404 olur
- **AND** yanıt gövdesi `error` alanı içeren mevcut hata biçimindedir

#### Scenario: AC-notes-006 Daha önce silinmiş notu tekrar silme
- **GIVEN** API çalışıyor ve bir not oluşturulup `DELETE /notes/{id}` ile silinmiş
- **WHEN** kullanıcı aynı kimlikle `DELETE /notes/{id}` bir kez daha çağırır
- **THEN** yanıt status'ü 404 olur
- **AND** yanıt gövdesi `error` alanı içeren mevcut hata biçimindedir
