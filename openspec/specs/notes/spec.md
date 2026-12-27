# notes Specification

## Purpose
Kullanıcı kısa metin notları oluşturur ve oluşturduğu notu kimliğiyle geri okur. Fixture'ın başlangıç capability'sidir.

## Requirements

### Requirement: Not oluşturma ve okuma
Sistem, metni olan ve metni en çok 1000 karakter olan bir notu, `tags` alanı geçersiz değilse, kaydetmeli ve kimliğiyle geri verebilmelidir (SHALL). Daha uzun metinli notu kaydetmemelidir (SHALL NOT). Uzunluk, baştaki ve sondaki boşluklar atıldıktan sonra karakter olarak sayılır.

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

### Requirement: Boş not reddi
Sistem, metni boş olan bir notu kaydetmemelidir (SHALL).

#### Scenario: AC-notes-002 Boş metin
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı yalnızca boşluktan oluşan bir metinle not oluşturmak ister
- **THEN** istek hata ile reddedilir
- **AND** not oluşturulmaz

### Requirement: Notları listeleme
Sistem, arama ifadesi ve etiket verilmediğinde süresi dolmamış bütün kayıtlı notları, sabit olanlar önce ve her grup kendi içinde en yenisi önce olacak şekilde listelemelidir (SHALL). Oluşturulmasının üzerinden 90 gün (90 × 24 saat) geçen notu kendiliğinden ve geri getirilemez biçimde silmelidir (SHALL); süresi dolan not, okuma ve silme isteklerinde hiç var olmayan not gibi cevaplanır. Okumak, sabitlemek ve paylaşmak süreyi uzatmaz.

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

### Requirement: Not silme
Sistem, kimliği verilen notu silmeli, diğer notları korumalı ve silinen notun kimliğini yeni bir nota vermemelidir (SHALL).

#### Scenario: AC-notes-005 Not silme
- **GIVEN** kullanıcı iki not oluşturmuş
- **WHEN** birincisi için `DELETE /notes/{id}` isteği gönderir
- **THEN** cevabın status'ü `204` olur
- **AND** cevabın gövdesi boştur
- **AND** silinen not için `GET /notes/{id}` isteği `404` döner
- **AND** silinen not `GET /notes` listesinde yer almaz
- **AND** ikinci not `GET /notes` listesinde aynı metinle yer alır

#### Scenario: AC-notes-006 Olmayan ya da silinmiş notu silme
- **GIVEN** verilen kimlikte bir not yok, çünkü hiç oluşturulmamış ya da daha önce silinmiş
- **WHEN** kullanıcı o kimlik için `DELETE /notes/{id}` isteği gönderir
- **THEN** cevabın status'ü `404` olur
- **AND** cevabın `error` alanı `Not bulunamadı` olur

#### Scenario: AC-notes-007 Silinen kimlik yeniden kullanılmaz
- **GIVEN** kullanıcı son oluşturduğu notu silmiş
- **WHEN** yeni bir not oluşturur
- **THEN** yeni notun `id` değeri silinen notun `id` değerinden farklı olur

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

### Requirement: Renk alanının yok sayılması
Sistem, not oluşturma ve düzenleme isteklerindeki `color` alanını, değeri ne olursa olsun, yok saymalıdır (SHALL). Hiçbir not cevabı `color` alanı taşımamalıdır (SHALL NOT).

#### Scenario: AC-notes-069 Renk gönderilen not renksiz oluşturulur
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `color` alanı `yellow` olan bir not oluşturur
- **THEN** cevabın status'ü `201` olur
- **AND** cevapta `color` alanı yoktur
- **AND** not kimliğiyle okunduğunda cevapta `color` alanı yoktur
- **AND** `GET /notes` listesindeki o notta `color` alanı yoktur

#### Scenario: AC-notes-070 Eskiden geçersiz olan renk değerleri
- **GIVEN** API çalışıyor
- **WHEN** kullanıcı `color` alanı `purple`, `5`, `["red"]`, `""` ve `null` olan birer not oluşturur
- **THEN** her isteğin status'ü `201` olur
- **AND** hiçbir cevapta `color` alanı yoktur

#### Scenario: AC-notes-071 Düzenlemede renk yok sayılır
- **GIVEN** kullanıcı `color` alanı `blue` gönderilerek bir not oluşturmuş
- **WHEN** o not için `text` alanı `yeni metin` ve `color` alanı `red` olan bir `PATCH /notes/{id}` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `text` alanı `yeni metin` olur
- **AND** cevapta `color` alanı yoktur

### Requirement: Metinde not arama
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

#### Scenario: AC-notes-067 Aramada sabit not önde
- **GIVEN** kullanıcı sırayla, başka hiçbir notta geçmeyen bir ifadeyi taşıyan iki not oluşturmuş ve ilkini sabitlemiş
- **WHEN** o ifadeyi `q` parametresinde vererek `GET /notes` isteği gönderir
- **THEN** cevabın `notes` listesinde sabit not diğerinden önce gelir

### Requirement: Not metnini değiştirme
Sistem, var olan ve süresi dolmamış bir notun metnini `PATCH /notes/{id}` isteğinin `text` alanıyla değiştirmelidir (SHALL). Yeni metne not oluşturmadaki boşluk kırpma, boş metin ve 1000 karakter kuralları uygulanır; reddedilen istek notu değiştirmemelidir (SHALL NOT). Düzenleme notun kimliğini, listedeki sırasını ve silinme süresini değiştirmez.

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
