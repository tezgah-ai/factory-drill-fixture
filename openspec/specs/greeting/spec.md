# greeting Specification

## Purpose

API istemcisi kullanıcıyı adıyla, ad verilmediğinde ise genel bir ifadeyle selamlayan bir mesaj alır.

## Requirements

### Requirement: Selamlama mesajı
Sistem `GET /greeting` çağrısında `Merhaba, <ad>!` biçiminde bir mesaj döndürmelidir (SHALL). `<ad>`, `name` parametresinin URL çözümlemesinden sonraki değeridir; `name` verilmezse ya da boşsa `dünya` kullanılır.

#### Scenario: AC-greeting-001 Adla selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=Ada` çağrısını yapar
- **THEN** cevabın status'ü 200 olur
- **AND** cevap gövdesi `{"message": "Merhaba, Ada!"}` olur

#### Scenario: AC-greeting-002 Ad verilmeden selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting` çağrısını yapar
- **THEN** cevabın status'ü 200 olur
- **AND** cevaptaki `message` alanı `Merhaba, dünya!` olur

#### Scenario: AC-greeting-003 Boş adla selamlama
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /greeting?name=` çağrısını yapar
- **THEN** cevabın status'ü 200 olur
- **AND** cevaptaki `message` alanı `Merhaba, dünya!` olur

### Requirement: Ad uzunluğu sınırı
Sistem en fazla 50 karakterlik `name` değerini kabul etmeli, daha uzun değeri reddetmelidir (SHALL). Uzunluk, URL çözümlemesinden sonraki Unicode karakter sayısıdır.

#### Scenario: AC-greeting-004 Tam 50 karakterlik ad
- **GIVEN** API çalışıyor
- **WHEN** istemci 50 karakterlik bir `name` ile `GET /greeting` çağrısını yapar
- **THEN** cevabın status'ü 200 olur
- **AND** cevaptaki `message` alanı, adın 50 karakterinin tamamıyla `Merhaba, <ad>!` olur

#### Scenario: AC-greeting-005 50 karakterden uzun ad
- **GIVEN** API çalışıyor
- **WHEN** istemci 51 karakterlik bir `name` ile `GET /greeting` çağrısını yapar
- **THEN** cevabın status'ü 400 olur
- **AND** cevap gövdesinde `error` alanı bulunur
