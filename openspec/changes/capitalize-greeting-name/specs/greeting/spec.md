## ADDED Requirements

### Requirement: Adın baş harfi
Sistem, selamlama mesajında verilen adın boşluk olmayan ilk karakterini büyük harfe çevirmelidir (SHALL); adın geri kalanı ve boşlukları değişmemelidir (SHALL). Türkçe mesajda `i` harfi `İ`, `ı` harfi `I` olmalıdır (SHALL). İngilizce mesajda `i` harfi `I` olmalıdır (SHALL). Tek karakterlik büyük harfi olmayan karakter aynen kalmalıdır (SHALL).

#### Scenario: AC-greeting-029 Küçük harfle yazılmış ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=ada` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, Ada!"}` olur

#### Scenario: AC-greeting-030 Türkçe mesajda i ile başlayan ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=ilker` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, İlker!"}` olur

#### Scenario: AC-greeting-031 Türkçe mesajda ı ile başlayan ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `name` değeri `ışıl` (URL encode edilmiş) olan `GET /greeting` isteği gönderir
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, Işıl!"}` olur

#### Scenario: AC-greeting-032 İngilizce mesajda küçük harfle yazılmış ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=ada&lang=en` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Hello, Ada!"}` olur

#### Scenario: AC-greeting-033 İngilizce mesajda i ile başlayan ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=ian&lang=en` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Hello, Ian!"}` olur

#### Scenario: AC-greeting-034 Birden çok kelimeli ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=ada%20lovelace` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, Ada lovelace!"}` olur

#### Scenario: AC-greeting-035 Adın geri kalanı korunur
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=mcDonald` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, McDonald!"}` olur

#### Scenario: AC-greeting-036 Baştaki boşluk korunur
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=%20ada` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba,  Ada!"}` olur (virgülden sonra iki boşluk)

#### Scenario: AC-greeting-037 Harfle başlamayan ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=3ada` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, 3ada!"}` olur

## MODIFIED Requirements

### Requirement: Ad uzunluğu üst sınırı
Sistem, URL decode edildikten sonra en fazla 80 karakter (Unicode code point) olan adı kabul etmeli, daha uzun adı reddetmelidir (SHALL).

#### Scenario: AC-greeting-005 Tam 80 karakterlik ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `name` değeri 80 adet `ş` harfi (URL encode edilmiş) olan `GET /greeting` isteği gönderir
- **THEN** cevabın status'ü 200 olur
- **AND** `message` alanı `Merhaba, Ş` + 79 adet `ş` + `!` olur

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
