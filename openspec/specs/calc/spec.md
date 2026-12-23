# calc Specification

## Purpose

Hesaplama capability'si: istemcilerin basit tam sayı aritmetik ifadelerini API'ye hesaplatmasını sağlar.

## Requirements

### Requirement: İfade hesaplama
Sistem, `POST /calc` ile gelen geçerli aritmetik ifadeyi olağan işlem önceliğiyle hesaplayıp tam sayı sonucu döndürmelidir (SHALL).

#### Scenario: AC-calc-001 İşlem önceliği
- **GIVEN** sunucu çalışıyor
- **WHEN** `POST /calc` gövdesi `{"expression": "2 + 3 * 4"}` ile çağrılır
- **THEN** yanıt durumu 200 olur
- **AND** yanıt gövdesi `{"result": 14}` olur

#### Scenario: AC-calc-002 Parantez
- **GIVEN** sunucu çalışıyor
- **WHEN** `POST /calc` gövdesi `{"expression": "(2 + 3) * 4"}` ile çağrılır
- **THEN** yanıt durumu 200 olur
- **AND** yanıt gövdesi `{"result": 20}` olur

#### Scenario: AC-calc-003 Çıkarma ve soldan sağa değerlendirme
- **GIVEN** sunucu çalışıyor
- **WHEN** `POST /calc` gövdesi `{"expression": "10 - 3 - 2"}` ile çağrılır
- **THEN** yanıt durumu 200 olur
- **AND** yanıt gövdesi `{"result": 5}` olur

#### Scenario: AC-calc-004 Tek sayı
- **GIVEN** sunucu çalışıyor
- **WHEN** `POST /calc` gövdesi `{"expression": "7"}` ile çağrılır
- **THEN** yanıt durumu 200 olur
- **AND** yanıt gövdesi `{"result": 7}` olur

### Requirement: Geçersiz ifadeyi reddetme
Sistem, geçersiz, boş, eksik ya da çok uzun ifadeyi 400 ve `error` alanı olan bir gövdeyle reddetmelidir (SHALL).

#### Scenario: AC-calc-005 İzinli olmayan karakter
- **GIVEN** sunucu çalışıyor
- **WHEN** `POST /calc` gövdesi `{"expression": "2 + a"}` ile çağrılır
- **THEN** yanıt durumu 400 olur
- **AND** yanıt gövdesinde `error` alanı bulunur

#### Scenario: AC-calc-006 Boş ifade
- **GIVEN** sunucu çalışıyor
- **WHEN** `POST /calc` gövdesi `{"expression": ""}` ile çağrılır
- **THEN** yanıt durumu 400 olur
- **AND** yanıt gövdesinde `error` alanı bulunur

#### Scenario: AC-calc-007 Yalnızca boşluktan oluşan ifade
- **GIVEN** sunucu çalışıyor
- **WHEN** `POST /calc` gövdesi `{"expression": "   "}` ile çağrılır
- **THEN** yanıt durumu 400 olur
- **AND** yanıt gövdesinde `error` alanı bulunur

#### Scenario: AC-calc-008 expression alanı yok
- **GIVEN** sunucu çalışıyor
- **WHEN** `POST /calc` gövdesi `{}` ile çağrılır
- **THEN** yanıt durumu 400 olur
- **AND** yanıt gövdesinde `error` alanı bulunur

#### Scenario: AC-calc-009 Gövde yok
- **GIVEN** sunucu çalışıyor
- **WHEN** `POST /calc` gövdesiz çağrılır
- **THEN** yanıt durumu 400 olur
- **AND** yanıt gövdesinde `error` alanı bulunur

#### Scenario: AC-calc-010 expression string değil
- **GIVEN** sunucu çalışıyor
- **WHEN** `POST /calc` gövdesi `{"expression": 5}` ile çağrılır
- **THEN** yanıt durumu 400 olur
- **AND** yanıt gövdesinde `error` alanı bulunur

#### Scenario: AC-calc-011 100 karakter sınır değeri
- **GIVEN** `1+1+...+1` biçiminde, 50 adet `1` ve 49 adet `+` içeren ve sonuna 1 boşluk eklenerek tam 100 karaktere tamamlanmış bir ifade
- **WHEN** bu ifade `POST /calc` ile gönderilir
- **THEN** yanıt durumu 200 olur
- **AND** yanıt gövdesi `{"result": 50}` olur

#### Scenario: AC-calc-012 100 karakterden uzun ifade
- **GIVEN** geçerli karakterlerden oluşan 101 karakterlik bir ifade
- **WHEN** bu ifade `POST /calc` ile gönderilir
- **THEN** yanıt durumu 400 olur
- **AND** yanıt gövdesinde `error` alanı bulunur

#### Scenario: AC-calc-013 Ayrıştırılamayan ifade
- **GIVEN** sunucu çalışıyor
- **WHEN** `POST /calc` gövdesi `{"expression": "2 +"}` ile çağrılır
- **THEN** yanıt durumu 400 olur
- **AND** yanıt gövdesinde `error` alanı bulunur

#### Scenario: AC-calc-014 Eşleşmeyen parantez
- **GIVEN** sunucu çalışıyor
- **WHEN** `POST /calc` gövdesi `{"expression": "(2 + 3"}` ile çağrılır
- **THEN** yanıt durumu 400 olur
- **AND** yanıt gövdesinde `error` alanı bulunur

#### Scenario: AC-calc-015 Kapsam dışı işleç
- **GIVEN** sunucu çalışıyor
- **WHEN** `POST /calc` gövdesi `{"expression": "6 / 3"}` ile çağrılır
- **THEN** yanıt durumu 400 olur
- **AND** yanıt gövdesinde `error` alanı bulunur
