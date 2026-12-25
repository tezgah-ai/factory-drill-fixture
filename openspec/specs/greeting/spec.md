# greeting Specification

## Purpose

Kullanıcı API'den adıyla, ad vermezse genel bir ifadeyle selamlama mesajı alır. Ad uzunluğu sınırlıdır.

## Requirements

### Requirement: Adla selamlama
Sistem, `GET /greeting` isteğine `name` query parametresindeki adı değiştirmeden içeren `Merhaba, <ad>!` mesajıyla cevap vermelidir (SHALL).

#### Scenario: AC-greeting-001 Adla selamlama
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `GET /greeting?name=Ada` çağrısı yapar
- **THEN** cevap status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, Ada!"}` olur

### Requirement: Ad verilmediğinde varsayılan selamlama
Sistem, `name` parametresi verilmediğinde ya da boş olduğunda `Merhaba, dünya!` mesajıyla cevap vermelidir (SHALL).

#### Scenario: AC-greeting-002 Ad verilmemiş
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `GET /greeting` çağrısı yapar
- **THEN** cevap status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, dünya!"}` olur

#### Scenario: AC-greeting-003 Boş ad
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `GET /greeting?name=` çağrısı yapar
- **THEN** cevap status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, dünya!"}` olur

### Requirement: Ad uzunluğu sınırı
Sistem, URL decode edilmiş hali en çok 50 karakter olan adı kabul etmeli, 50 karakterden uzun adı 400 ile reddetmelidir (SHALL).

#### Scenario: AC-greeting-004 Tam 50 karakterlik ad
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `name` değeri 50 adet `a` olan `GET /greeting` çağrısı yapar
- **THEN** cevap status'ü 200 olur
- **AND** `message` alanı `Merhaba, `, 50 adet `a` ve `!` birleşimine eşit olur

#### Scenario: AC-greeting-005 50 karakterden uzun ad
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `name` değeri 51 adet `a` olan `GET /greeting` çağrısı yapar
- **THEN** cevap status'ü 400 olur
- **AND** cevap gövdesinde `error` alanı bulunur
