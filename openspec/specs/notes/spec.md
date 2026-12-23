# notes Specification

## Purpose
Kullanıcı kısa metin notları oluşturur ve oluşturduğu notu kimliğiyle geri okur. Fixture'ın başlangıç capability'sidir.

## Requirements

### Requirement: Not oluşturma ve okuma
Sistem, metni olan bir notu kaydetmeli ve kimliğiyle geri verebilmelidir (SHALL).

#### Scenario: AC-notes-001 Not oluşturma ve okuma
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı metni olan bir not oluşturur
- **THEN** not oluşturulur ve bir kimlik alır
- **AND** not bu kimlikle aynı metinle geri okunur

### Requirement: Boş not reddi
Sistem, metni boş olan bir notu kaydetmemelidir (SHALL).

#### Scenario: AC-notes-002 Boş metin
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı yalnızca boşluktan oluşan bir metinle not oluşturmak ister
- **THEN** istek hata ile reddedilir
- **AND** not oluşturulmaz

### Requirement: Not silme
Sistem, var olan bir notu kimliğiyle kalıcı olarak silebilmelidir (SHALL). Silme geri alınamaz.

#### Scenario: AC-notes-003 Var olan notu silme
- **GIVEN** API çalışıyor ve kimliği bilinen bir not var
- **WHEN** kullanıcı `DELETE /notes/{id}` çağırır
- **THEN** yanıt status'ü 200 olur
- **AND** yanıt gövdesi `{"deleted": true}` olur

#### Scenario: AC-notes-004 Silinen not okunamaz
- **GIVEN** API çalışıyor ve bir not silinmiş
- **WHEN** kullanıcı silinen notun kimliğiyle `GET /notes/{id}` çağırır
- **THEN** yanıt status'ü 404 olur

### Requirement: Olmayan notu silme hatası
Sistem, olmayan ya da daha önce silinmiş bir notun silinmesi istendiğinde 404 ve mevcut hata biçimini (`error` alanı) döndürmelidir (SHALL).

#### Scenario: AC-notes-005 Olmayan not silme
- **GIVEN** API çalışıyor ve verilen kimlikte not yok
- **WHEN** kullanıcı `DELETE /notes/{id}` çağırır
- **THEN** yanıt status'ü 404 olur
- **AND** yanıt gövdesinde `error` alanı bulunur

#### Scenario: AC-notes-006 Aynı notu iki kez silme
- **GIVEN** API çalışıyor ve bir not başarıyla silinmiş
- **WHEN** kullanıcı aynı kimlikle `DELETE /notes/{id}` çağırır
- **THEN** yanıt status'ü 404 olur
- **AND** yanıt gövdesinde `error` alanı bulunur

### Requirement: Not güncelleme
Sistem, var olan bir notun metnini kimliğini değiştirmeden güncelleyebilmelidir (SHALL).

#### Scenario: AC-notes-007 Var olan notu güncelleme
- **GIVEN** API çalışıyor ve kimliği bilinen bir not var
- **WHEN** kullanıcı `PUT /notes/{id}` çağırır ve gövdede yeni bir `text` gönderir
- **THEN** yanıt status'ü 200 olur
- **AND** yanıt gövdesindeki `id` değeri notun mevcut kimliğiyle aynı olur
- **AND** yanıt gövdesindeki `text` değeri gönderilen yeni metin olur

#### Scenario: AC-notes-008 Güncel hâl okunur
- **GIVEN** API çalışıyor ve bir notun metni `PUT /notes/{id}` ile güncellenmiş
- **WHEN** kullanıcı aynı kimlikle `GET /notes/{id}` çağırır
- **THEN** yanıt status'ü 200 olur
- **AND** yanıt gövdesindeki `text` değeri güncellenen metin olur

### Requirement: Olmayan notu güncelleme hatası
Sistem, olmayan ya da silinmiş bir notun güncellenmesi istendiğinde 404 ve mevcut hata biçimini (`error` alanı) döndürmelidir (SHALL).

#### Scenario: AC-notes-009 Olmayan not güncelleme
- **GIVEN** API çalışıyor ve verilen kimlikte not yok
- **WHEN** kullanıcı geçerli bir `text` ile `PUT /notes/{id}` çağırır
- **THEN** yanıt status'ü 404 olur
- **AND** yanıt gövdesinde `error` alanı bulunur

### Requirement: Boş metinle güncelleme reddi
Sistem, not eklemedeki doğrulamayla aynı kuralla, boş ya da yalnızca boşluktan oluşan bir metinle güncellemeyi reddetmeli ve mevcut notu değiştirmemelidir (SHALL).

#### Scenario: AC-notes-010 Boş metinle güncelleme
- **GIVEN** API çalışıyor ve kimliği bilinen bir not var
- **WHEN** kullanıcı `PUT /notes/{id}` çağırır ve `text` değeri yalnızca boşluktan oluşur
- **THEN** yanıt status'ü 400 olur
- **AND** yanıt gövdesinde `error` alanı bulunur

#### Scenario: AC-notes-011 Reddedilen güncelleme notu değiştirmez
- **GIVEN** API çalışıyor ve kimliği bilinen bir not var
- **WHEN** kullanıcı boş metinle `PUT /notes/{id}` çağırır, ardından aynı kimlikle `GET /notes/{id}` çağırır
- **THEN** `GET` yanıtındaki `text` değeri notun önceki metni olur

### Requirement: Not sayısı
Sistem, `GET /notes/count` çağrısına 200 status'ü ve yalnızca `count` alanı içeren, kayıtlı not adedini veren bir gövde döndürmelidir (SHALL).

#### Scenario: AC-notes-012 Hiç not yokken sayı
- **GIVEN** API çalışıyor ve kayıtlı hiç not yok
- **WHEN** kullanıcı `GET /notes/count` çağırır
- **THEN** yanıt status'ü 200 olur
- **AND** yanıt gövdesi `{"count": 0}` olur

#### Scenario: AC-notes-013 Not eklenince sayı artar
- **GIVEN** API çalışıyor ve `GET /notes/count` yanıtındaki `count` değeri N
- **WHEN** kullanıcı metni olan bir not oluşturur ve ardından `GET /notes/count` çağırır
- **THEN** yanıt gövdesindeki `count` değeri N + 1 olur
- **AND** yanıt gövdesinde `count` dışında alan bulunmaz

#### Scenario: AC-notes-014 Not silinince sayı azalır
- **GIVEN** API çalışıyor ve en az bir not var; `GET /notes/count` yanıtındaki `count` değeri N
- **WHEN** kullanıcı bir notu `DELETE /notes/{id}` ile siler ve ardından `GET /notes/count` çağırır
- **THEN** yanıt gövdesindeki `count` değeri N - 1 olur

### Requirement: Notları listeleme
Sistem, `GET /notes` çağrısına 200 status'ü ve `notes` alanında kayıtlı bütün notları `{"id", "text"}` biçiminde, artan `id` sırasıyla içeren bir gövde döndürmelidir (SHALL). Silinen notlar listede yer almamalıdır (MUST).

#### Scenario: AC-notes-015 Hiç not yokken liste
- **GIVEN** API çalışıyor ve kayıtlı hiç not yok
- **WHEN** kullanıcı `GET /notes` çağırır
- **THEN** yanıt status'ü 200 olur
- **AND** yanıt gövdesi `{"notes": []}` olur

#### Scenario: AC-notes-016 Notlar artan id sırasıyla listelenir
- **GIVEN** API çalışıyor ve sırasıyla iki not oluşturulmuş
- **WHEN** kullanıcı `GET /notes` çağırır
- **THEN** yanıt status'ü 200 olur
- **AND** `notes` listesinde her iki not `id` ve `text` alanlarıyla bulunur ve önce oluşturulan not önce gelir

#### Scenario: AC-notes-017 Silinen not listede görünmez
- **GIVEN** API çalışıyor ve iki not oluşturulmuş, biri `DELETE /notes/{id}` ile silinmiş
- **WHEN** kullanıcı `GET /notes` çağırır
- **THEN** `notes` listesinde silinen notun `id` değeri bulunmaz
- **AND** `notes` listesinde silinmeyen not bulunur

### Requirement: Not kelime sayısı
Sistem, `GET /notes/{id}/words` çağrısına, not varsa 200 status'ü ve yalnızca `words` alanında notun kelime adedini içeren bir gövde döndürmelidir (SHALL). Kelime, boşluk karakterleriyle ayrılmış boş olmayan parçadır; kelimeler arasındaki boşluk sayısı sonucu değiştirmemelidir (MUST).

#### Scenario: AC-notes-018 Kelime sayısı
- **GIVEN** API çalışıyor ve metni `bir iki üç` olan bir not var
- **WHEN** kullanıcı `GET /notes/{id}/words` çağırır
- **THEN** yanıt status'ü 200 olur
- **AND** yanıt gövdesi `{"words": 3}` olur

#### Scenario: AC-notes-019 Birden çok boşluk sayıyı değiştirmez
- **GIVEN** API çalışıyor ve metni `bir   iki` (kelimeler arasında üç boşluk) olan bir not var
- **WHEN** kullanıcı `GET /notes/{id}/words` çağırır
- **THEN** yanıt status'ü 200 olur
- **AND** yanıt gövdesi `{"words": 2}` olur

#### Scenario: AC-notes-020 Tek kelimelik not
- **GIVEN** API çalışıyor ve metni `merhaba` olan bir not var
- **WHEN** kullanıcı `GET /notes/{id}/words` çağırır
- **THEN** yanıt gövdesi `{"words": 1}` olur

### Requirement: Olmayan notun kelime sayısı hatası
Sistem, olmayan ya da silinmiş bir notun kelime sayısı istendiğinde 404 ve mevcut hata biçimini (`error` alanı) döndürmelidir (SHALL).

#### Scenario: AC-notes-021 Olmayan not
- **GIVEN** API çalışıyor ve verilen kimlikte not yok
- **WHEN** kullanıcı `GET /notes/{id}/words` çağırır
- **THEN** yanıt status'ü 404 olur
- **AND** yanıt gövdesinde `error` alanı bulunur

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

### Requirement: Notun ters metni
Sistem, `GET /notes/{id}/reverse` çağrısına, not varsa 200 status'ü ve yalnızca `text` alanında notun metnini karakter karakter ters çevrilmiş hâliyle içeren bir gövde döndürmelidir (SHALL).

#### Scenario: AC-notes-029 Metnin ters çevrilmesi
- **GIVEN** API çalışıyor ve metni `abc` olan bir not var
- **WHEN** kullanıcı `GET /notes/{id}/reverse` çağırır
- **THEN** yanıt status'ü 200 olur
- **AND** yanıt gövdesi `{"text": "cba"}` olur

#### Scenario: AC-notes-030 Birden çok kelime ve boşluk
- **GIVEN** API çalışıyor ve metni `bir iki` olan bir not var
- **WHEN** kullanıcı `GET /notes/{id}/reverse` çağırır
- **THEN** yanıt gövdesi `{"text": "iki rib"}` olur

#### Scenario: AC-notes-031 Tek karakterli not
- **GIVEN** API çalışıyor ve metni `a` olan bir not var
- **WHEN** kullanıcı `GET /notes/{id}/reverse` çağırır
- **THEN** yanıt gövdesi `{"text": "a"}` olur

### Requirement: Ters çevirme notu değiştirmez
Sistem, ters metin isteği sonrasında saklanan notun metnini değiştirmemelidir (MUST).

#### Scenario: AC-notes-032 Saklanan not aynı kalır
- **GIVEN** API çalışıyor ve metni `abc` olan bir not var
- **WHEN** kullanıcı `GET /notes/{id}/reverse` çağırır, ardından aynı kimlikle `GET /notes/{id}` çağırır
- **THEN** `GET /notes/{id}` yanıtındaki `text` değeri `abc` olur

### Requirement: Olmayan notun ters metni hatası
Sistem, olmayan ya da silinmiş bir notun ters metni istendiğinde 404 ve mevcut hata biçimini (`error` alanı) döndürmelidir (SHALL).

#### Scenario: AC-notes-033 Olmayan not
- **GIVEN** API çalışıyor ve verilen kimlikte not yok
- **WHEN** kullanıcı `GET /notes/{id}/reverse` çağırır
- **THEN** yanıt status'ü 404 olur
- **AND** yanıt gövdesinde `error` alanı bulunur
