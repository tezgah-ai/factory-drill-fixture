## ADDED Requirements

### Requirement: Not sabitleme
Sistem, var olan ve süresi dolmamış bir notu `POST /notes/{id}/pin` isteğiyle sabitlemeli, `DELETE /notes/{id}/pin` isteğiyle sabitliğini kaldırmalıdır (SHALL). Sabit not, not cevaplarında `pinned: true` taşır; sabit olmayan notta `pinned` alanı yoktur. Sabit not sayısında sınır yoktur. Metin düzenleme sabitliği değiştirmez.

#### Scenario: AC-notes-060 Not sabitleme
- **GIVEN** kullanıcı bir not oluşturmuş
- **WHEN** o not için `POST /notes/{id}/pin` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `pinned` alanı `true` olur
- **AND** not kimliğiyle okunduğunda `pinned` alanı `true` olur

#### Scenario: AC-notes-061 Sabit not listenin en üstünde
- **GIVEN** kullanıcı sırayla `süt al`, `fatura öde` ve `toplantı` notlarını oluşturmuş
- **WHEN** `süt al` notunu sabitleyip `GET /notes` isteği gönderir
- **THEN** cevabın `notes` listesinde `süt al` notu, `toplantı` ve `fatura öde` notlarından önce gelir
- **AND** `toplantı` notu `fatura öde` notundan önce gelir
- **AND** listedeki `süt al` notunun `pinned` alanı `true` olur
- **AND** listedeki `toplantı` notunda `pinned` alanı yoktur
- **AND** cevabın `count` alanı `notes` listesinin eleman sayısına eşittir

#### Scenario: AC-notes-062 Birden çok sabit not
- **GIVEN** kullanıcı sırayla `bir`, `iki`, `üç` ve `dört` notlarını oluşturmuş
- **WHEN** sırayla `iki`, `üç` ve `bir` notlarını sabitleyip `GET /notes` isteği gönderir
- **THEN** cevabın `notes` listesinde `üç` notu `iki` notundan önce gelir
- **AND** `iki` notu `bir` notundan önce gelir
- **AND** `bir` notu `dört` notundan önce gelir

#### Scenario: AC-notes-063 Sabitliği kaldırma
- **GIVEN** kullanıcı sırayla `süt al` ve `toplantı` notlarını oluşturmuş ve `süt al` notunu sabitlemiş
- **WHEN** `süt al` notu için `DELETE /notes/{id}/pin` isteği gönderir
- **THEN** cevabın status'ü `204` olur
- **AND** cevabın gövdesi boştur
- **AND** `GET /notes` listesinde `toplantı` notu `süt al` notundan önce gelir
- **AND** `süt al` notu kimliğiyle okunduğunda cevapta `pinned` alanı yoktur

#### Scenario: AC-notes-064 Tekrarlanan sabitleme ve kaldırma
- **GIVEN** kullanıcı biri sabitlenmiş, diğeri sabitlenmemiş iki not oluşturmuş
- **WHEN** sabit not için `POST /notes/{id}/pin`, sabit olmayan not için `DELETE /notes/{id}/pin` isteği gönderir
- **THEN** `POST` isteğinin status'ü `200` olur
- **AND** `POST` cevabının `pinned` alanı `true` olur
- **AND** `DELETE` isteğinin status'ü `204` olur
- **AND** iki not da `GET /notes` listesinde yer almaya devam eder

#### Scenario: AC-notes-065 Olmayan ya da silinmiş notta sabitleme
- **GIVEN** verilen kimlikte bir not yok, çünkü hiç oluşturulmamış ya da daha önce silinmiş
- **WHEN** kullanıcı o kimlik için `POST /notes/{id}/pin` ve `DELETE /notes/{id}/pin` istekleri gönderir
- **THEN** iki isteğin de status'ü `404` olur
- **AND** iki cevabın da `error` alanı `Not bulunamadı` olur

#### Scenario: AC-notes-066 Düzenleme sabitliği değiştirmez
- **GIVEN** kullanıcı bir not oluşturup sabitlemiş
- **WHEN** o not için `text` alanı `yeni metin` ve `pinned` alanı `false` olan bir `PATCH /notes/{id}` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `pinned` alanı `true` olur
- **AND** not kimliğiyle okunduğunda `pinned` alanı `true` olur

## MODIFIED Requirements

### Requirement: Notları listeleme
Sistem, arama ifadesi ve etiket verilmediğinde süresi dolmamış bütün kayıtlı notları, sabit olanlar önce ve her grup kendi içinde en yenisi önce olacak şekilde listelemelidir (SHALL). Oluşturulmasının üzerinden 30 gün (30 × 24 saat) geçen notu kendiliğinden ve geri getirilemez biçimde silmelidir (SHALL); süresi dolan not, okuma ve silme isteklerinde hiç var olmayan not gibi cevaplanır. Okumak süreyi uzatmaz.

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
Sistem, `GET /notes` isteğinde boş olmayan bir `q` parametresi verildiğinde yalnızca süresi dolmamış ve metninde bu ifade geçen notları, sabit olanlar önce, her grup en yenisi önce olacak şekilde listelemelidir (SHALL). İfade, baştaki ve sondaki boşlukları atıldıktan sonra düz metin olarak aranır. Büyük/küçük harf ayrımı yapılmaz; `i`, `İ`, `ı`, `I` birbirine eşit sayılır.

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

#### Scenario: AC-notes-067 Aramada sabit not önde
- **GIVEN** kullanıcı sırayla, başka hiçbir notta geçmeyen bir ifadeyi taşıyan iki not oluşturmuş ve ilkini sabitlemiş
- **WHEN** o ifadeyi `q` parametresinde vererek `GET /notes` isteği gönderir
- **THEN** cevabın `notes` listesinde sabit not diğerinden önce gelir

### Requirement: Etikete göre bulma
Sistem, `GET /notes` isteğinde boş olmayan bir `tag` parametresi verildiğinde yalnızca süresi dolmamış ve o etiketi taşıyan notları, sabit olanlar önce, her grup en yenisi önce olacak şekilde listelemelidir (SHALL). Etiketin tamamı eşleşmelidir; ifadenin kenar boşlukları atılır ve aramadaki harf eşitliği uygulanır. `q` de verilirse not iki koşula da uymalıdır.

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

#### Scenario: AC-notes-068 Etiket listesinde sabit not önde
- **GIVEN** kullanıcı sırayla, başka hiçbir notta olmayan bir etiketle iki not oluşturmuş ve ilkini sabitlemiş
- **WHEN** o etiketi `tag` parametresinde vererek `GET /notes` isteği gönderir
- **THEN** cevabın `notes` listesinde sabit not diğerinden önce gelir
