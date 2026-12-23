# Basit hesaplama endpoint'i ekle

## Neden
İstemciler küçük toplamları kendileri hesaplamak yerine API'ye soracak.

## Ne değişiyor
API'ye `POST /calc` endpoint'i eklenir. Gövde `{"expression": "<ifade>"}` olur; başarılı yanıt 200 ve `{"result": <tam sayı>}` döner. İfade yalnızca negatif olmayan tam sayılar, `+`, `-`, `*` işleçleri, parantez ve boşluk içerir; işlem önceliği olağan aritmetik önceliğidir. Geçersiz girdilerde (izinli olmayan karakter, boş ya da eksik ifade, 100 karakterden uzun ifade, ayrıştırılamayan ifade) yanıt 400 ve `error` alanı olan bir gövde olur.

## Kullanıcı
API'yi çağıran istemciler ve geliştiriciler.

## Kapsam dışı
- Bölme, ondalık sayı ve negatif sayı literal'i.
- Mevcut endpoint'lerin (`/health`, `/greeting`, `/notes...`) davranışında değişiklik.
- İfadeyi `eval` benzeri dinamik çalıştırma ile değerlendirmek (ayrıştırıcı yalnızca izinli sözdizimini kabul eder).

## Kısıtlar
Yok

## Başarı kriterleri
Yok

## Etki analizi

### Etkilenen repolar ve sıra
1. `factory-drill-fixture`

### Mevcut durum
- Route'lar `ROUTES` listesinde tanımlı; yeni route buraya eklenir: `factory-drill-fixture:services/api/src/app/server.py:75`
- `POST /calc` için route yoktur; bugün bu istek 404 ve `{"error": "Bulunamadı"}` döner: `factory-drill-fixture:services/api/src/app/server.py:103`
- Geçersiz JSON gövdesi dispatch katmanında 400 `Geçersiz JSON` döner; gövde yoksa handler'a `body=None` gelir: `factory-drill-fixture:services/api/src/app/server.py:93`
- Hata yanıtları `{"error": ...}` biçimindedir: `factory-drill-fixture:services/api/src/app/server.py:71`
- `calc` capability'si yoktur; mevcut capability'ler `greeting` ve `notes`'tur: `openspec/specs/greeting/spec.md`

### Değişecekler ve eklenecekler
- `server.py`'ye `calc` handler'ı ve `POST /calc` route'u eklenir; ifade ayrıştırması güvenli bir özyinelemeli ayrıştırıcı ile yapılır (`eval` kullanılmaz).
- Yeni `calc` capability'si (AC-calc-001..), unit test ve acceptance test eklenir.
- `POST /calc` bugün 404 dönerken 200/400 dönecek; 404 başarılı bir cevap olmadığı için bu bir davranış değişikliği sayılmaz, yine de not edilir.

### Etkilenen mevcut acceptance example'ler
Yok

### Protected rule'lar
Yok

## Davranış değişiklikleri
Yok
