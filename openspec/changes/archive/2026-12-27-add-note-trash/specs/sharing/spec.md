## ADDED Requirements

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
