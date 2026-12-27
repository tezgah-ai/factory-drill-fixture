# sharing Specification

## Purpose

Kullanıcı bir notunu, tahmin edilemeyen ve yalnızca o notu okumaya yarayan bir paylaşım linkiyle başkasına gösterir.

## Requirements

### Requirement: Paylaşım linki oluşturma
Sistem, var olan ve süresi dolmamış bir not için `POST /notes/{id}/share` isteğinde, `path` alanında tahmin edilemeyen bir `/shared/{token}` adresi vermelidir (SHALL). Link iptal edilmedikçe, aynı not için tekrarlanan istek aynı adresi döndürmelidir (SHALL).

#### Scenario: AC-sharing-001 Paylaşım linki oluşturma
- **GIVEN** kullanıcı bir not oluşturmuş
- **WHEN** o not için `POST /notes/{id}/share` isteği gönderir
- **THEN** cevabın status'ü `201` olur
- **AND** cevabın `path` alanı `/shared/` ile başlar ve ardından `A-Z`, `a-z`, `0-9`, `-`, `_` karakterlerinden oluşan en az 32 karakter gelir

#### Scenario: AC-sharing-002 Aynı not yeniden paylaşılır
- **GIVEN** kullanıcı bir not için paylaşım linki oluşturmuş
- **WHEN** aynı not için `POST /notes/{id}/share` isteğini yeniden gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `path` alanı ilk cevaptakiyle aynıdır

#### Scenario: AC-sharing-003 Her notun linki farklıdır
- **GIVEN** kullanıcı aynı metinle iki not oluşturmuş
- **WHEN** iki not için de `POST /notes/{id}/share` isteği gönderir
- **THEN** iki cevabın `path` alanları birbirinden farklıdır

#### Scenario: AC-sharing-004 Olmayan ya da silinmiş notu paylaşma
- **GIVEN** verilen kimlikte bir not yok, çünkü hiç oluşturulmamış ya da daha önce silinmiş
- **WHEN** kullanıcı o kimlik için `POST /notes/{id}/share` isteği gönderir
- **THEN** cevabın status'ü `404` olur
- **AND** cevabın `error` alanı `Not bulunamadı` olur

### Requirement: Paylaşım linkini iptal etme
Sistem, var olan ve süresi dolmamış bir not için `DELETE /notes/{id}/share` isteğinde o notun paylaşım linkini kalıcı olarak geçersiz kılmalı (SHALL), notu silmemelidir (SHALL NOT). İptalden sonra yapılan paylaşım yeni bir adres vermelidir (SHALL).

#### Scenario: AC-sharing-011 Paylaşım linkini iptal etme
- **GIVEN** kullanıcı `süt al` notu için paylaşım linki oluşturmuş
- **WHEN** o not için `DELETE /notes/{id}/share` isteği gönderir
- **THEN** cevabın status'ü `204` olur
- **AND** cevabın gövdesi boştur
- **AND** eski paylaşım adresine gönderilen `GET` isteğinin status'ü `404` olur
- **AND** o `GET` cevabının `error` alanı `Not bulunamadı` olur
- **AND** not `GET /notes/{id}` ile `süt al` metniyle okunmaya devam eder

#### Scenario: AC-sharing-012 İptalden sonra yeniden paylaşma
- **GIVEN** kullanıcı bir notun paylaşım linkini oluşturmuş ve iptal etmiş
- **WHEN** aynı not için `POST /notes/{id}/share` isteği gönderir
- **THEN** cevabın status'ü `201` olur
- **AND** cevabın `path` alanı iptal edilen adresten farklıdır
- **AND** yeni adrese gönderilen `GET` isteğinin status'ü `200` olur
- **AND** iptal edilen adrese gönderilen `GET` isteğinin status'ü `404` olur

#### Scenario: AC-sharing-013 Etkin linki olmayan notta iptal
- **GIVEN** kullanıcının biri hiç paylaşılmamış, diğeri paylaşılıp linki iptal edilmiş iki notu var
- **WHEN** iki not için de `DELETE /notes/{id}/share` isteği gönderir
- **THEN** iki isteğin de status'ü `204` olur
- **AND** iki not da `GET /notes` listesinde yer almaya devam eder

#### Scenario: AC-sharing-014 Olmayan ya da silinmiş notun linkini iptal etme
- **GIVEN** verilen kimlikte bir not yok, çünkü hiç oluşturulmamış ya da daha önce silinmiş
- **WHEN** kullanıcı o kimlik için `DELETE /notes/{id}/share` isteği gönderir
- **THEN** cevabın status'ü `404` olur
- **AND** cevabın `error` alanı `Not bulunamadı` olur

#### Scenario: AC-sharing-015 İptal diğer notların linkini etkilemez
- **GIVEN** kullanıcı iki not için de paylaşım linki oluşturmuş
- **WHEN** birinci not için `DELETE /notes/{id}/share` isteği gönderir
- **THEN** ikinci notun paylaşım adresine gönderilen `GET` isteğinin status'ü `200` olur

### Requirement: Paylaşım linkinden yalnızca metni okuma
Sistem, geçerli bir paylaşım adresine gelen `GET` isteğinde yalnızca o notun `text` alanını döndürmelidir (SHALL). Not silinmiş, süresi dolmuş ya da adres tanınmıyorsa `404` döndürmelidir (SHALL). Paylaşım adresi notu değiştirmeye ya da silmeye izin vermemelidir (SHALL NOT).

#### Scenario: AC-sharing-005 Linkten notu okuma
- **GIVEN** kullanıcı `color` alanı `blue` gönderilerek oluşturulan `süt al` notu için paylaşım linki oluşturmuş
- **WHEN** arkadaşı cevaptaki `path` adresine `GET` isteği gönderir
- **THEN** cevabın status'ü `200` olur
- **AND** cevabın `text` alanı `süt al` olur
- **AND** cevapta `color` alanı yoktur
- **AND** cevapta `id` alanı yoktur

#### Scenario: AC-sharing-007 Silinen notun linki çalışmaz
- **GIVEN** kullanıcı bir not için paylaşım linki oluşturmuş ve notu `DELETE /notes/{id}` ile silmiş
- **WHEN** ardından yeni bir not oluşturulur ve eski paylaşım adresine `GET` isteği gönderilir
- **THEN** cevabın status'ü `404` olur
- **AND** cevabın `error` alanı `Not bulunamadı` olur

#### Scenario: AC-sharing-008 Toplu silmeden sonra link çalışmaz
- **GIVEN** kullanıcı bir not için paylaşım linki oluşturmuş ve `DELETE /notes` ile bütün notları silmiş
- **WHEN** eski paylaşım adresine `GET` isteği gönderilir
- **THEN** cevabın status'ü `404` olur
- **AND** cevabın `error` alanı `Not bulunamadı` olur

#### Scenario: AC-sharing-009 Tanınmayan link
- **GIVEN** hiçbir nota ait olmayan bir paylaşım adresi
- **WHEN** o adrese `GET` isteği gönderilir
- **THEN** cevabın status'ü `404` olur
- **AND** cevabın `error` alanı `Not bulunamadı` olur

#### Scenario: AC-sharing-010 Link yalnızca okumaya yarar
- **GIVEN** kullanıcı `süt al` notu için paylaşım linki oluşturmuş
- **WHEN** paylaşım adresine `text` alanı `ekmek al` olan bir `PATCH` isteği ve ardından bir `DELETE` isteği gönderilir
- **THEN** iki isteğin de status'ü `404` olur
- **AND** paylaşım adresine gönderilen `GET` cevabının `text` alanı `süt al` olur

### Requirement: Geri getirilen notun paylaşımı
Sistem, silinen bir notun paylaşım linkini not çöp kutusundayken de geri getirildikten sonra da geçersiz saymalıdır (SHALL). Geri getirilen not yeniden paylaşıldığında yeni bir adres vermelidir (SHALL).

#### Scenario: AC-sharing-016 Geri getirme eski linki canlandırmaz
- **GIVEN** kullanıcı bir not için paylaşım linki oluşturmuş, notu silmiş ve geri getirmiş
- **WHEN** eski paylaşım adresine `GET` isteği gönderilir
- **THEN** cevabın status'ü `404` olur
- **AND** cevabın `error` alanı `Not bulunamadı` olur

#### Scenario: AC-sharing-017 Geri getirilen notu yeniden paylaşma
- **GIVEN** kullanıcı bir not için paylaşım linki oluşturmuş, notu silmiş ve geri getirmiş
- **WHEN** aynı not için `POST /notes/{id}/share` isteği gönderir
- **THEN** cevabın status'ü `201` olur
- **AND** cevabın `path` alanı eski adresten farklıdır
