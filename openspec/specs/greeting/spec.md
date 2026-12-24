# greeting Specification

## Purpose

Kullanıcı, adını sorgu parametresi olarak vererek kendisini adıyla selamlayan bir mesaj alır; ad verilmezse genel bir selamlama döner.

## Requirements

### Requirement: Adla selamlama
Sistem, `GET /greeting` isteğinde `name` verilmişse kullanıcıyı adıyla selamlamalıdır (SHALL).

#### Scenario: AC-greeting-001 Ad ile selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada` çağrısı yapar
- **THEN** HTTP status 200 döner
- **AND** cevap gövdesi `{"message": "Merhaba, Ada!"}` olur

### Requirement: Varsayılan selamlama
Sistem, `name` verilmediğinde genel bir selamlama dönmelidir (SHALL).

#### Scenario: AC-greeting-002 Ad verilmezse
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting` çağrısını `name` parametresi olmadan yapar
- **THEN** HTTP status 200 döner
- **AND** cevap gövdesindeki `message` alanı `Merhaba, dünya!` olur

#### Scenario: AC-greeting-003 Boş ad varsayılan sayılır
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=` çağrısı yapar
- **THEN** HTTP status 200 döner
- **AND** cevap gövdesindeki `message` alanı `Merhaba, dünya!` olur

### Requirement: Ad uzunluğu sınırı
Sistem, en fazla 50 karakterlik adı kabul etmeli ve 50 karakterden uzun adı reddetmelidir (MUST).

#### Scenario: AC-greeting-004 Tam 50 karakterlik ad
- **GIVEN** API çalışıyor
- **WHEN** istemci 50 karakterlik bir `name` ile `GET /greeting` çağrısı yapar
- **THEN** HTTP status 200 döner
- **AND** cevap gövdesindeki `message` alanı `Merhaba, <name>!` olur ve 50 karakterlik ad eksiksiz yer alır

#### Scenario: AC-greeting-005 50 karakterden uzun ad
- **GIVEN** API çalışıyor
- **WHEN** istemci 51 karakterlik bir `name` ile `GET /greeting` çağrısı yapar
- **THEN** HTTP status 400 döner
- **AND** cevap gövdesinde `error` alanı bulunur

#### Scenario: AC-greeting-006 Çok uzun ad
- **GIVEN** API çalışıyor
- **WHEN** istemci 500 karakterlik bir `name` ile `GET /greeting` çağrısı yapar
- **THEN** HTTP status 400 döner
- **AND** cevap gövdesinde `error` alanı bulunur
