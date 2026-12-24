## Purpose
Drill için kurgusal bir capability: API sabit bir ping cevabı döner. Ürün davranışı değildir.

## ADDED Requirements

### Requirement: drillbase cevabı
Sistem, ping isteğine cevap dönmelidir (SHALL).

#### Scenario: AC-drillbase-001 Ping
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /drillbase` çağırır
- **THEN** HTTP status 200 döner

#### Scenario: AC-drillbase-002 Bilinmeyen alt yol
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /drillbase/yok` çağırır
- **THEN** HTTP status 200 döner
