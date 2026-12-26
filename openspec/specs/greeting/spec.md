# greeting Specification

## Purpose

API istemcisi, verdiği adla ya da ad vermeden bir selamlama mesajı alır. Ad uzunluğu 50 karakterle sınırlıdır.

## Requirements

### Requirement: Adla selamlama
Sistem, `GET /greeting` isteğine `name` parametresindeki adı değiştirmeden içeren bir selamlama mesajı dönmelidir (SHALL).

#### Scenario: AC-greeting-001 Adla selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada` çağrısını yapar
- **THEN** cevabın HTTP status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, Ada!"}` olur

### Requirement: Varsayılan selamlama
Sistem, `name` parametresi verilmediğinde ya da boş olduğunda `dünya` adıyla selamlamalıdır (SHALL).

#### Scenario: AC-greeting-002 Ad verilmemesi
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting` çağrısını yapar
- **THEN** cevabın HTTP status'ü 200 olur
- **AND** cevaptaki `message` alanı `Merhaba, dünya!` olur

#### Scenario: AC-greeting-003 Boş ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=` çağrısını yapar
- **THEN** cevabın HTTP status'ü 200 olur
- **AND** cevaptaki `message` alanı `Merhaba, dünya!` olur

### Requirement: Ad uzunluğu sınırı
Sistem, en fazla 50 karakterlik adı kabul etmeli ve daha uzun adı reddetmelidir (SHALL). Uzunluk, URL decode edildikten sonraki Unicode karakter sayısıdır.

#### Scenario: AC-greeting-004 Tam 50 karakterlik ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `name` değeri 50 adet `ş` harfi olan bir `GET /greeting` çağrısı yapar
- **THEN** cevabın HTTP status'ü 200 olur
- **AND** cevaptaki `message` alanı `Merhaba, `, 50 harfin tamamı ve `!` birleşimi olur

#### Scenario: AC-greeting-005 50 karakterden uzun ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `name` değeri 51 karakter olan bir `GET /greeting` çağrısı yapar
- **THEN** cevabın HTTP status'ü 400 olur
- **AND** cevap gövdesinde `error` alanı bulunur
