## MODIFIED Requirements

### Requirement: Adla selamlama
Sistem, `GET /greeting` isteğinde verilen `name` değerini içeren bir selamlama mesajı dönmelidir (SHALL).

#### Scenario: AC-greeting-001 Verilen adla selamlama
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `GET /greeting?name=Ada` çağrısını yapar
- **THEN** cevabın HTTP status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Selam, Ada!"}` olur
