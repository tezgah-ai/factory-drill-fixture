## ADDED Requirements

### Requirement: Not güncelleme
Sistem, var olan bir notun metnini kimliğini değiştirmeden güncelleyebilmelidir (SHALL).

#### Scenario: AC-notes-007 Var olan notu güncelleme
- **GIVEN** API çalışıyor ve kimliği bilinen bir not var
- **WHEN** kullanıcı `PUT /notes/{id}` çağırır ve gövdede yeni bir `text` gönderir
- **THEN** yanıt status'ü 200 olur
- **AND** yanıt gövdesindeki `id` değeri notun mevcut kimliğiyle aynı olur
- **AND** yanıt gövdesindeki `text` değeri gönderilen yeni metin olur

#### Scenario: AC-notes-008 Güncel hâl okunur
- **GIVEN** API çalışıyor ve bir notun metni `PUT /notes/{id}` ile güncellenmiş
- **WHEN** kullanıcı aynı kimlikle `GET /notes/{id}` çağırır
- **THEN** yanıt status'ü 200 olur
- **AND** yanıt gövdesindeki `text` değeri güncellenen metin olur

### Requirement: Olmayan notu güncelleme hatası
Sistem, olmayan ya da silinmiş bir notun güncellenmesi istendiğinde 404 ve mevcut hata biçimini (`error` alanı) döndürmelidir (SHALL).

#### Scenario: AC-notes-009 Olmayan not güncelleme
- **GIVEN** API çalışıyor ve verilen kimlikte not yok
- **WHEN** kullanıcı geçerli bir `text` ile `PUT /notes/{id}` çağırır
- **THEN** yanıt status'ü 404 olur
- **AND** yanıt gövdesinde `error` alanı bulunur

### Requirement: Boş metinle güncelleme reddi
Sistem, not eklemedeki doğrulamayla aynı kuralla, boş ya da yalnızca boşluktan oluşan bir metinle güncellemeyi reddetmeli ve mevcut notu değiştirmemelidir (SHALL).

#### Scenario: AC-notes-010 Boş metinle güncelleme
- **GIVEN** API çalışıyor ve kimliği bilinen bir not var
- **WHEN** kullanıcı `PUT /notes/{id}` çağırır ve `text` değeri yalnızca boşluktan oluşur
- **THEN** yanıt status'ü 400 olur
- **AND** yanıt gövdesinde `error` alanı bulunur

#### Scenario: AC-notes-011 Reddedilen güncelleme notu değiştirmez
- **GIVEN** API çalışıyor ve kimliği bilinen bir not var
- **WHEN** kullanıcı boş metinle `PUT /notes/{id}` çağırır, ardından aynı kimlikle `GET /notes/{id}` çağırır
- **THEN** `GET` yanıtındaki `text` değeri notun önceki metni olur
