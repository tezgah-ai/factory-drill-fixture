## ADDED Requirements

### Requirement: Notlarda arama
Sistem, `GET /notes` isteğinde boş olmayan bir `q` parametresi verildiğinde yalnızca metninde bu ifade geçen notları oluşturulma sırasıyla listelemelidir (SHALL). İfade, baştaki ve sondaki boşlukları atıldıktan sonra düz metin olarak aranır. Büyük/küçük harf ayrımı yapılmaz; `i`, `İ`, `ı`, `I` birbirine eşit sayılır.

#### Scenario: AC-notes-012 Yalnızca eşleşen notlar listelenir
- **GIVEN** kullanıcı sırayla `süt al`, `fatura öde` ve `yarın süt iade et` notlarını oluşturmuş
- **WHEN** `GET /notes?q=süt` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `notes` listesinde `süt al` ve `yarın süt iade et` notları kendi `id` ve `text` değerleriyle yer alır
- **AND** listede `süt al`, `yarın süt iade et` notundan önce gelir
- **AND** `fatura öde` notu listede yer almaz

#### Scenario: AC-notes-013 Büyük/küçük harf ayrımı yapılmaz
- **GIVEN** kullanıcı `Şeker Al` notunu oluşturmuş
- **WHEN** `GET /notes?q=şEKER` isteği gönderir
- **THEN** cevabın `notes` listesinde `Şeker Al` notu yer alır
- **AND** notun `text` alanı `Şeker Al` olarak, harfleri değişmeden döner

#### Scenario: AC-notes-014 Noktalı ve noktasız i eşit sayılır
- **GIVEN** kullanıcı `İZMİR`, `ILIK SU` ve `API notu` notlarını oluşturmuş
- **WHEN** sırayla `q=izmir`, `q=ılık` ve `q=api` ile `GET /notes` istekleri gönderir
- **THEN** `q=izmir` cevabının `notes` listesinde `İZMİR` notu yer alır
- **AND** `q=ılık` cevabının `notes` listesinde `ILIK SU` notu yer alır
- **AND** `q=api` cevabının `notes` listesinde `API notu` notu yer alır

#### Scenario: AC-notes-015 Eşleşen not yok
- **GIVEN** kullanıcı `süt al` notunu oluşturmuş
- **WHEN** `GET /notes?q=ekmek` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `notes` alanı boş bir listedir

#### Scenario: AC-notes-016 Boşluktan oluşan arama bütün notları verir
- **GIVEN** kullanıcı `süt al` ve `fatura` notlarını oluşturmuş
- **WHEN** `q` değeri yalnızca boşluklardan oluşan bir `GET /notes` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `notes` listesinde iki not da yer alır

#### Scenario: AC-notes-017 Aranan ifadenin kenar boşlukları atılır
- **GIVEN** kullanıcı `süt al` notunu oluşturmuş
- **WHEN** `q` değeri başında ve sonunda boşluk olan `süt` ifadesiyle `GET /notes` isteği gönderir
- **THEN** cevabın `notes` listesinde `süt al` notu yer alır

#### Scenario: AC-notes-018 Özel karakterler düz metin olarak aranır
- **GIVEN** kullanıcı `a.b` ve `axb` notlarını oluşturmuş
- **WHEN** `GET /notes?q=a.b` isteği gönderir
- **THEN** cevabın `notes` listesinde `a.b` notu yer alır
- **AND** `axb` notu listede yer almaz

#### Scenario: AC-notes-019 Not sınırından uzun arama ifadesi
- **GIVEN** kullanıcı `süt al` notunu oluşturmuş
- **WHEN** `q` değeri 1001 karakter olan bir `GET /notes` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `notes` alanı boş bir listedir

## MODIFIED Requirements

### Requirement: Notları listeleme
Sistem, arama ifadesi verilmediğinde kayıtlı bütün notları oluşturulma sırasıyla, en eskisi önce olacak şekilde listelemelidir (SHALL).

#### Scenario: AC-notes-003 Oluşturulan notlar listelenir
- **GIVEN** kullanıcı sırayla iki not oluşturmuş
- **WHEN** `GET /notes` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `notes` alanındaki listede iki not da kendi `id` ve `text` değerleriyle yer alır
- **AND** listede ilk oluşturulan not ikinciden önce gelir

#### Scenario: AC-notes-004 Hiç not yokken liste
- **GIVEN** kayıtlı hiç not yok
- **WHEN** kullanıcı `GET /notes` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `notes` alanı boş bir listedir
