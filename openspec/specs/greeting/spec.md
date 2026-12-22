# greeting Specification

## Purpose

Kullanıcı adı verilerek ya da verilmeden çağrılan ve kullanıcıyı Türkçe selamlayan mesajı döndüren selamlama endpoint'i.

## Requirements

### Requirement: Adla selamlama
Sistem, `name` sorgu parametresi verildiğinde kullanıcıyı bu adla selamlamalıdır (SHALL).

#### Scenario: AC-greeting-001 Ad ile selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada` çağırır
- **THEN** yanıt HTTP status'ü 200 olur
- **AND** yanıt gövdesi `{"message": "Merhaba, Ada!"}` olur

### Requirement: Adsız selamlama
Sistem, `name` verilmediğinde ya da boş verildiğinde genel bir selamlama döndürmelidir (SHALL).

#### Scenario: AC-greeting-002 name verilmedi
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting` çağırır
- **THEN** yanıt HTTP status'ü 200 olur
- **AND** yanıt gövdesi `{"message": "Merhaba, dünya!"}` olur

#### Scenario: AC-greeting-003 name boş
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=` çağırır
- **THEN** yanıt HTTP status'ü 200 olur
- **AND** yanıt gövdesi `{"message": "Merhaba, dünya!"}` olur

### Requirement: Ad uzunluk sınırı
Sistem, 50 karakterden uzun bir `name` değerini reddetmelidir (MUST).

#### Scenario: AC-greeting-004 name 51 karakter
- **GIVEN** API çalışıyor
- **WHEN** istemci 51 karakterlik bir `name` ile `GET /greeting` çağırır
- **THEN** yanıt HTTP status'ü 400 olur
- **AND** yanıt gövdesinde boş olmayan bir `error` alanı bulunur

#### Scenario: AC-greeting-005 name tam 50 karakter
- **GIVEN** API çalışıyor
- **WHEN** istemci 50 karakterlik bir `name` ile `GET /greeting` çağırır
- **THEN** yanıt HTTP status'ü 200 olur
- **AND** yanıt gövdesindeki `message` değeri `Merhaba, ` + verilen 50 karakterlik ad + `!` olur
