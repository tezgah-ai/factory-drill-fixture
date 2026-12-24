## Purpose
Drill için kurgusal bir capability: API sabit bir ping cevabı döner. Ürün davranışı değildir.

## ADDED Requirements

### Requirement: drillsoru cevabı
Sistem, ping isteğine cevap dönmelidir (SHALL).

#### Scenario: AC-drillsoru-001 Ping
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /drillsoru` çağırır
- **THEN** HTTP status 200 döner

#### Scenario: AC-drillsoru-002 Bilinmeyen alt yol
- **GIVEN** API çalışıyor
- **WHEN** istemci `GET /drillsoru/yok` çağırır
- **THEN** HTTP status 404 döner
