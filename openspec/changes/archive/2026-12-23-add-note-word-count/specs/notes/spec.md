## ADDED Requirements

### Requirement: Not kelime sayısı
Sistem, `GET /notes/{id}/words` çağrısına, not varsa 200 status'ü ve yalnızca `words` alanında notun kelime adedini içeren bir gövde döndürmelidir (SHALL). Kelime, boşluk karakterleriyle ayrılmış boş olmayan parçadır; kelimeler arasındaki boşluk sayısı sonucu değiştirmemelidir (MUST).

#### Scenario: AC-notes-018 Kelime sayısı
- **GIVEN** API çalışıyor ve metni `bir iki üç` olan bir not var
- **WHEN** kullanıcı `GET /notes/{id}/words` çağırır
- **THEN** yanıt status'ü 200 olur
- **AND** yanıt gövdesi `{"words": 3}` olur

#### Scenario: AC-notes-019 Birden çok boşluk sayıyı değiştirmez
- **GIVEN** API çalışıyor ve metni `bir   iki` (kelimeler arasında üç boşluk) olan bir not var
- **WHEN** kullanıcı `GET /notes/{id}/words` çağırır
- **THEN** yanıt status'ü 200 olur
- **AND** yanıt gövdesi `{"words": 2}` olur

#### Scenario: AC-notes-020 Tek kelimelik not
- **GIVEN** API çalışıyor ve metni `merhaba` olan bir not var
- **WHEN** kullanıcı `GET /notes/{id}/words` çağırır
- **THEN** yanıt gövdesi `{"words": 1}` olur

### Requirement: Olmayan notun kelime sayısı hatası
Sistem, olmayan ya da silinmiş bir notun kelime sayısı istendiğinde 404 ve mevcut hata biçimini (`error` alanı) döndürmelidir (SHALL).

#### Scenario: AC-notes-021 Olmayan not
- **GIVEN** API çalışıyor ve verilen kimlikte not yok
- **WHEN** kullanıcı `GET /notes/{id}/words` çağırır
- **THEN** yanıt status'ü 404 olur
- **AND** yanıt gövdesinde `error` alanı bulunur
