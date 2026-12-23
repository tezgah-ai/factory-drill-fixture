## ADDED Requirements

### Requirement: Notun ters metni
Sistem, `GET /notes/{id}/reverse` çağrısına, not varsa 200 status'ü ve yalnızca `text` alanında notun metnini karakter karakter ters çevrilmiş hâliyle içeren bir gövde döndürmelidir (SHALL).

#### Scenario: AC-notes-029 Metnin ters çevrilmesi
- **GIVEN** API çalışıyor ve metni `abc` olan bir not var
- **WHEN** kullanıcı `GET /notes/{id}/reverse` çağırır
- **THEN** yanıt status'ü 200 olur
- **AND** yanıt gövdesi `{"text": "cba"}` olur

#### Scenario: AC-notes-030 Birden çok kelime ve boşluk
- **GIVEN** API çalışıyor ve metni `bir iki` olan bir not var
- **WHEN** kullanıcı `GET /notes/{id}/reverse` çağırır
- **THEN** yanıt gövdesi `{"text": "iki rib"}` olur

#### Scenario: AC-notes-031 Tek karakterli not
- **GIVEN** API çalışıyor ve metni `a` olan bir not var
- **WHEN** kullanıcı `GET /notes/{id}/reverse` çağırır
- **THEN** yanıt gövdesi `{"text": "a"}` olur

### Requirement: Ters çevirme notu değiştirmez
Sistem, ters metin isteği sonrasında saklanan notun metnini değiştirmemelidir (MUST).

#### Scenario: AC-notes-032 Saklanan not aynı kalır
- **GIVEN** API çalışıyor ve metni `abc` olan bir not var
- **WHEN** kullanıcı `GET /notes/{id}/reverse` çağırır, ardından aynı kimlikle `GET /notes/{id}` çağırır
- **THEN** `GET /notes/{id}` yanıtındaki `text` değeri `abc` olur

### Requirement: Olmayan notun ters metni hatası
Sistem, olmayan ya da silinmiş bir notun ters metni istendiğinde 404 ve mevcut hata biçimini (`error` alanı) döndürmelidir (SHALL).

#### Scenario: AC-notes-033 Olmayan not
- **GIVEN** API çalışıyor ve verilen kimlikte not yok
- **WHEN** kullanıcı `GET /notes/{id}/reverse` çağırır
- **THEN** yanıt status'ü 404 olur
- **AND** yanıt gövdesinde `error` alanı bulunur
