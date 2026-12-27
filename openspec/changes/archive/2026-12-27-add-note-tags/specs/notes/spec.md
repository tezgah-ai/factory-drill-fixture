## ADDED Requirements

### Requirement: Not etiketleri
Sistem, not oluştururken isteğe bağlı `tags` listesindeki en çok 10 etiketi notla saklamalı ve döndürmelidir (SHALL). Etiket, kenar boşlukları atıldıktan sonra 1-30 karakterlik metindir. Aramadaki harf eşitliğine göre aynı olan etiketlerden ilki kalır; sıra korunur. `tags` yoksa, `null` ya da boş listeyse not etiketsizdir. Kurala uymayan notu kaydetmemelidir (SHALL NOT). Not düzenleme etiketleri değiştirmez.

#### Scenario: AC-notes-047 Etiketli not oluşturma ve okuma
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `tags` alanı `["iş", "acil"]` olan bir not oluşturur
- **THEN** cevabın status'ü `201` olur
- **AND** cevabın `tags` alanı `["iş", "acil"]` olur
- **AND** not kimliğiyle okunduğunda `tags` alanı `["iş", "acil"]` olur
- **AND** `GET /notes` listesindeki o notun `tags` alanı `["iş", "acil"]` olur

#### Scenario: AC-notes-048 Etiketsiz not
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `tags` alanı olmayan, `tags` alanı `null` olan ve `tags` alanı `[]` olan birer not oluşturur
- **THEN** üç isteğin de status'ü `201` olur
- **AND** hiçbir cevapta `tags` alanı yoktur
- **AND** notlar kimlikleriyle okunduğunda cevaplarda `tags` alanı yoktur

#### Scenario: AC-notes-049 Kenar boşlukları atılır ve yinelenen etiket teke iner
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `tags` alanı `[" İş ", "iş", "ev"]` olan bir not oluşturur
- **THEN** cevabın status'ü `201` olur
- **AND** cevabın `tags` alanı `["İş", "ev"]` olur

#### Scenario: AC-notes-050 Geçersiz etiket alanı
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `tags` alanı `"iş"`, `5`, `{}`, `[5]`, `[null]`, `[""]` ya da `["ev", "   "]` olan not oluşturma istekleri gönderir
- **THEN** her isteğin status'ü `400` olur
- **AND** her cevabın `error` alanı `Etiketler boş olmayan metinlerden oluşan bir liste olmalı` olur
- **AND** gönderilen metinler `GET /notes` listesinde yer almaz

#### Scenario: AC-notes-051 Sınırdaki etiketler kabul edilir
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı her biri 30 karakter olan 10 farklı etiketle bir not oluşturur
- **THEN** cevabın status'ü `201` olur
- **AND** cevabın `tags` alanı gönderilen 10 etiketin aynısıdır

#### Scenario: AC-notes-052 30 karakterden uzun etiket
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı 31 karakterlik bir etiketle not oluşturmak ister
- **THEN** cevabın status'ü `400` olur
- **AND** cevabın `error` alanı `Etiket en fazla 30 karakter olabilir` olur
- **AND** gönderilen metin `GET /notes` listesinde yer almaz

#### Scenario: AC-notes-053 10'dan fazla etiket
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı 11 farklı etiketle not oluşturmak ister
- **THEN** cevabın status'ü `400` olur
- **AND** cevabın `error` alanı `Bir notta en fazla 10 etiket olabilir` olur
- **AND** gönderilen metin `GET /notes` listesinde yer almaz

#### Scenario: AC-notes-059 Metin düzenleme etiketleri değiştirmez
- **GIVEN** kullanıcı `tags` alanı `["ev"]` olan bir not oluşturmuş
- **WHEN** o not için `text` alanı `ekmek al` ve `tags` alanı `["iş"]` olan bir `PATCH /notes/{id}` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `tags` alanı `["ev"]` olur
- **AND** not kimliğiyle okunduğunda `tags` alanı `["ev"]` olur
- **AND** `GET /notes?tag=ev` cevabının `notes` listesinde o not yer alır

### Requirement: Etikete göre bulma
Sistem, `GET /notes` isteğinde boş olmayan bir `tag` parametresi verildiğinde yalnızca süresi dolmamış ve o etiketi taşıyan notları oluşturulma sırasıyla listelemelidir (SHALL). Etiketin tamamı eşleşmelidir; ifadenin kenar boşlukları atılır ve aramadaki harf eşitliği uygulanır. `q` de verilirse not iki koşula da uymalıdır.

#### Scenario: AC-notes-054 Yalnızca etiketi taşıyan notlar listelenir
- **GIVEN** kullanıcı başka hiçbir notta olmayan bir etiketle iki not, ayrıca etiketsiz bir not ve başka etiketli bir not oluşturmuş
- **WHEN** o etiketi `tag` parametresinde vererek `GET /notes` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `notes` listesinde yalnızca o etiketi taşıyan iki not, oluşturulma sırasıyla yer alır
- **AND** cevabın `count` alanı `2` olur

#### Scenario: AC-notes-055 Etikette harf ayrımı ve kenar boşluğu
- **GIVEN** kullanıcı `İş` etiketli bir not oluşturmuş
- **WHEN** `tag` değeri başında ve sonunda boşluk olan `ış` ifadesiyle `GET /notes` isteği gönderir
- **THEN** cevabın `notes` listesinde o not yer alır
- **AND** notun `tags` alanındaki etiket `İş` olarak döner

#### Scenario: AC-notes-056 Etiketin yalnızca tamamı eşleşir
- **GIVEN** kullanıcı metni `alışveriş listesi` olan ve `evrak` etiketli bir not oluşturmuş
- **WHEN** sırayla `tag=ev` ve `tag=alışveriş` ile `GET /notes` istekleri gönderir
- **THEN** her isteğin status'ü `200` olur
- **AND** her cevabın `notes` alanı boş bir listedir

#### Scenario: AC-notes-057 Etiket ve arama birlikte
- **GIVEN** kullanıcı `ev` etiketli `süt al`, `ev` etiketli `fatura öde` ve `iş` etiketli `süt raporu` notlarını oluşturmuş
- **WHEN** `GET /notes?tag=ev&q=süt` isteği gönderir
- **THEN** cevabın `notes` listesinde `süt al` notu yer alır
- **AND** `fatura öde` ve `süt raporu` notları listede yer almaz

#### Scenario: AC-notes-058 Boş etiket parametresi bütün notları verir
- **GIVEN** kullanıcı biri etiketli, biri etiketsiz iki not oluşturmuş
- **WHEN** sırayla `tag` değeri boş ve yalnızca boşluk olan `GET /notes` istekleri gönderir
- **THEN** her isteğin status'ü `200` olur
- **AND** her cevabın `notes` listesinde iki not da yer alır

## MODIFIED Requirements

### Requirement: Not oluşturma ve okuma
Sistem, metni olan ve metni en çok 1000 karakter olan bir notu, `color` ve `tags` alanları geçersiz değilse, kaydetmeli ve kimliğiyle geri verebilmelidir (SHALL). Daha uzun metinli notu kaydetmemelidir (SHALL NOT). Uzunluk, baştaki ve sondaki boşluklar atıldıktan sonra karakter olarak sayılır.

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

### Requirement: Notları listeleme
Sistem, arama ifadesi ve etiket verilmediğinde süresi dolmamış bütün kayıtlı notları oluşturulma sırasıyla, en eskisi önce olacak şekilde listelemelidir (SHALL). Oluşturulmasının üzerinden 30 gün (30 × 24 saat) geçen notu kendiliğinden ve geri getirilemez biçimde silmelidir (SHALL); süresi dolan not, okuma ve silme isteklerinde hiç var olmayan not gibi cevaplanır. Okumak süreyi uzatmaz.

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
