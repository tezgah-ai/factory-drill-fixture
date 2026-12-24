# calendar Specification

## Purpose

Takvim yardımcı endpoint'leri: verilen bir yılın artık yıl olup olmadığını döndüren artık yıl kontrolü.

## Requirements

### Requirement: Artık yıl sorgusu
Sistem, `GET /calendar/leap?year=YYYY` isteğinde 1–9999 aralığındaki yıl için yılın artık yıl olup olmadığını döndürmelidir (SHALL).

#### Scenario: AC-calendar-001 4'e bölünen yıl artıktır
- **GIVEN** API çalışıyor
- **WHEN** `GET /calendar/leap?year=2024` isteği gönderilir
- **THEN** yanıt durumu 200 olur
- **AND** gövde `{"year": 2024, "leap": true}` olur

#### Scenario: AC-calendar-002 4'e bölünmeyen yıl artık değildir
- **GIVEN** API çalışıyor
- **WHEN** `GET /calendar/leap?year=2023` isteği gönderilir
- **THEN** yanıt durumu 200 olur
- **AND** gövde `{"year": 2023, "leap": false}` olur

#### Scenario: AC-calendar-003 100'e bölünen ama 400'e bölünmeyen yıl artık değildir
- **GIVEN** API çalışıyor
- **WHEN** `GET /calendar/leap?year=1900` isteği gönderilir
- **THEN** yanıt durumu 200 olur
- **AND** gövde `{"year": 1900, "leap": false}` olur

#### Scenario: AC-calendar-004 400'e bölünen yıl artıktır
- **GIVEN** API çalışıyor
- **WHEN** `GET /calendar/leap?year=2000` isteği gönderilir
- **THEN** yanıt durumu 200 olur
- **AND** gövde `{"year": 2000, "leap": true}` olur

#### Scenario: AC-calendar-005 Aralığın alt sınırı geçerlidir
- **GIVEN** API çalışıyor
- **WHEN** `GET /calendar/leap?year=1` isteği gönderilir
- **THEN** yanıt durumu 200 olur
- **AND** gövde `{"year": 1, "leap": false}` olur

#### Scenario: AC-calendar-006 Aralığın üst sınırı geçerlidir
- **GIVEN** API çalışıyor
- **WHEN** `GET /calendar/leap?year=9999` isteği gönderilir
- **THEN** yanıt durumu 200 olur
- **AND** gövde `{"year": 9999, "leap": false}` olur

### Requirement: Geçersiz yıl reddi
Sistem, `year` parametresi eksik, tam sayı değil ya da 1–9999 aralığı dışında ise isteği reddetmelidir (SHALL).

#### Scenario: AC-calendar-007 year verilmezse reddedilir
- **GIVEN** API çalışıyor
- **WHEN** `GET /calendar/leap` isteği `year` parametresi olmadan gönderilir
- **THEN** yanıt durumu 400 olur
- **AND** gövde boş olmayan bir `error` alanı içerir

#### Scenario: AC-calendar-008 Tam sayı olmayan year reddedilir
- **GIVEN** API çalışıyor
- **WHEN** `GET /calendar/leap?year=abc` isteği gönderilir
- **THEN** yanıt durumu 400 olur
- **AND** gövde boş olmayan bir `error` alanı içerir

#### Scenario: AC-calendar-009 Aralığın altındaki year reddedilir
- **GIVEN** API çalışıyor
- **WHEN** `GET /calendar/leap?year=0` isteği gönderilir
- **THEN** yanıt durumu 400 olur
- **AND** gövde boş olmayan bir `error` alanı içerir

#### Scenario: AC-calendar-010 Aralığın üstündeki year reddedilir
- **GIVEN** API çalışıyor
- **WHEN** `GET /calendar/leap?year=10000` isteği gönderilir
- **THEN** yanıt durumu 400 olur
- **AND** gövde boş olmayan bir `error` alanı içerir

#### Scenario: AC-calendar-011 Boş year reddedilir
- **GIVEN** API çalışıyor
- **WHEN** `GET /calendar/leap?year=` isteği gönderilir
- **THEN** yanıt durumu 400 olur
- **AND** gövde boş olmayan bir `error` alanı içerir
