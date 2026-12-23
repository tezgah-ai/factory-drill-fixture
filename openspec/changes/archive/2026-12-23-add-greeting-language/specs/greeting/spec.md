## ADDED Requirements

### Requirement: İngilizce selamlama
Sistem, `lang=en` verildiğinde kullanıcıyı İngilizce selamlamalıdır (SHALL).

#### Scenario: AC-greeting-010 İngilizce ad ile selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada&lang=en` çağırır
- **THEN** yanıt HTTP status'ü 200 olur
- **AND** yanıt gövdesi `{"message": "Hello, Ada!"}` olur

#### Scenario: AC-greeting-011 İngilizce, isim verilmedi
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?lang=en` çağırır
- **THEN** yanıt HTTP status'ü 200 olur
- **AND** yanıt gövdesi `{"message": "Hello, world!"}` olur

### Requirement: Türkçe varsayılan dil
Sistem, `lang` verilmediğinde ya da `lang=tr` olduğunda Türkçe selamlamalıdır (SHALL).

#### Scenario: AC-greeting-012 lang=tr
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada&lang=tr` çağırır
- **THEN** yanıt HTTP status'ü 200 olur
- **AND** yanıt gövdesi `{"message": "Merhaba, Ada!"}` olur

#### Scenario: AC-greeting-013 lang verilmedi
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada` çağırır
- **THEN** yanıt HTTP status'ü 200 olur
- **AND** yanıt gövdesi `{"message": "Merhaba, Ada!"}` olur

### Requirement: Desteklenmeyen dilin reddedilmesi
Sistem, `en` ve `tr` dışındaki bir `lang` değerini reddetmelidir (MUST).

#### Scenario: AC-greeting-014 lang=de
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada&lang=de` çağırır
- **THEN** yanıt HTTP status'ü 400 olur
- **AND** yanıt gövdesinde boş olmayan bir `error` alanı bulunur

### Requirement: Ad kuralları İngilizcede de geçerli
Sistem, ad kırpma ve 50 karakter sınırını `lang=en` için de uygulamalıdır (MUST).

#### Scenario: AC-greeting-015 İngilizce, name baş ve sonda boşluk içeriyor
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=%20Ada%20&lang=en` çağırır
- **THEN** yanıt HTTP status'ü 200 olur
- **AND** yanıt gövdesi `{"message": "Hello, Ada!"}` olur

#### Scenario: AC-greeting-016 İngilizce, name 51 karakter
- **GIVEN** API çalışıyor
- **WHEN** istemci 51 karakterlik bir `name` ve `lang=en` ile `GET /greeting` çağırır
- **THEN** yanıt HTTP status'ü 400 olur
- **AND** yanıt gövdesinde boş olmayan bir `error` alanı bulunur
