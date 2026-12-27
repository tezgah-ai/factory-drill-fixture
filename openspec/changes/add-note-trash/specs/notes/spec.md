## ADDED Requirements

### Requirement: Çöp kutusu
Sistem, `DELETE /notes/{id}` ve `DELETE /notes` ile silinen notları çöp kutusuna taşımalı ve `GET /trash` cevabının `notes` listesinde, son silinen önce olacak şekilde, eleman sayısını veren `count` alanıyla döndürmelidir (SHALL). Birlikte silinenlerde en yeni oluşturulan önce gelir. Çöp kutusundaki not, oluşturulmasının üzerinden 90 gün (90 × 24 saat) geçince kalıcı olarak silinmelidir (SHALL).

#### Scenario: AC-notes-076 Silinen not çöp kutusunda görünür
- **GIVEN** kullanıcı bir not oluşturmuş
- **WHEN** o notu `DELETE /notes/{id}` ile silip `GET /trash` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `notes` listesinde o not kendi `id` ve `text` değerleriyle yer alır
- **AND** cevabın `count` alanı `notes` listesinin eleman sayısına eşittir

#### Scenario: AC-notes-077 Son silinen en üstte
- **GIVEN** kullanıcı sırayla iki not oluşturmuş
- **WHEN** önce ikinci notu, sonra birinci notu silip `GET /trash` isteği gönderir
- **THEN** cevabın `notes` listesinde birinci not ikinci nottan önce gelir

#### Scenario: AC-notes-078 Toplu silinen notlar çöp kutusuna gider
- **GIVEN** kullanıcı sırayla iki not oluşturmuş
- **WHEN** `DELETE /notes` isteği gönderip ardından `GET /trash` isteği gönderir
- **THEN** cevabın `notes` listesinde iki not da yer alır
- **AND** ikinci oluşturulan not ilkinden önce gelir

#### Scenario: AC-notes-085 Çöp kutusundaki not indirilen dosyada yoktur
- **GIVEN** kullanıcı `süt al` ve `fatura öde` notlarını oluşturmuş ve `süt al` notunu silmiş
- **WHEN** `GET /notes/export` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `notes` listesinde `süt al` notu yer almaz
- **AND** cevabın `notes` listesinde `fatura öde` notu yer alır

### Requirement: Çöp kutusundan geri getirme
Sistem, `POST /trash/{id}/restore` isteğinde çöp kutusundaki notu aynı kimlik, metin, etiket ve sabitlikle geri getirmelidir (SHALL). Geri gelen not listede oluşturulma sırasındaki yerini alır ve silinme süresi değişmez. Çöp kutusunda olmayan kimlik için `404` döndürmelidir (SHALL).

#### Scenario: AC-notes-079 Silinen notu geri getirme
- **GIVEN** kullanıcı `süt al` notunu oluşturup silmiş
- **WHEN** o not için `POST /trash/{id}/restore` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `id` alanı silinen notun kimliğidir
- **AND** cevabın `text` alanı `süt al` olur
- **AND** not `GET /notes/{id}` ile `süt al` metniyle okunur
- **AND** not `GET /notes` listesinde yer alır
- **AND** not `GET /trash` listesinde yer almaz

#### Scenario: AC-notes-080 Etiket ve sabitlik korunur
- **GIVEN** kullanıcı `tags` alanı `["ev"]` olan bir not oluşturup sabitlemiş ve silmiş
- **WHEN** o notu geri getirir
- **THEN** cevabın `tags` alanı `["ev"]` olur
- **AND** cevabın `pinned` alanı `true` olur

#### Scenario: AC-notes-081 Geri gelen not eski sırasını alır
- **GIVEN** kullanıcı sırayla iki not oluşturmuş ve birinciyi silmiş
- **WHEN** birinci notu geri getirip `GET /notes` isteği gönderir
- **THEN** cevabın `notes` listesinde ikinci not birinci nottan önce gelir

#### Scenario: AC-notes-082 Toplu silinen notu geri getirme
- **GIVEN** kullanıcı iki not oluşturmuş ve `DELETE /notes` ile bütün notları silmiş
- **WHEN** birinci not için `POST /trash/{id}/restore` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** birinci not `GET /notes` listesinde yer alır
- **AND** ikinci not `GET /trash` listesinde kalır

#### Scenario: AC-notes-083 Çöp kutusunda olmayan notu geri getirme
- **GIVEN** biri hiç oluşturulmamış, biri hiç silinmemiş, biri de silinip geri getirilmiş üç kimlik var
- **WHEN** kullanıcı her biri için `POST /trash/{id}/restore` isteği gönderir
- **THEN** her isteğin status'ü `404` olur
- **AND** her cevabın `error` alanı `Not bulunamadı` olur
- **AND** var olan iki not `GET /notes` listesinde birer kez yer alır

#### Scenario: AC-notes-084 Çöp kutusundaki not değiştirilemez
- **GIVEN** kullanıcı `süt al` notunu oluşturup silmiş
- **WHEN** o not için `text` alanı `ekmek al` olan bir `PATCH /notes/{id}` isteği gönderir ve ardından notu geri getirir
- **THEN** `PATCH` isteğinin status'ü `404` olur
- **AND** geri getirme cevabının `text` alanı `süt al` olur

## MODIFIED Requirements

### Requirement: Bütün notları silme
Sistem, sorgu parametresi taşımayan `DELETE /notes` isteğinde kayıtlı bütün notları silip çöp kutusuna taşımalı ve silinen kimlikleri yeni notlara vermemelidir (SHALL). Sorgu parametresi taşıyan isteği reddetmeli ve hiçbir notu silmemelidir (SHALL).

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
