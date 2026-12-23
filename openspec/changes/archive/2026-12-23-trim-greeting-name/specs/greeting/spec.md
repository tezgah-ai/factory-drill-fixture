## ADDED Requirements

### Requirement: Ad boşluklarının kırpılması
Sistem, `name` değerinin başındaki ve sonundaki boşlukları kırparak selamlamalıdır (SHALL).

#### Scenario: AC-greeting-006 name baş ve sonda boşluk içeriyor
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=%20Ada%20` çağırır
- **THEN** yanıt HTTP status'ü 200 olur
- **AND** yanıt gövdesi `{"message": "Merhaba, Ada!"}` olur

#### Scenario: AC-greeting-007 name yalnızca boşluktan oluşuyor
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=%20%20%20` çağırır
- **THEN** yanıt HTTP status'ü 200 olur
- **AND** yanıt gövdesi `{"message": "Merhaba, dünya!"}` olur

### Requirement: Uzunluk sınırının kırpılmış isme uygulanması
Sistem, 50 karakter sınırını kırpılmış `name` değerine uygulamalıdır (MUST).

#### Scenario: AC-greeting-008 kırpılmış name 50 karakter, ham değer daha uzun
- **GIVEN** API çalışıyor
- **WHEN** istemci başında ve sonunda birer boşluk bulunan 50 karakterlik bir `name` ile `GET /greeting` çağırır
- **THEN** yanıt HTTP status'ü 200 olur
- **AND** yanıt gövdesindeki `message` değeri `Merhaba, ` + boşluksuz 50 karakterlik ad + `!` olur

#### Scenario: AC-greeting-009 kırpılmış name 51 karakter
- **GIVEN** API çalışıyor
- **WHEN** istemci başında ve sonunda birer boşluk bulunan 51 karakterlik bir `name` ile `GET /greeting` çağırır
- **THEN** yanıt HTTP status'ü 400 olur
- **AND** yanıt gövdesinde boş olmayan bir `error` alanı bulunur
