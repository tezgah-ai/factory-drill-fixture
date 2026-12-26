# greeting Specification

## Purpose

Kullanıcı, adını vererek ya da vermeden API'den bir selamlama mesajı alır; çok uzun adlar reddedilir.

## Requirements

### Requirement: Adla selamlama
Sistem, `GET /greeting` isteğinde verilen `name` değerini içeren bir selamlama mesajı dönmelidir (SHALL).

#### Scenario: AC-greeting-001 Verilen adla selamlama
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `GET /greeting?name=Ada` çağrısını yapar
- **THEN** cevabın HTTP status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, Ada!"}` olur

### Requirement: Adsız selamlama
Sistem, `name` verilmediğinde ya da boş verildiğinde `Merhaba, dünya!` mesajını dönmelidir (SHALL).

#### Scenario: AC-greeting-002 Ad verilmemiş
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `GET /greeting` çağrısını yapar
- **THEN** cevabın HTTP status'ü 200 olur
- **AND** cevaptaki `message` alanı `Merhaba, dünya!` olur

#### Scenario: AC-greeting-003 Boş ad
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `GET /greeting?name=` çağrısını yapar
- **THEN** cevabın HTTP status'ü 200 olur
- **AND** cevaptaki `message` alanı `Merhaba, dünya!` olur

### Requirement: Ad uzunluğu sınırı
Sistem, en fazla 50 karakterlik adı kabul etmeli ve daha uzun adı reddetmelidir (SHALL). Uzunluk, URL decode edilmiş adın karakter sayısıdır; byte sayısı değildir.

#### Scenario: AC-greeting-004 Tam 50 karakterlik ad
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı 50 adet `a` harfinden oluşan bir `name` ile `GET /greeting` çağrısını yapar
- **THEN** cevabın HTTP status'ü 200 olur
- **AND** cevaptaki `message` alanı `Merhaba, `, 50 harfin tamamı ve `!` birleşimine eşit olur

#### Scenario: AC-greeting-005 ASCII dışı karakterli 50 karakterlik ad
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı 50 adet `ş` harfinden oluşan (URL encode edilmiş) bir `name` ile `GET /greeting` çağrısını yapar
- **THEN** cevabın HTTP status'ü 200 olur
- **AND** cevaptaki `message` alanı `Merhaba, `, 50 harfin tamamı ve `!` birleşimine eşit olur

#### Scenario: AC-greeting-006 51 karakterlik ad
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı 51 adet `a` harfinden oluşan bir `name` ile `GET /greeting` çağrısını yapar
- **THEN** cevabın HTTP status'ü 400 olur
- **AND** cevap gövdesinde `error` alanı bulunur
