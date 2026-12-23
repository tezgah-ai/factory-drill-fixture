## Purpose
Bir metinden URL'de kullanılabilecek, küçük harfli ve ASCII bir slug üreten capability; not başlıklarından bağlantı üretmek için kullanılır.

## ADDED Requirements

### Requirement: Slug üretimi
Sistem, `GET /slug?text=<metin>` isteğine metnin slug'ını döndürmelidir (SHALL): harfler küçültülür, Türkçe harfler ASCII karşılığına çevrilir, harf ve rakam dışındaki her karakter dizisi tek bir `-` olur, baştaki ve sondaki `-` atılır.

#### Scenario: AC-slug-001 Basit metin
- **GIVEN** sunucu çalışıyor
- **WHEN** `GET /slug?text=Merhaba Dünya` isteği yapılır
- **THEN** HTTP status 200 olur
- **AND** yanıt gövdesi `{"slug": "merhaba-dunya"}` olur

#### Scenario: AC-slug-002 Ardışık ayırıcılar ve büyük Türkçe harfler
- **GIVEN** sunucu çalışıyor
- **WHEN** `GET /slug?text=Çok  Güzel -- Işık!` isteği yapılır
- **THEN** HTTP status 200 olur
- **AND** yanıt gövdesi `{"slug": "cok-guzel-isik"}` olur

#### Scenario: AC-slug-003 Noktalı büyük İ
- **GIVEN** sunucu çalışıyor
- **WHEN** `GET /slug?text=İstanbul` isteği yapılır
- **THEN** HTTP status 200 olur
- **AND** yanıt gövdesi `{"slug": "istanbul"}` olur

#### Scenario: AC-slug-004 Rakamlar korunur
- **GIVEN** sunucu çalışıyor
- **WHEN** `GET /slug?text=Not 42: ağaç` isteği yapılır
- **THEN** HTTP status 200 olur
- **AND** yanıt gövdesi `{"slug": "not-42-agac"}` olur

### Requirement: Geçersiz slug girdisi
Sistem, `text` verilmediğinde ya da üretilen slug boş olduğunda 400 ve `error` alanı olan bir gövde döndürmelidir (MUST).

#### Scenario: AC-slug-005 text verilmedi
- **GIVEN** sunucu çalışıyor
- **WHEN** `GET /slug` isteği `text` parametresi olmadan yapılır
- **THEN** HTTP status 400 olur
- **AND** yanıt gövdesinde `error` alanı bulunur

#### Scenario: AC-slug-006 Slug boş çıkıyor
- **GIVEN** sunucu çalışıyor
- **WHEN** `GET /slug?text=!!!` isteği yapılır
- **THEN** HTTP status 400 olur
- **AND** yanıt gövdesinde `error` alanı bulunur

#### Scenario: AC-slug-007 Boş text
- **GIVEN** sunucu çalışıyor
- **WHEN** `GET /slug?text=` isteği yapılır
- **THEN** HTTP status 400 olur
- **AND** yanıt gövdesinde `error` alanı bulunur
