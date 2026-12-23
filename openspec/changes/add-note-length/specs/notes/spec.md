## ADDED Requirements

### Requirement: Not karakter sayısı
Sistem, `GET /notes/{id}/length` çağrısına, not varsa 200 status'ü ve yalnızca `length` alanında notun saklanan metnindeki karakter adedini (boşluklar dahil) içeren bir gövde döndürmelidir (SHALL).

#### Scenario: AC-notes-022 Tek kelimelik notun karakter sayısı
- **GIVEN** API çalışıyor ve metni `merhaba` olan bir not var
- **WHEN** kullanıcı `GET /notes/{id}/length` çağırır
- **THEN** yanıt status'ü 200 olur
- **AND** yanıt gövdesi `{"length": 7}` olur

#### Scenario: AC-notes-023 Boşluklar karakter sayısına dahildir
- **GIVEN** API çalışıyor ve metni `bir iki` olan bir not var
- **WHEN** kullanıcı `GET /notes/{id}/length` çağırır
- **THEN** yanıt status'ü 200 olur
- **AND** yanıt gövdesi `{"length": 7}` olur

#### Scenario: AC-notes-024 ASCII dışı karakterler tek karakter sayılır
- **GIVEN** API çalışıyor ve metni `şeker` olan bir not var
- **WHEN** kullanıcı `GET /notes/{id}/length` çağırır
- **THEN** yanıt status'ü 200 olur
- **AND** yanıt gövdesi `{"length": 5}` olur

#### Scenario: AC-notes-025 Sayı saklanan metne göre hesaplanır
- **GIVEN** API çalışıyor ve metni baştaki ve sondaki boşluklarla `  merhaba  ` olarak gönderilerek bir not oluşturulmuş (not metni kırpılarak `merhaba` saklanır)
- **WHEN** kullanıcı `GET /notes/{id}/length` çağırır
- **THEN** yanıt status'ü 200 olur
- **AND** yanıt gövdesi `{"length": 7}` olur

### Requirement: Olmayan notun karakter sayısı hatası
Sistem, olmayan ya da silinmiş bir notun karakter sayısı istendiğinde 404 ve mevcut hata biçimini (`error` alanı) döndürmelidir (SHALL).

#### Scenario: AC-notes-026 Olmayan not
- **GIVEN** API çalışıyor ve verilen kimlikte not yok
- **WHEN** kullanıcı `GET /notes/{id}/length` çağırır
- **THEN** yanıt status'ü 404 olur
- **AND** yanıt gövdesinde `error` alanı bulunur
