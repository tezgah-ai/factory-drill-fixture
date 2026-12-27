## ADDED Requirements

### Requirement: Bütün notları indirme
Sistem, `GET /notes/export` isteğinde süresi dolmamış bütün notları `notlar.json` adlı indirilebilir tek bir JSON dosyası olarak vermelidir (SHALL). Dosya, parametresiz `GET /notes` cevabıyla aynı `notes` ve `count` içeriğini taşır. Sorgu parametreleri sonucu daraltmaz. İndirme notları değiştirmez.

#### Scenario: AC-notes-072 Bütün notlar tek dosyada iner
- **GIVEN** kullanıcı sırayla `ev` etiketli `süt al` ve `fatura öde` notlarını oluşturmuş ve `süt al` notunu sabitlemiş
- **WHEN** `GET /notes/export` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `Content-Type` header'ı `application/json; charset=utf-8` olur
- **AND** cevabın `Content-Disposition` header'ı `attachment; filename="notlar.json"` olur
- **AND** cevabın `notes` ve `count` alanları aynı andaki `GET /notes` cevabındakilerle aynıdır

#### Scenario: AC-notes-073 Hiç not yokken indirme
- **GIVEN** kayıtlı hiç not yok
- **WHEN** kullanıcı `GET /notes/export` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `Content-Disposition` header'ı `attachment; filename="notlar.json"` olur
- **AND** cevabın `notes` alanı boş bir listedir
- **AND** cevabın `count` alanı `0` olur

#### Scenario: AC-notes-074 Arama ve etiket parametreleri indirmeyi daraltmaz
- **GIVEN** kullanıcı `ev` etiketli `süt al` notunu ve etiketsiz `fatura öde` notunu oluşturmuş
- **WHEN** `GET /notes/export?q=süt&tag=ev` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `notes` listesinde iki not da yer alır

#### Scenario: AC-notes-075 İndirilen dosyada paylaşım linki yoktur
- **GIVEN** kullanıcı bir not oluşturmuş ve o not için paylaşım linki oluşturmuş
- **WHEN** `GET /notes/export` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın gövdesinde paylaşım anahtarı geçmez
