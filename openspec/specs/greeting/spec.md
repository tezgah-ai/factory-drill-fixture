# greeting Specification

## Purpose

API istemcisi, kullanıcıyı adıyla ya da ad verilmediğinde genel bir ifadeyle selamlayan bir mesaj alır.

## Requirements

### Requirement: Selamlama mesajı
Sistem, `GET /greeting` isteğine `name` query parametresindeki adı içeren bir selamlama mesajı dönmelidir (SHALL). Ad verilmemişse ya da boşsa mesaj `Merhaba, dünya!` olmalıdır (SHALL).

#### Scenario: AC-greeting-001 Adla selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada` çağrısı yapar
- **THEN** HTTP status 200 olur
- **AND** gövde `{"message": "Merhaba, Ada!"}` olur

#### Scenario: AC-greeting-002 Ad verilmeden selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting` çağrısı yapar
- **THEN** HTTP status 200 olur
- **AND** gövde `{"message": "Merhaba, dünya!"}` olur

#### Scenario: AC-greeting-003 Boş ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=` çağrısı yapar
- **THEN** HTTP status 200 olur
- **AND** gövde `{"message": "Merhaba, dünya!"}` olur

### Requirement: Ad uzunluğu sınırı
Sistem, en fazla 50 karakterlik adı kabul etmeli, 50 karakterden uzun adı reddetmelidir (SHALL). Uzunluk, URL decode edilmiş değerin Unicode karakter sayısıdır.

#### Scenario: AC-greeting-004 Tam 50 karakterlik ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `name` değeri 50 adet `a` olan `GET /greeting` çağrısı yapar
- **THEN** HTTP status 200 olur
- **AND** `message` alanı `Merhaba, `, ardından 50 adet `a`, ardından `!` olur

#### Scenario: AC-greeting-005 51 karakterlik ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `name` değeri 51 adet `a` olan `GET /greeting` çağrısı yapar
- **THEN** HTTP status 400 olur
- **AND** gövdede `error` alanı bulunur

#### Scenario: AC-greeting-006 ASCII dışı karakterlerden oluşan 50 karakterlik ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `name` değeri URL encode edilmiş 50 adet `ş` olan `GET /greeting` çağrısı yapar
- **THEN** HTTP status 200 olur
- **AND** `message` alanı `Merhaba, `, ardından 50 adet `ş`, ardından `!` olur
