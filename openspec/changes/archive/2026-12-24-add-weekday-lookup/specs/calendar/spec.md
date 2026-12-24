## ADDED Requirements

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
