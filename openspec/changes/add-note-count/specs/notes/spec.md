## ADDED Requirements

### Requirement: Not sayısı
Sistem, `GET /notes` cevabında, aynı cevaptaki `notes` listesinin eleman sayısını tam sayı `count` alanında döndürmelidir (SHALL).

#### Scenario: AC-notes-029 Listede not sayısı
- **GIVEN** kullanıcı iki not oluşturmuş
- **WHEN** `GET /notes` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `count` alanı `notes` listesinin eleman sayısına eşit bir tam sayıdır

#### Scenario: AC-notes-030 Hiç not yokken sayı
- **GIVEN** kayıtlı hiç not yok
- **WHEN** kullanıcı `GET /notes` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `count` alanı `0` olur

#### Scenario: AC-notes-031 Yeni not sayıyı artırır
- **GIVEN** kullanıcı `GET /notes` cevabındaki `count` değerini okumuş
- **WHEN** bir not oluşturup `GET /notes` isteğini yeniden gönderir
- **THEN** cevabın `count` alanı önceki değerden 1 fazla olur

#### Scenario: AC-notes-032 Silinen not sayılmaz
- **GIVEN** kullanıcı bir not oluşturmuş ve `GET /notes` cevabındaki `count` değerini okumuş
- **WHEN** o notu silip `GET /notes` isteğini yeniden gönderir
- **THEN** cevabın `count` alanı önceki değerden 1 eksik olur

#### Scenario: AC-notes-033 Aramada eşleşen not sayısı
- **GIVEN** kullanıcı, başka hiçbir notta geçmeyen bir ifadeyi taşıyan iki not ve bu ifadeyi taşımayan bir not oluşturmuş
- **WHEN** o ifadeyi `q` parametresinde vererek `GET /notes` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `count` alanı `2` olur
