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

### Requirement: Not silme
Sistem, var olan bir notu kimliğiyle kalıcı olarak silebilmelidir (SHALL). Silme geri alınamaz.

#### Scenario: AC-notes-003 Var olan notu silme
- **GIVEN** API çalışıyor ve kimliği bilinen bir not var
- **WHEN** kullanıcı `DELETE /notes/{id}` çağırır
- **THEN** yanıt status'ü 200 olur
- **AND** yanıt gövdesi `{"deleted": true}` olur

#### Scenario: AC-notes-004 Silinen not okunamaz
- **GIVEN** API çalışıyor ve bir not silinmiş
- **WHEN** kullanıcı silinen notun kimliğiyle `GET /notes/{id}` çağırır
- **THEN** yanıt status'ü 404 olur

### Requirement: Olmayan notu silme hatası
Sistem, olmayan ya da daha önce silinmiş bir notun silinmesi istendiğinde 404 ve mevcut hata biçimini (`error` alanı) döndürmelidir (SHALL).

#### Scenario: AC-notes-005 Olmayan not silme
- **GIVEN** API çalışıyor ve verilen kimlikte not yok
- **WHEN** kullanıcı `DELETE /notes/{id}` çağırır
- **THEN** yanıt status'ü 404 olur
- **AND** yanıt gövdesinde `error` alanı bulunur

#### Scenario: AC-notes-006 Aynı notu iki kez silme
- **GIVEN** API çalışıyor ve bir not başarıyla silinmiş
- **WHEN** kullanıcı aynı kimlikle `DELETE /notes/{id}` çağırır
- **THEN** yanıt status'ü 404 olur
- **AND** yanıt gövdesinde `error` alanı bulunur
