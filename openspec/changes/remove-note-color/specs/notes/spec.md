## ADDED Requirements

### Requirement: Renk alanının yok sayılması
Sistem, not oluşturma ve düzenleme isteklerindeki `color` alanını, değeri ne olursa olsun, yok saymalıdır (SHALL). Hiçbir not cevabı `color` alanı taşımamalıdır (SHALL NOT).

#### Scenario: AC-notes-069 Renk gönderilen not renksiz oluşturulur
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `color` alanı `yellow` olan bir not oluşturur
- **THEN** cevabın status'ü `201` olur
- **AND** cevapta `color` alanı yoktur
- **AND** not kimliğiyle okunduğunda cevapta `color` alanı yoktur
- **AND** `GET /notes` listesindeki o notta `color` alanı yoktur

#### Scenario: AC-notes-070 Eskiden geçersiz olan renk değerleri
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `color` alanı `purple`, `5`, `["red"]`, `""` ve `null` olan birer not oluşturur
- **THEN** her isteğin status'ü `201` olur
- **AND** hiçbir cevapta `color` alanı yoktur

#### Scenario: AC-notes-071 Düzenlemede renk yok sayılır
- **GIVEN** kullanıcı `color` alanı `blue` gönderilerek bir not oluşturmuş
- **WHEN** o not için `text` alanı `yeni metin` ve `color` alanı `red` olan bir `PATCH /notes/{id}` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `text` alanı `yeni metin` olur
- **AND** cevapta `color` alanı yoktur

### Requirement: Metinde not arama
Sistem, `GET /notes` isteğinde boş olmayan bir `q` parametresi verildiğinde yalnızca süresi dolmamış ve metninde bu ifade geçen notları en yenisi önce olacak şekilde listelemelidir (SHALL). İfade, baştaki ve sondaki boşlukları atıldıktan sonra düz metin olarak aranır. Büyük/küçük harf ayrımı yapılmaz; `i`, `İ`, `ı`, `I` birbirine eşit sayılır.

#### Scenario: AC-notes-020 Yalnızca eşleşen notlar listelenir
- **GIVEN** kullanıcı sırayla `süt al`, `fatura öde` ve `yarın süt iade et` notlarını oluşturmuş
- **WHEN** `GET /notes?q=süt` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `notes` listesinde `süt al` ve `yarın süt iade et` notları kendi `id` ve `text` değerleriyle yer alır
- **AND** listede `yarın süt iade et`, `süt al` notundan önce gelir
- **AND** `fatura öde` notu listede yer almaz

#### Scenario: AC-notes-021 Büyük/küçük harf ayrımı yapılmaz
- **GIVEN** kullanıcı `Şeker Al` notunu oluşturmuş
- **WHEN** `GET /notes?q=şEKER` isteği gönderir
- **THEN** cevabın `notes` listesinde `Şeker Al` notu yer alır
- **AND** notun `text` alanı `Şeker Al` olarak, harfleri değişmeden döner

#### Scenario: AC-notes-022 Noktalı ve noktasız i eşit sayılır
- **GIVEN** kullanıcı `İZMİR`, `ILIK SU` ve `API notu` notlarını oluşturmuş
- **WHEN** sırayla `q=izmir`, `q=ılık` ve `q=api` ile `GET /notes` istekleri gönderir
- **THEN** `q=izmir` cevabının `notes` listesinde `İZMİR` notu yer alır
- **AND** `q=ılık` cevabının `notes` listesinde `ILIK SU` notu yer alır
- **AND** `q=api` cevabının `notes` listesinde `API notu` notu yer alır

#### Scenario: AC-notes-023 Eşleşen not yok
- **GIVEN** kullanıcı `süt al` notunu oluşturmuş
- **WHEN** `GET /notes?q=ekmek` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `notes` alanı boş bir listedir

#### Scenario: AC-notes-024 Boşluktan oluşan arama bütün notları verir
- **GIVEN** kullanıcı `süt al` ve `fatura` notlarını oluşturmuş
- **WHEN** `q` değeri yalnızca boşluklardan oluşan bir `GET /notes` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `notes` listesinde iki not da yer alır

#### Scenario: AC-notes-025 Aranan ifadenin kenar boşlukları atılır
- **GIVEN** kullanıcı `süt al` notunu oluşturmuş
- **WHEN** `q` değeri başında ve sonunda boşluk olan `süt` ifadesiyle `GET /notes` isteği gönderir
- **THEN** cevabın `notes` listesinde `süt al` notu yer alır

#### Scenario: AC-notes-026 Özel karakterler düz metin olarak aranır
- **GIVEN** kullanıcı `a.b` ve `axb` notlarını oluşturmuş
- **WHEN** `GET /notes?q=a.b` isteği gönderir
- **THEN** cevabın `notes` listesinde `a.b` notu yer alır
- **AND** `axb` notu listede yer almaz

#### Scenario: AC-notes-027 Not sınırından uzun arama ifadesi
- **GIVEN** kullanıcı `süt al` notunu oluşturmuş
- **WHEN** `q` değeri 1001 karakter olan bir `GET /notes` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `notes` alanı boş bir listedir

### Requirement: Not metnini değiştirme
Sistem, var olan ve süresi dolmamış bir notun metnini `PATCH /notes/{id}` isteğinin `text` alanıyla değiştirmelidir (SHALL). Yeni metne not oluşturmadaki boşluk kırpma, boş metin ve 1000 karakter kuralları uygulanır; reddedilen istek notu değiştirmemelidir (SHALL NOT). Düzenleme notun kimliğini, listedeki sırasını ve silinme süresini değiştirmez.

#### Scenario: AC-notes-039 Not metnini düzenleme
- **GIVEN** kullanıcı `süt al` notunu oluşturmuş
- **WHEN** o not için `text` alanı `ekmek al` olan bir `PATCH /notes/{id}` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `id` alanı notun kimliğidir
- **AND** cevabın `text` alanı `ekmek al` olur
- **AND** not kimliğiyle okunduğunda `text` alanı `ekmek al` olur

#### Scenario: AC-notes-040 Düzenlenen not listede ve aramada
- **GIVEN** kullanıcı sırayla `süt al` ve `fatura öde` notlarını oluşturmuş
- **WHEN** birinci notun metnini `PATCH /notes/{id}` ile `ekmek al` yapar
- **THEN** `GET /notes` listesinde düzenlenen not ikinci nottan sonra gelir
- **AND** `GET /notes` cevabının `count` değeri düzenlemeden önceki değere eşittir
- **AND** `GET /notes?q=ekmek` cevabının `notes` listesinde düzenlenen not yer alır
- **AND** `GET /notes?q=süt` cevabının `notes` listesinde düzenlenen not yer almaz

#### Scenario: AC-notes-042 Boş ya da geçersiz metinle düzenleme
- **GIVEN** kullanıcı `süt al` notunu oluşturmuş
- **WHEN** o not için gövdesi `{}`, `{"text": ""}`, `{"text": "   "}`, `{"text": 5}` ya da `["ekmek"]` olan `PATCH /notes/{id}` istekleri gönderir
- **THEN** her isteğin status'ü `400` olur
- **AND** her cevabın `error` alanı `Not metni boş olamaz` olur
- **AND** not kimliğiyle okunduğunda `text` alanı `süt al` olur

#### Scenario: AC-notes-043 1001 karakterlik metinle düzenleme
- **GIVEN** kullanıcı `süt al` notunu oluşturmuş
- **WHEN** o not için `text` alanı 1001 karakter olan bir `PATCH /notes/{id}` isteği gönderir
- **THEN** cevabın status'ü `400` olur
- **AND** cevabın `error` alanı `Not en fazla 1000 karakter olabilir` olur
- **AND** not kimliğiyle okunduğunda `text` alanı `süt al` olur

#### Scenario: AC-notes-044 Düzenlemede kenar boşlukları atılır
- **GIVEN** kullanıcı bir not oluşturmuş
- **WHEN** o not için `text` alanı başında ve sonunda boşluk bulunan, bu boşluklar dışında 1000 karakter olan bir `PATCH /notes/{id}` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `text` alanı baştaki ve sondaki boşluklar olmadan 1000 karakterdir

#### Scenario: AC-notes-045 Olmayan ya da silinmiş notu düzenleme
- **GIVEN** verilen kimlikte bir not yok, çünkü hiç oluşturulmamış ya da daha önce silinmiş
- **WHEN** kullanıcı o kimlik için `text` alanı `ekmek al` olan bir `PATCH /notes/{id}` isteği gönderir
- **THEN** cevabın status'ü `404` olur
- **AND** cevabın `error` alanı `Not bulunamadı` olur
- **AND** o kimlik için `GET /notes/{id}` isteği `404` döner

#### Scenario: AC-notes-046 Ayrıştırılamayan gövdeyle düzenleme
- **GIVEN** kullanıcı `süt al` notunu oluşturmuş
- **WHEN** o not için gövdesi geçerli JSON olmayan bir `PATCH /notes/{id}` isteği gönderir
- **THEN** cevabın status'ü `400` olur
- **AND** cevabın `error` alanı `Geçersiz JSON` olur
- **AND** not kimliğiyle okunduğunda `text` alanı `süt al` olur

## MODIFIED Requirements

### Requirement: Not oluşturma ve okuma
Sistem, metni olan ve metni en çok 1000 karakter olan bir notu, `tags` alanı geçersiz değilse, kaydetmeli ve kimliğiyle geri verebilmelidir (SHALL). Daha uzun metinli notu kaydetmemelidir (SHALL NOT). Uzunluk, baştaki ve sondaki boşluklar atıldıktan sonra karakter olarak sayılır.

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

### Requirement: Bütün notları silme
Sistem, sorgu parametresi taşımayan `DELETE /notes` isteğinde kayıtlı bütün notları geri getirilemez biçimde silmeli ve silinen kimlikleri yeni notlara vermemelidir (SHALL). Sorgu parametresi taşıyan isteği reddetmeli ve hiçbir notu silmemelidir (SHALL).

#### Scenario: AC-notes-034 Bütün notlar silinir
- **GIVEN** kullanıcı iki not oluşturmuş
- **WHEN** `DELETE /notes` isteği gönderir
- **THEN** cevabın status'ü `204` olur
- **AND** cevabın gövdesi boştur
- **AND** `GET /notes` cevabının `notes` alanı boş bir listedir
- **AND** `GET /notes` cevabının `count` alanı `0` olur
- **AND** silinen her not için `GET /notes/{id}` isteği `404` döner

#### Scenario: AC-notes-035 Hiç not yokken toplu silme
- **GIVEN** kayıtlı hiç not yok
- **WHEN** kullanıcı `DELETE /notes` isteği gönderir
- **THEN** cevabın status'ü `204` olur
- **AND** cevabın gövdesi boştur

#### Scenario: AC-notes-036 Toplu silmeden sonra yeni not
- **GIVEN** kullanıcı bir not oluşturmuş ve ardından `DELETE /notes` ile bütün notları silmiş
- **WHEN** yeni bir not oluşturur
- **THEN** cevabın status'ü `201` olur
- **AND** yeni notun `id` değeri silinen notun `id` değerinden farklı olur
- **AND** `GET /notes` listesinde yalnızca yeni not yer alır

#### Scenario: AC-notes-037 Sorgu parametreli toplu silme reddedilir
- **GIVEN** kullanıcı `süt al` ve `fatura` notlarını oluşturmuş
- **WHEN** sırayla `DELETE /notes?q=süt` ve `DELETE /notes?q=` isteklerini gönderir
- **THEN** her isteğin status'ü `400` olur
- **AND** her cevabın `error` alanı `Toplu silme sorgu parametresi kabul etmez` olur
- **AND** iki not da `GET /notes` listesinde yer almaya devam eder

#### Scenario: AC-notes-038 Kimliği boş silme isteği hiçbir notu silmez
- **GIVEN** kullanıcı bir not oluşturmuş
- **WHEN** `DELETE /notes/` isteği gönderir
- **THEN** cevabın status'ü `404` olur
- **AND** not `GET /notes` listesinde yer almaya devam eder

## REMOVED Requirements

### Requirement: Not rengi
**Reason**: Not renkleri kullanılmıyor (issue #264).
**Migration**: `color` göndermeye devam eden istemcinin isteği kabul edilir, alan yok sayılır.

### Requirement: Notlarda arama
**Reason**: `AC-notes-028` renk davranışını anlatıyor ve kalkıyor.
**Migration**: Kalan senaryolar aynı ID'lerle `Metinde not arama` gereksinimine taşındı.

### Requirement: Not düzenleme
**Reason**: `AC-notes-041` renk davranışını anlatıyor ve kalkıyor.
**Migration**: Kalan senaryolar aynı ID'lerle `Not metnini değiştirme` gereksinimine taşındı.
