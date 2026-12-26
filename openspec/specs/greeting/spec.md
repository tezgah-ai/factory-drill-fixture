# greeting Specification

## Purpose

API'yi çağıran istemci, verdiği adla ya da ad vermeden bir selamlama mesajı alır.

## Requirements

### Requirement: Adla selamlama
Sistem, `GET /greeting` isteğine `name` query parametresindeki adı içeren bir selamlama mesajıyla cevap vermelidir (SHALL). Ad verilmemişse, boşsa ya da yalnızca boşluktan oluşuyorsa mesajda `ziyaretçi` kullanılmalıdır (SHALL). Adın önüne ünvan yalnızca "Ünvanla selamlama" gereksinimine göre eklenmelidir (SHALL). İngilizce mesajda "İngilizce selamlama" gereksinimi geçerli olmalıdır (SHALL).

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

### Requirement: Ünvanla selamlama
Sistem, ad verilmişse ve `title` query parametresi tanınan bir değerse, mesajda adın önüne ünvanı ve bir boşluk koymalıdır (SHALL): `dr` → `Dr.`, `av` → `Av.`, `prof` → `Prof. Dr.`, `doc` → `Doç. Dr.`, `muh` → `Müh.`. Değer büyük/küçük harf ayrımı olmadan eşleşmelidir (SHALL). Tanınmayan değer yok sayılmalıdır (SHALL).

#### Scenario: AC-greeting-008 Doktor ünvanıyla selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada&title=dr` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, Dr. Ada!"}` olur

#### Scenario: AC-greeting-009 Avukat ünvanıyla selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada&title=av` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, Av. Ada!"}` olur

#### Scenario: AC-greeting-010 Profesör ünvanıyla selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada&title=prof` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, Prof. Dr. Ada!"}` olur

#### Scenario: AC-greeting-011 Doçent ünvanıyla selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada&title=doc` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, Doç. Dr. Ada!"}` olur

#### Scenario: AC-greeting-012 Büyük harfle yazılmış ünvan değeri
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada&title=DR` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, Dr. Ada!"}` olur

#### Scenario: AC-greeting-013 Tanınmayan ünvan değeri
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada&title=kaptan` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, Ada!"}` olur

#### Scenario: AC-greeting-014 Ad olmadan ünvan
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?title=dr` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, ziyaretçi!"}` olur

#### Scenario: AC-greeting-015 Ünvan ad uzunluğu sınırına sayılmaz
- **GIVEN** API çalışıyor
- **WHEN** istemci `name` değeri 80 adet `ş` harfi (URL encode edilmiş) ve `title=dr` olan `GET /greeting` isteği gönderir
- **THEN** cevabın status'ü 200 olur
- **AND** `message` alanı `Merhaba, Dr. ` + 80 adet `ş` + `!` olur

#### Scenario: AC-greeting-025 Mühendis ünvanıyla selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada&title=muh` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, Müh. Ada!"}` olur

#### Scenario: AC-greeting-026 Türkçe harfle yazılmış mühendis değeri tanınmaz
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada&title=m%C3%BCh` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, Ada!"}` olur

### Requirement: İngilizce selamlama
Sistem, `lang` query parametresi büyük/küçük harf ayrımı olmadan `en` ise mesajı İngilizce vermelidir (SHALL): `Hello, <ad>!`, `ziyaretçi` kullanılacak durumlarda `Hello, visitor!`. Ünvan ve ad uzunluğu sınırı Türkçe mesajdaki kurallarla aynen uygulanmalıdır (SHALL). `lang` yoksa ya da başka bir değerse mesaj Türkçe olmalıdır (SHALL).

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
- **AND** cevap gövdesi `{"message": "Merhaba, Ada!"}` olur

#### Scenario: AC-greeting-021 Tanınmayan dil değeri
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada&lang=de` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, Ada!"}` olur

#### Scenario: AC-greeting-022 İngilizce selamlamada 80 karakterden uzun ad
- **GIVEN** API çalışıyor
- **WHEN** istemci `name` değeri 81 karakter olan ve `lang=en` taşıyan `GET /greeting` isteği gönderir
- **THEN** cevabın status'ü 400 olur
- **AND** cevap gövdesinde boş olmayan bir `error` alanı bulunur

#### Scenario: AC-greeting-023 Ünvanla İngilizce selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada&title=doc&lang=en` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Hello, Doç. Dr. Ada!"}` olur

#### Scenario: AC-greeting-024 Ad olmadan ünvanla İngilizce selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?title=dr&lang=en` çağırır
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Hello, visitor!"}` olur
