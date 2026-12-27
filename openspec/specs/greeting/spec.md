# greeting Specification

## Purpose

API'yi çağıran istemci, verdiği adla ya da ad vermeden bir selamlama mesajı alır.

## Requirements

### Requirement: Adla selamlama
Sistem, `GET /greeting` isteğine `name` query parametresindeki adı içeren bir selamlama mesajıyla cevap vermelidir (SHALL). Ad verilmemişse, boşsa ya da yalnızca boşluktan oluşuyorsa mesajda `ziyaretçi` kullanılmalıdır (SHALL). `title` query parametresi yok sayılmalıdır (SHALL). İngilizce mesajda "İngilizce mesaj" gereksinimi geçerli olmalıdır (SHALL).

#### Scenario: AC-greeting-001 Adla selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi, İstanbul saati 05:00–11:59 arasındaysa `{"message": "Günaydın, Ada!"}`, diğer saatlerde `{"message": "Merhaba, Ada!"}` olur

#### Scenario: AC-greeting-002 Ad verilmeden selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi, İstanbul saati 05:00–11:59 arasındaysa `{"message": "Günaydın, ziyaretçi!"}`, diğer saatlerde `{"message": "Merhaba, ziyaretçi!"}` olur

#### Scenario: AC-greeting-003 Boş ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi, İstanbul saati 05:00–11:59 arasındaysa `{"message": "Günaydın, ziyaretçi!"}`, diğer saatlerde `{"message": "Merhaba, ziyaretçi!"}` olur

#### Scenario: AC-greeting-004 Yalnızca boşluktan oluşan ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=%20%20` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi, İstanbul saati 05:00–11:59 arasındaysa `{"message": "Günaydın, ziyaretçi!"}`, diğer saatlerde `{"message": "Merhaba, ziyaretçi!"}` olur

#### Scenario: AC-greeting-027 title parametresi yok sayılır
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada&title=dr` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi, İstanbul saati 05:00–11:59 arasındaysa `{"message": "Günaydın, Ada!"}`, diğer saatlerde `{"message": "Merhaba, Ada!"}` olur

### Requirement: Ad uzunluğu üst sınırı
Sistem, URL decode edildikten sonra en fazla 80 karakter (Unicode code point) olan adı kabul etmeli, daha uzun adı reddetmelidir (SHALL).

#### Scenario: AC-greeting-005 Tam 80 karakterlik ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `name` değeri 80 adet `ş` harfi (URL encode edilmiş) olan `GET /greeting` isteği gönderir
- **THEN** cevabın status'ü 200 olur
- **AND** `message` alanı, İstanbul saati 05:00–11:59 arasındaysa `Günaydın, ` + 80 adet `ş` + `!`, diğer saatlerde `Merhaba, ` + 80 adet `ş` + `!` olur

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

### Requirement: İngilizce mesaj
Sistem, `lang` query parametresi büyük/küçük harf ayrımı olmadan `en` ise mesajı İngilizce vermelidir (SHALL): `Hello, <ad>!`, `ziyaretçi` kullanılacak durumlarda `Hello, visitor!`. Ad uzunluğu sınırı Türkçe mesajdaki kuralla aynen uygulanmalıdır (SHALL). `lang` yoksa ya da başka bir değerse mesaj Türkçe olmalıdır (SHALL).

#### Scenario: AC-greeting-016 Adla İngilizce selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada&lang=en` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Hello, Ada!"}` olur

#### Scenario: AC-greeting-017 Ad verilmeden İngilizce selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?lang=en` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Hello, visitor!"}` olur

#### Scenario: AC-greeting-018 Yalnızca boşluktan oluşan adla İngilizce selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=%20%20&lang=en` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Hello, visitor!"}` olur

#### Scenario: AC-greeting-019 Büyük harfle yazılmış dil değeri
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada&lang=EN` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Hello, Ada!"}` olur

#### Scenario: AC-greeting-020 Türkçe dil değeri
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada&lang=tr` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi, İstanbul saati 05:00–11:59 arasındaysa `{"message": "Günaydın, Ada!"}`, diğer saatlerde `{"message": "Merhaba, Ada!"}` olur

#### Scenario: AC-greeting-021 Tanınmayan dil değeri
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada&lang=de` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi, İstanbul saati 05:00–11:59 arasındaysa `{"message": "Günaydın, Ada!"}`, diğer saatlerde `{"message": "Merhaba, Ada!"}` olur

#### Scenario: AC-greeting-022 İngilizce selamlamada 80 karakterden uzun ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `name` değeri 81 karakter olan ve `lang=en` taşıyan `GET /greeting` isteği gönderir
- **THEN** cevabın status'ü 400 olur
- **AND** cevap gövdesinde boş olmayan bir `error` alanı bulunur

#### Scenario: AC-greeting-028 İngilizce mesajda title parametresi yok sayılır
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada&title=doc&lang=en` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Hello, Ada!"}` olur

### Requirement: Sabah selamlaması
Sistem, isteğin işlendiği anda İstanbul saati (UTC+3) 05:00 (dahil) ile 12:00 (hariç) arasındaysa Türkçe mesajda `Merhaba` yerine `Günaydın` kullanmalıdır (SHALL). Diğer saatlerde `Merhaba` kullanılmalıdır (SHALL). İngilizce mesaj saate göre değişmemelidir (SHALL).

#### Scenario: AC-greeting-029 Selam İstanbul saatine göre seçilir
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ay%C5%9Fe` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** `message` alanı, İstanbul saati 05:00–11:59 arasındaysa `Günaydın, Ayşe!`, diğer saatlerde `Merhaba, Ayşe!` olur
