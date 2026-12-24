# greeting Specification

## Purpose

Kullanıcıyı adıyla selamlayan basit bir endpoint sağlar; ad verilmezse genel bir selamlama döner ve aşırı uzun adlar reddedilir.

## Requirements

### Requirement: Adla selamlama
Sistem, `name` sorgu parametresi verildiğinde kullanıcıyı bu adla selamlayan bir mesaj dönmelidir (SHALL).

#### Scenario: AC-greeting-001 Adla selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada` çağırır
- **THEN** HTTP status 200 döner
- **AND** cevap gövdesi `{"message": "Merhaba, Ada!"}` olur

### Requirement: Adsız selamlama
Sistem, `name` verilmediğinde genel bir selamlama dönmelidir (SHALL).

#### Scenario: AC-greeting-002 Ad verilmedi
- **GIVEN** API çalışıyor
- **WHEN** istemci `name` parametresi olmadan `GET /greeting` çağırır
- **THEN** HTTP status 200 döner
- **AND** cevap gövdesindeki `message` alanı `Merhaba, dünya!` olur

### Requirement: Ad uzunluk sınırı
Sistem, en fazla 50 karakterlik adı kabul etmeli, daha uzun adı reddetmelidir (SHALL).

#### Scenario: AC-greeting-003 Tam 50 karakterlik ad
- **GIVEN** API çalışıyor
- **WHEN** istemci tam 50 karakterlik bir `name` ile `GET /greeting` çağırır
- **THEN** HTTP status 200 döner
- **AND** cevaptaki `message` alanı `Merhaba, <name>!` olur ve 50 karakterlik ad eksiksiz yer alır

#### Scenario: AC-greeting-004 50 karakterden uzun ad
- **GIVEN** API çalışıyor
- **WHEN** istemci 51 karakterlik bir `name` ile `GET /greeting` çağırır
- **THEN** HTTP status 400 döner
- **AND** cevap gövdesinde `error` alanı bulunur
