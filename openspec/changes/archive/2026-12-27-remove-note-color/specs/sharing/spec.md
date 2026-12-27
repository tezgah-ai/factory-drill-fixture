## ADDED Requirements

### Requirement: Paylaşım linkinden yalnızca metni okuma
Sistem, geçerli bir paylaşım adresine gelen `GET` isteğinde yalnızca o notun `text` alanını döndürmelidir (SHALL). Not silinmiş, süresi dolmuş ya da adres tanınmıyorsa `404` döndürmelidir (SHALL). Paylaşım adresi notu değiştirmeye ya da silmeye izin vermemelidir (SHALL NOT).

#### Scenario: AC-sharing-005 Linkten notu okuma
- **GIVEN** kullanıcı `color` alanı `blue` gönderilerek oluşturulan `süt al` notu için paylaşım linki oluşturmuş
- **WHEN** arkadaşı cevaptaki `path` adresine `GET` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `text` alanı `süt al` olur
- **AND** cevapta `color` alanı yoktur
- **AND** cevapta `id` alanı yoktur

#### Scenario: AC-sharing-007 Silinen notun linki çalışmaz
- **GIVEN** kullanıcı bir not için paylaşım linki oluşturmuş ve notu `DELETE /notes/{id}` ile silmiş
- **WHEN** ardından yeni bir not oluşturulur ve eski paylaşım adresine `GET` isteği gönderilir
- **THEN** cevabın status'ü `404` olur
- **AND** cevabın `error` alanı `Not bulunamadı` olur

#### Scenario: AC-sharing-008 Toplu silmeden sonra link çalışmaz
- **GIVEN** kullanıcı bir not için paylaşım linki oluşturmuş ve `DELETE /notes` ile bütün notları silmiş
- **WHEN** eski paylaşım adresine `GET` isteği gönderilir
- **THEN** cevabın status'ü `404` olur
- **AND** cevabın `error` alanı `Not bulunamadı` olur

#### Scenario: AC-sharing-009 Tanınmayan link
- **GIVEN** hiçbir nota ait olmayan bir paylaşım adresi
- **WHEN** o adrese `GET` isteği gönderilir
- **THEN** cevabın status'ü `404` olur
- **AND** cevabın `error` alanı `Not bulunamadı` olur

#### Scenario: AC-sharing-010 Link yalnızca okumaya yarar
- **GIVEN** kullanıcı `süt al` notu için paylaşım linki oluşturmuş
- **WHEN** paylaşım adresine `text` alanı `ekmek al` olan bir `PATCH` isteği ve ardından bir `DELETE` isteği gönderilir
- **THEN** iki isteğin de status'ü `404` olur
- **AND** paylaşım adresine gönderilen `GET` cevabının `text` alanı `süt al` olur

## REMOVED Requirements

### Requirement: Paylaşım linkinden not okuma
**Reason**: Not rengi kalkıyor; `AC-sharing-006` yalnızca renksiz notu anlatıyor.
**Migration**: Kalan senaryolar aynı ID'lerle `Paylaşım linkinden yalnızca metni okuma` gereksinimine taşındı.
