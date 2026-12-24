# greeting Specification

## Purpose

Kullanıcıyı adıyla selamlayan bir mesaj döner; ad verilmezse varsayılan selamlama kullanılır. Ad uzunluğu üst sınırla korunur.

## Requirements

### Requirement: Adla selamlama
Sistem, `name` verildiğinde kullanıcıyı bu adla selamlayan bir mesaj dönmelidir (SHALL).

#### Scenario: AC-greeting-001 Adla selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada` çağırır
- **THEN** HTTP status 200 döner
- **AND** cevap gövdesi `{"message": "Merhaba, Ada!"}` olur

### Requirement: Varsayılan selamlama
Sistem, `name` verilmediğinde varsayılan bir selamlama dönmelidir (SHALL).

#### Scenario: AC-greeting-002 Ad verilmedi
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting` çağırır (`name` yok)
- **THEN** HTTP status 200 döner
- **AND** cevap gövdesi `{"message": "Merhaba, dünya!"}` olur

### Requirement: Ad uzunluğu sınırı
Sistem, en fazla 50 karakterlik adı kabul etmeli ve 50 karakterden uzun adı reddetmelidir (SHALL).

#### Scenario: AC-greeting-003 Tam 50 karakterlik ad
- **GIVEN** API çalışıyor
- **WHEN** istemci 50 karakterlik bir `name` ile `GET /greeting` çağırır
- **THEN** HTTP status 200 döner
- **AND** `message` alanı `Merhaba, <ad>!` olur ve ad 50 karakterin tamamını içerir

#### Scenario: AC-greeting-004 50 karakterden uzun ad
- **GIVEN** API çalışıyor
- **WHEN** istemci 51 karakterlik bir `name` ile `GET /greeting` çağırır
- **THEN** HTTP status 400 döner
- **AND** cevap gövdesinde `error` alanı bulunur
