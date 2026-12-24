# greeting Specification

## Purpose

Kullanıcıyı adıyla selamlayan bir mesaj döndürür; ad verilmezse varsayılan selamlama kullanılır ve aşırı uzun adlar reddedilir.

## Requirements

### Requirement: Adla selamlama
Sistem, `name` verildiğinde kullanıcıyı bu adla selamlayan mesajı dönmelidir (SHALL).

#### Scenario: AC-greeting-001 Adla selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada` çağırır
- **THEN** cevap HTTP status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, Ada!"}` olur

### Requirement: Varsayılan selamlama
Sistem, `name` verilmediğinde varsayılan selamlamayı dönmelidir (SHALL).

#### Scenario: AC-greeting-002 Adsız selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `name` olmadan `GET /greeting` çağırır
- **THEN** cevap HTTP status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, dünya!"}` olur

### Requirement: Ad uzunluğu sınırı
Sistem, en fazla 50 karakterlik adı kabul etmeli ve 50 karakterden uzun adı reddetmelidir (SHALL).

#### Scenario: AC-greeting-003 Tam 50 karakterlik ad
- **GIVEN** API çalışıyor
- **WHEN** istemci 50 karakterlik bir `name` ile `GET /greeting` çağırır
- **THEN** cevap HTTP status'ü 200 olur
- **AND** `message` alanı `Merhaba, <ad>!` olur ve ad 50 karakterin tamamını içerir

#### Scenario: AC-greeting-004 50 karakterden uzun ad
- **GIVEN** API çalışıyor
- **WHEN** istemci 51 karakterlik bir `name` ile `GET /greeting` çağırır
- **THEN** cevap HTTP status'ü 400 olur
- **AND** cevap gövdesinde `error` alanı bulunur

#### Scenario: AC-greeting-005 Çok uzun ad
- **GIVEN** API çalışıyor
- **WHEN** istemci 200 karakterlik bir `name` ile `GET /greeting` çağırır
- **THEN** cevap HTTP status'ü 400 olur
- **AND** cevap gövdesinde `error` alanı bulunur
