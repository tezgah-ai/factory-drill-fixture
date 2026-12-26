# greeting Specification

## Purpose

API istemcisi, verdiği ada göre ya da ad vermeden genel bir selamlama mesajı alır.

## Requirements

### Requirement: Adla selamlama
Sistem `GET /greeting` isteğine, `name` query parametresindeki adı değiştirmeden içeren `Merhaba, <name>!` mesajıyla cevap vermelidir (SHALL).

#### Scenario: AC-greeting-001 Verilen adla selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada` çağrısı yapar
- **THEN** cevabın HTTP status'ü 200'dür
- **AND** cevap gövdesi `{"message": "Merhaba, Ada!"}` olur

### Requirement: Adsız selamlama
Sistem, `name` parametresi verilmediğinde ya da değeri boş olduğunda `Merhaba, dünya!` mesajıyla cevap vermelidir (SHALL).

#### Scenario: AC-greeting-002 Ad verilmemesi
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting` çağrısı yapar
- **THEN** cevabın HTTP status'ü 200'dür
- **AND** cevap gövdesi `{"message": "Merhaba, dünya!"}` olur

#### Scenario: AC-greeting-003 Boş ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=` çağrısı yapar
- **THEN** cevabın HTTP status'ü 200'dür
- **AND** cevap gövdesi `{"message": "Merhaba, dünya!"}` olur

### Requirement: Ad uzunluğu sınırı
Sistem, URL decode edildikten sonra 50 karakterden (Unicode code point) uzun olan adı reddetmelidir (SHALL). 50 karakterlik ad kabul edilir.

#### Scenario: AC-greeting-004 Tam 50 karakterlik ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `name` değeri 50 adet `ş` harfinden oluşan (URL encode edilmiş) bir `GET /greeting` çağrısı yapar
- **THEN** cevabın HTTP status'ü 200'dür
- **AND** cevaptaki `message` alanı `Merhaba, ` + 50 adet `ş` + `!` değerine eşittir

#### Scenario: AC-greeting-005 50 karakterden uzun ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `name` değeri 51 adet `a` harfinden oluşan bir `GET /greeting` çağrısı yapar
- **THEN** cevabın HTTP status'ü 400'dür
- **AND** cevap gövdesinde `error` alanı bulunur
