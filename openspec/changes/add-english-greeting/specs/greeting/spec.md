## ADDED Requirements

### Requirement: İngilizce selamlama
Sistem, `lang` query parametresi `en` ise (büyük/küçük harf ayrımı olmadan) mesajı `Hello, <ad>!` biçiminde vermeli, ad yerine `ziyaretçi` kullanılacak durumlarda `visitor` kullanmalıdır (SHALL). `lang` yoksa ya da başka bir değerse mesaj Türkçe olmalıdır (SHALL). Ad uzunluğu sınırı her iki dilde de geçerli olmalıdır (SHALL).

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

## MODIFIED Requirements

### Requirement: Adla selamlama
Sistem, `GET /greeting` isteğine `name` query parametresindeki adı içeren bir selamlama mesajıyla cevap vermelidir (SHALL). Ad verilmemişse, boşsa ya da yalnızca boşluktan oluşuyorsa mesajda `ziyaretçi` kullanılmalıdır (SHALL). İngilizce mesajda "İngilizce selamlama" gereksinimi geçerli olmalıdır (SHALL).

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
