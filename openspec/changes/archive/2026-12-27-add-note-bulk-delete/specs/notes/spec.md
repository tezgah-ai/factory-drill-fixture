## ADDED Requirements

### Requirement: Bütün notları silme
Sistem, sorgu parametresi taşımayan `DELETE /notes` isteğinde kayıtlı bütün notları geri getirilemez biçimde silmeli ve silinen kimlikleri yeni notlara vermemelidir (SHALL). Sorgu parametresi taşıyan isteği reddetmeli ve hiçbir notu silmemelidir (SHALL).

#### Scenario: AC-notes-034 Bütün notlar silinir
- **GIVEN** kullanıcı biri renkli olan iki not oluşturmuş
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
