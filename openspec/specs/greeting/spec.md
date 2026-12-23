# greeting Specification

## Purpose

Kullanıcı adı verilerek ya da verilmeden çağrılan ve kullanıcıyı Türkçe selamlayan mesajı döndüren selamlama endpoint'i.

## Requirements

### Requirement: Adla selamlama
Sistem, `name` sorgu parametresi verildiğinde kullanıcıyı bu adla selamlamalıdır (SHALL).

#### Scenario: AC-greeting-001 Ad ile selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada` çağırır
- **THEN** yanıt HTTP status'ü 200 olur
- **AND** yanıt gövdesi `{"message": "Merhaba, Ada!"}` olur

### Requirement: Adsız selamlama
Sistem, `name` verilmediğinde ya da boş verildiğinde genel bir selamlama döndürmelidir (SHALL).

#### Scenario: AC-greeting-002 name verilmedi
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting` çağırır
- **THEN** yanıt HTTP status'ü 200 olur
- **AND** yanıt gövdesi `{"message": "Merhaba, dünya!"}` olur

#### Scenario: AC-greeting-003 name boş
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=` çağırır
- **THEN** yanıt HTTP status'ü 200 olur
- **AND** yanıt gövdesi `{"message": "Merhaba, dünya!"}` olur

### Requirement: Ad uzunluk sınırı
Sistem, 50 karakterden uzun bir `name` değerini reddetmelidir (MUST).

#### Scenario: AC-greeting-004 name 51 karakter
- **GIVEN** API çalışıyor
- **WHEN** istemci 51 karakterlik bir `name` ile `GET /greeting` çağırır
- **THEN** yanıt HTTP status'ü 400 olur
- **AND** yanıt gövdesinde boş olmayan bir `error` alanı bulunur

#### Scenario: AC-greeting-005 name tam 50 karakter
- **GIVEN** API çalışıyor
- **WHEN** istemci 50 karakterlik bir `name` ile `GET /greeting` çağırır
- **THEN** yanıt HTTP status'ü 200 olur
- **AND** yanıt gövdesindeki `message` değeri `Merhaba, ` + verilen 50 karakterlik ad + `!` olur

### Requirement: Ad boşluklarının kırpılması
Sistem, `name` değerinin başındaki ve sonundaki boşlukları kırparak selamlamalıdır (SHALL).

#### Scenario: AC-greeting-006 name baş ve sonda boşluk içeriyor
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=%20Ada%20` çağırır
- **THEN** yanıt HTTP status'ü 200 olur
- **AND** yanıt gövdesi `{"message": "Merhaba, Ada!"}` olur

#### Scenario: AC-greeting-007 name yalnızca boşluktan oluşuyor
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=%20%20%20` çağırır
- **THEN** yanıt HTTP status'ü 200 olur
- **AND** yanıt gövdesi `{"message": "Merhaba, dünya!"}` olur

### Requirement: Uzunluk sınırının kırpılmış isme uygulanması
Sistem, 50 karakter sınırını kırpılmış `name` değerine uygulamalıdır (MUST).

#### Scenario: AC-greeting-008 kırpılmış name 50 karakter, ham değer daha uzun
- **GIVEN** API çalışıyor
- **WHEN** istemci başında ve sonunda birer boşluk bulunan 50 karakterlik bir `name` ile `GET /greeting` çağırır
- **THEN** yanıt HTTP status'ü 200 olur
- **AND** yanıt gövdesindeki `message` değeri `Merhaba, ` + boşluksuz 50 karakterlik ad + `!` olur

#### Scenario: AC-greeting-009 kırpılmış name 51 karakter
- **GIVEN** API çalışıyor
- **WHEN** istemci başında ve sonunda birer boşluk bulunan 51 karakterlik bir `name` ile `GET /greeting` çağırır
- **THEN** yanıt HTTP status'ü 400 olur
- **AND** yanıt gövdesinde boş olmayan bir `error` alanı bulunur

### Requirement: İngilizce selamlama
Sistem, `lang=en` verildiğinde kullanıcıyı İngilizce selamlamalıdır (SHALL).

#### Scenario: AC-greeting-010 İngilizce ad ile selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada&lang=en` çağırır
- **THEN** yanıt HTTP status'ü 200 olur
- **AND** yanıt gövdesi `{"message": "Hello, Ada!"}` olur

#### Scenario: AC-greeting-011 İngilizce, isim verilmedi
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?lang=en` çağırır
- **THEN** yanıt HTTP status'ü 200 olur
- **AND** yanıt gövdesi `{"message": "Hello, world!"}` olur

### Requirement: Türkçe varsayılan dil
Sistem, `lang` verilmediğinde ya da `lang=tr` olduğunda Türkçe selamlamalıdır (SHALL).

#### Scenario: AC-greeting-012 lang=tr
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada&lang=tr` çağırır
- **THEN** yanıt HTTP status'ü 200 olur
- **AND** yanıt gövdesi `{"message": "Merhaba, Ada!"}` olur

#### Scenario: AC-greeting-013 lang verilmedi
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada` çağırır
- **THEN** yanıt HTTP status'ü 200 olur
- **AND** yanıt gövdesi `{"message": "Merhaba, Ada!"}` olur

### Requirement: Desteklenmeyen dilin reddedilmesi
Sistem, `en` ve `tr` dışındaki bir `lang` değerini reddetmelidir (MUST).

#### Scenario: AC-greeting-014 lang=de
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada&lang=de` çağırır
- **THEN** yanıt HTTP status'ü 400 olur
- **AND** yanıt gövdesinde boş olmayan bir `error` alanı bulunur

### Requirement: Ad kuralları İngilizcede de geçerli
Sistem, ad kırpma ve 50 karakter sınırını `lang=en` için de uygulamalıdır (MUST).

#### Scenario: AC-greeting-015 İngilizce, name baş ve sonda boşluk içeriyor
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=%20Ada%20&lang=en` çağırır
- **THEN** yanıt HTTP status'ü 200 olur
- **AND** yanıt gövdesi `{"message": "Hello, Ada!"}` olur

#### Scenario: AC-greeting-016 İngilizce, name 51 karakter
- **GIVEN** API çalışıyor
- **WHEN** istemci 51 karakterlik bir `name` ve `lang=en` ile `GET /greeting` çağırır
- **THEN** yanıt HTTP status'ü 400 olur
- **AND** yanıt gövdesinde boş olmayan bir `error` alanı bulunur
