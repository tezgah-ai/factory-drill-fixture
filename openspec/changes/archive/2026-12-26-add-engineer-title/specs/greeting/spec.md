## MODIFIED Requirements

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
