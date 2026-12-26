# greeting Specification

## Purpose

API'yi çağıran istemci, verdiği adla ya da ad vermeden bir selamlama mesajı alır.

## Requirements

### Requirement: Adla selamlama
Sistem, `GET /greeting` isteğine `name` query parametresindeki adı içeren bir selamlama mesajıyla cevap vermelidir (SHALL). Ad verilmemişse, boşsa ya da yalnızca boşluktan oluşuyorsa mesajda `dünya` kullanılmalıdır (SHALL).

#### Scenario: AC-greeting-001 Adla selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, Ada!"}` olur

#### Scenario: AC-greeting-002 Ad verilmeden selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, dünya!"}` olur

#### Scenario: AC-greeting-003 Boş ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, dünya!"}` olur

#### Scenario: AC-greeting-004 Yalnızca boşluktan oluşan ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=%20%20` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, dünya!"}` olur

### Requirement: Ad uzunluğu sınırı
Sistem, URL decode edildikten sonra en fazla 50 karakter (Unicode code point) olan adı kabul etmeli, daha uzun adı reddetmelidir (SHALL).

#### Scenario: AC-greeting-005 Tam 50 karakterlik ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `name` değeri 50 adet `ş` harfi (URL encode edilmiş) olan `GET /greeting` isteği gönderir
- **THEN** cevabın status'ü 200 olur
- **AND** `message` alanı `Merhaba, ` + 50 adet `ş` + `!` olur

#### Scenario: AC-greeting-006 50 karakterden uzun ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `name` değeri 51 karakter olan `GET /greeting` isteği gönderir
- **THEN** cevabın status'ü 400 olur
- **AND** cevap gövdesinde boş olmayan bir `error` alanı bulunur
