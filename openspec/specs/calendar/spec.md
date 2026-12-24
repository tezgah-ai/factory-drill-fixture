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

### Requirement: Haftanın günü sorgusu
Sistem, `GET /calendar/weekday?date=YYYY-MM-DD` isteğinde geçerli bir takvim tarihi için haftanın gününü İngilizce küçük harfle döndürmelidir (SHALL).

#### Scenario: AC-calendar-012 Artık gün tarihi için haftanın günü döner
- **GIVEN** API çalışıyor
- **WHEN** `GET /calendar/weekday?date=2024-02-29` isteği gönderilir
- **THEN** yanıt durumu 200 olur
- **AND** gövde `{"date": "2024-02-29", "weekday": "thursday"}` olur

#### Scenario: AC-calendar-013 Güncel bir tarih için haftanın günü döner
- **GIVEN** API çalışıyor
- **WHEN** `GET /calendar/weekday?date=2026-12-24` isteği gönderilir
- **THEN** yanıt durumu 200 olur
- **AND** gövde `{"date": "2026-12-24", "weekday": "thursday"}` olur

#### Scenario: AC-calendar-014 Cumartesi günü döner
- **GIVEN** API çalışıyor
- **WHEN** `GET /calendar/weekday?date=2000-01-01` isteği gönderilir
- **THEN** yanıt durumu 200 olur
- **AND** gövde `{"date": "2000-01-01", "weekday": "saturday"}` olur

### Requirement: Geçersiz tarih reddi
Sistem, `date` parametresi eksik, boş, `YYYY-MM-DD` biçiminde değil ya da takvimde bulunmayan bir tarih ise isteği reddetmelidir (SHALL).

#### Scenario: AC-calendar-015 date verilmezse reddedilir
- **GIVEN** API çalışıyor
- **WHEN** `GET /calendar/weekday` isteği `date` parametresi olmadan gönderilir
- **THEN** yanıt durumu 400 olur
- **AND** gövde boş olmayan bir `error` alanı içerir

#### Scenario: AC-calendar-016 Boş date reddedilir
- **GIVEN** API çalışıyor
- **WHEN** `GET /calendar/weekday?date=` isteği gönderilir
- **THEN** yanıt durumu 400 olur
- **AND** gövde boş olmayan bir `error` alanı içerir

#### Scenario: AC-calendar-017 Yanlış biçimli date reddedilir
- **GIVEN** API çalışıyor
- **WHEN** `GET /calendar/weekday?date=24.12.2026` isteği gönderilir
- **THEN** yanıt durumu 400 olur
- **AND** gövde boş olmayan bir `error` alanı içerir

#### Scenario: AC-calendar-018 Artık yıl olmayan yılda 29 Şubat reddedilir
- **GIVEN** API çalışıyor
- **WHEN** `GET /calendar/weekday?date=2023-02-29` isteği gönderilir
- **THEN** yanıt durumu 400 olur
- **AND** gövde boş olmayan bir `error` alanı içerir

#### Scenario: AC-calendar-019 Var olmayan ay reddedilir
- **GIVEN** API çalışıyor
- **WHEN** `GET /calendar/weekday?date=2026-13-01` isteği gönderilir
- **THEN** yanıt durumu 400 olur
- **AND** gövde boş olmayan bir `error` alanı içerir

#### Scenario: AC-calendar-020 Sıfır yıllı date reddedilir
- **GIVEN** API çalışıyor
- **WHEN** `GET /calendar/weekday?date=0000-01-01` isteği gönderilir
- **THEN** yanıt durumu 400 olur
- **AND** gövde boş olmayan bir `error` alanı içerir
