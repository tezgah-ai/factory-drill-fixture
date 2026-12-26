## ADDED Requirements

### Requirement: Ad uzunluğu üst sınırı
Sistem, URL decode edildikten sonra en fazla 80 karakter (Unicode code point) olan adı kabul etmeli, daha uzun adı reddetmelidir (SHALL).

#### Scenario: AC-greeting-005 Tam 80 karakterlik ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `name` değeri 80 adet `ş` harfi (URL encode edilmiş) olan `GET /greeting` isteği gönderir
- **THEN** cevabın status'ü 200 olur
- **AND** `message` alanı `Merhaba, ` + 80 adet `ş` + `!` olur

#### Scenario: AC-greeting-006 80 karakterden uzun ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `name` değeri 81 karakter olan `GET /greeting` isteği gönderir
- **THEN** cevabın status'ü 400 olur
- **AND** cevap gövdesinde boş olmayan bir `error` alanı bulunur

#### Scenario: AC-greeting-007 80 karakterden uzun, yalnızca boşluktan oluşan ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `name` değeri 81 adet boşluk (URL encode edilmiş) olan `GET /greeting` isteği gönderir
- **THEN** cevabın status'ü 400 olur
- **AND** cevap gövdesinde boş olmayan bir `error` alanı bulunur

## MODIFIED Requirements

### Requirement: Adla selamlama
Sistem, `GET /greeting` isteğine `name` query parametresindeki adı içeren bir selamlama mesajıyla cevap vermelidir (SHALL). Ad verilmemişse, boşsa ya da yalnızca boşluktan oluşuyorsa mesajda `ziyaretçi` kullanılmalıdır (SHALL).

#### Scenario: AC-greeting-001 Adla selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, Ada!"}` olur

#### Scenario: AC-greeting-002 Ad verilmeden selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, ziyaretçi!"}` olur

#### Scenario: AC-greeting-003 Boş ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, ziyaretçi!"}` olur

#### Scenario: AC-greeting-004 Yalnızca boşluktan oluşan ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=%20%20` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, ziyaretçi!"}` olur

## REMOVED Requirements

### Requirement: Ad uzunluğu sınırı
**Reason**: Sınır 50 karakterden 80 karaktere çıkıyor ve senaryo başlıkları eski sınırı taşıyor.
**Migration**: Yerine "Ad uzunluğu üst sınırı" gereksinimi geçer; AC-greeting-005 ve AC-greeting-006 ID'leri korunur.
