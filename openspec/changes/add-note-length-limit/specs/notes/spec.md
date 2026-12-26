## MODIFIED Requirements

### Requirement: Not oluşturma ve okuma
Sistem, metni olan ve metni en çok 1000 karakter olan bir notu kaydetmeli ve kimliğiyle geri verebilmelidir (SHALL). Daha uzun metinli notu kaydetmemelidir (SHALL NOT). Uzunluk, baştaki ve sondaki boşluklar atıldıktan sonra karakter olarak sayılır.

#### Scenario: AC-notes-001 Not oluşturma ve okuma
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı metni olan bir not oluşturur
- **THEN** not oluşturulur ve bir kimlik alır
- **AND** not bu kimlikle aynı metinle geri okunur

#### Scenario: AC-notes-008 Tam 1000 karakterlik not
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı tam 1000 karakterlik bir metinle not oluşturur
- **THEN** cevabın status'ü `201` olur
- **AND** not kimliğiyle okunduğunda `text` alanı gönderilen 1000 karakterin aynısıdır

#### Scenario: AC-notes-009 1001 karakterlik not reddi
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı 1001 karakterlik bir metinle not oluşturmak ister
- **THEN** cevabın status'ü `400` olur
- **AND** cevabın `error` alanı `Not en fazla 1000 karakter olabilir` olur
- **AND** cevapta `id` alanı yoktur
- **AND** gönderilen metin `GET /notes` listesinde yer almaz

#### Scenario: AC-notes-010 Kenar boşlukları sınıra sayılmaz
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı başında ve sonunda boşluk bulunan, bu boşluklar dışında 1000 karakter olan bir metinle not oluşturur
- **THEN** cevabın status'ü `201` olur
- **AND** cevabın `text` alanı baştaki ve sondaki boşluklar olmadan 1000 karakterdir

#### Scenario: AC-notes-011 Sınır byte değil karakter sayar
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı 1000 adet `ş` harfinden oluşan bir metinle not oluşturur
- **THEN** cevabın status'ü `201` olur
- **AND** cevabın `text` alanı gönderilen metnin aynısıdır
