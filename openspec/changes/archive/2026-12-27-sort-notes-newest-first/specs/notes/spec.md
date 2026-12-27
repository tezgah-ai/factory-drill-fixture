## MODIFIED Requirements

### Requirement: Notları listeleme
Sistem, arama ifadesi ve etiket verilmediğinde süresi dolmamış bütün kayıtlı notları oluşturulma sırasıyla, en yenisi önce olacak şekilde listelemelidir (SHALL). Oluşturulmasının üzerinden 30 gün (30 × 24 saat) geçen notu kendiliğinden ve geri getirilemez biçimde silmelidir (SHALL); süresi dolan not, okuma ve silme isteklerinde hiç var olmayan not gibi cevaplanır. Okumak süreyi uzatmaz.

#### Scenario: AC-notes-003 Oluşturulan notlar listelenir
- **GIVEN** kullanıcı sırayla iki not oluşturmuş
- **WHEN** `GET /notes` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `notes` alanındaki listede iki not da kendi `id` ve `text` değerleriyle yer alır
- **AND** listede ikinci oluşturulan not ilkinden önce gelir

#### Scenario: AC-notes-004 Hiç not yokken liste
- **GIVEN** kayıtlı hiç not yok
- **WHEN** kullanıcı `GET /notes` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `notes` alanı boş bir listedir

### Requirement: Notlarda arama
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

#### Scenario: AC-notes-028 Arama sonucunda renk korunur, renkte arama yapılmaz
- **GIVEN** kullanıcı `color` alanı `blue` olan `süt al` notunu oluşturmuş
- **WHEN** sırayla `q=süt` ve `q=blue` ile `GET /notes` istekleri gönderir
- **THEN** `q=süt` cevabındaki notun `color` alanı `blue` olur
- **AND** `q=blue` cevabının `notes` alanı boş bir listedir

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
- **THEN** `GET /notes` listesinde düzenlenen not ikinci nottan sonra gelir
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

### Requirement: Etikete göre bulma
Sistem, `GET /notes` isteğinde boş olmayan bir `tag` parametresi verildiğinde yalnızca süresi dolmamış ve o etiketi taşıyan notları en yenisi önce olacak şekilde listelemelidir (SHALL). Etiketin tamamı eşleşmelidir; ifadenin kenar boşlukları atılır ve aramadaki harf eşitliği uygulanır. `q` de verilirse not iki koşula da uymalıdır.

#### Scenario: AC-notes-054 Yalnızca etiketi taşıyan notlar listelenir
- **GIVEN** kullanıcı başka hiçbir notta olmayan bir etiketle iki not, ayrıca etiketsiz bir not ve başka etiketli bir not oluşturmuş
- **WHEN** o etiketi `tag` parametresinde vererek `GET /notes` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `notes` listesinde yalnızca o etiketi taşıyan iki not, en yenisi önce olacak şekilde yer alır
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
