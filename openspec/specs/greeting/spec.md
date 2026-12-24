# greeting Specification

## Purpose

Kullanıcı, adını sorgu parametresi olarak vererek kendisini adıyla selamlayan bir mesaj alır; ad verilmezse genel bir selamlama döner.

## Requirements

### Requirement: Ad ile selamlama
Sistem, `name` verildiğinde kullanıcıyı adıyla selamlayan bir mesaj dönmelidir (SHALL).

#### Scenario: AC-greeting-001 Ad ile selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada` çağırır
- **THEN** HTTP status'ü 200 olur
- **AND** gövde `{"message": "Merhaba, Ada!"}` olur

### Requirement: Adsız selamlama
Sistem, `name` verilmediğinde genel bir selamlama dönmelidir (SHALL).

#### Scenario: AC-greeting-002 Ad verilmedi
- **GIVEN** API çalışıyor
- **WHEN** istemci `name` parametresi olmadan `GET /greeting` çağırır
- **THEN** HTTP status'ü 200 olur
- **AND** gövde `{"message": "Merhaba, dünya!"}` olur

### Requirement: Ad uzunluk sınırı
Sistem, en fazla 50 karakterlik adı kabul etmeli ve 50 karakterden uzun adı reddetmelidir (MUST).

#### Scenario: AC-greeting-003 Tam 50 karakterlik ad
- **GIVEN** API çalışıyor
- **WHEN** istemci 50 karakterlik bir `name` ile `GET /greeting` çağırır
- **THEN** HTTP status'ü 200 olur
- **AND** `message` alanı `Merhaba, ` + ad + `!` olur ve ad eksiksiz yer alır

#### Scenario: AC-greeting-004 50 karakterden uzun ad
- **GIVEN** API çalışıyor
- **WHEN** istemci 51 karakterlik bir `name` ile `GET /greeting` çağırır
- **THEN** HTTP status'ü 400 olur
- **AND** gövdede `error` alanı bulunur
