# greeting Specification

## Purpose

Kullanıcı, adını sorgu parametresiyle vererek kendisini adıyla selamlayan bir mesaj alır. Ad verilmezse genel bir selamlama döner.

## Requirements

### Requirement: Adla selamlama
Sistem, `name` verildiğinde kullanıcıyı adıyla selamlayan mesajı dönmelidir (SHALL).

#### Scenario: AC-greeting-001 Adla selamlama
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `GET /greeting?name=Ada` çağırır
- **THEN** HTTP status 200 döner
- **AND** cevap gövdesi `{"message": "Merhaba, Ada!"}` olur

### Requirement: Varsayılan selamlama
Sistem, `name` verilmediğinde genel selamlama mesajını dönmelidir (SHALL).

#### Scenario: AC-greeting-002 Adsız selamlama
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `name` parametresi olmadan `GET /greeting` çağırır
- **THEN** HTTP status 200 döner
- **AND** cevap gövdesindeki `message` alanı `Merhaba, dünya!` olur

### Requirement: Ad uzunluğu sınırı
Sistem, en fazla 50 karakterlik adı kabul etmeli, daha uzun adı reddetmelidir (SHALL).

#### Scenario: AC-greeting-003 Tam 50 karakterlik ad
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı tam 50 karakterlik bir `name` ile `GET /greeting` çağırır
- **THEN** HTTP status 200 döner
- **AND** `message` alanı `Merhaba, <ad>!` olur ve ad eksiksiz yer alır

#### Scenario: AC-greeting-004 50 karakterden uzun ad
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı 51 karakterlik bir `name` ile `GET /greeting` çağırır
- **THEN** HTTP status 400 döner
- **AND** cevap gövdesinde `error` alanı bulunur
