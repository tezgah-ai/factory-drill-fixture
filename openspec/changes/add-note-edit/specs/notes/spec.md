## ADDED Requirements

### Requirement: Not düzenleme
Sistem, var olan ve süresi dolmamış bir notun metnini `PATCH /notes/{id}` isteğinin `text` alanıyla değiştirmelidir (SHALL). Yeni metne not oluşturmadaki boşluk kırpma, boş metin ve 1000 karakter kuralları uygulanır; reddedilen istek notu değiştirmemelidir (SHALL NOT). Düzenleme notun kimliğini, rengini, listedeki sırasını ve silinme süresini değiştirmez.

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
- **THEN** `GET /notes` listesinde düzenlenen not ikinci nottan önce gelir
- **AND** `GET /notes` cevabının `count` değeri düzenlemeden önceki değere eşittir
- **AND** `GET /notes?q=ekmek` cevabının `notes` listesinde düzenlenen not yer alır
- **AND** `GET /notes?q=süt` cevabının `notes` listesinde düzenlenen not yer almaz

#### Scenario: AC-notes-041 Düzenleme rengi değiştirmez
- **GIVEN** kullanıcı `color` alanı `blue` olan bir not oluşturmuş
- **WHEN** o not için `text` alanı `yeni metin` ve `color` alanı `red` olan bir `PATCH /notes/{id}` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `color` alanı `blue` olur
- **AND** not kimliğiyle okunduğunda `color` alanı `blue` olur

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
