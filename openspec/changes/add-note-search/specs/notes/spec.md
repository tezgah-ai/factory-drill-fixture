## ADDED Requirements

### Requirement: Notlarda arama
Sistem, `GET /notes/search?q=<metin>` çağrısına 200 status'ü ve `notes` alanında, metni `q` değerini içeren notları `{"id", "text"}` biçiminde, artan `id` sırasıyla içeren bir gövde döndürmelidir (SHALL). Eşleşme büyük-küçük harf ayrımı yapmamalıdır (MUST). Silinen notlar sonuçta yer almamalıdır (MUST).

#### Scenario: AC-notes-022 Büyük-küçük harfe duyarsız eşleşme
- **GIVEN** API çalışıyor ve metni `Fabrika Raporu` olan bir not var
- **WHEN** kullanıcı `GET /notes/search?q=rapor` çağırır
- **THEN** yanıt status'ü 200 olur
- **AND** `notes` listesinde o notun `id` ve `text` (`Fabrika Raporu`) değerleri bulunur

#### Scenario: AC-notes-023 Eşleşmeyen not sonuçta yer almaz
- **GIVEN** API çalışıyor ve metni `Fabrika Raporu` olan ile metni `Alışveriş listesi` olan iki not var
- **WHEN** kullanıcı `GET /notes/search?q=rapor` çağırır
- **THEN** `notes` listesinde metni `Alışveriş listesi` olan notun `id` değeri bulunmaz

#### Scenario: AC-notes-024 Eşleşen notlar artan id sırasıyla döner
- **GIVEN** API çalışıyor ve sırasıyla metni `rapor bir` ve `rapor iki` olan iki not oluşturulmuş
- **WHEN** kullanıcı `GET /notes/search?q=rapor` çağırır
- **THEN** yanıt status'ü 200 olur
- **AND** `notes` listesinde önce `rapor bir`, sonra `rapor iki` notu gelir

#### Scenario: AC-notes-025 Silinen not aramada görünmez
- **GIVEN** API çalışıyor ve metni `Fabrika Raporu` olan bir not oluşturulmuş ve `DELETE /notes/{id}` ile silinmiş
- **WHEN** kullanıcı `GET /notes/search?q=rapor` çağırır
- **THEN** `notes` listesinde silinen notun `id` değeri bulunmaz

### Requirement: Eşleşmeyen aramada boş liste
Sistem, hiçbir notla eşleşmeyen bir `q` için 200 status'ü ve `{"notes": []}` gövdesi döndürmelidir (SHALL).

#### Scenario: AC-notes-026 Eşleşme yok
- **GIVEN** API çalışıyor ve hiçbir notun metni `zzz-yok` içermiyor
- **WHEN** kullanıcı `GET /notes/search?q=zzz-yok` çağırır
- **THEN** yanıt status'ü 200 olur
- **AND** yanıt gövdesi `{"notes": []}` olur

### Requirement: Eksik ya da boş arama metni reddi
Sistem, `q` verilmediğinde, boş olduğunda ya da yalnızca boşluktan oluştuğunda 400 status'ü ve mevcut hata biçimini (`error` alanı) döndürmelidir (SHALL).

#### Scenario: AC-notes-027 q verilmedi
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `q` parametresi olmadan `GET /notes/search` çağırır
- **THEN** yanıt status'ü 400 olur
- **AND** yanıt gövdesinde `error` alanı bulunur

#### Scenario: AC-notes-028 q boş ya da yalnızca boşluk
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `GET /notes/search?q=` ya da `GET /notes/search?q=%20%20` çağırır
- **THEN** yanıt status'ü 400 olur
- **AND** yanıt gövdesinde `error` alanı bulunur
