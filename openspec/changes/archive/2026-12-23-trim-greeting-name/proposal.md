# Selamlamada isim boşluklarını kırp

## Neden
Bugün `name=%20Ada%20` isteği `Merhaba,  Ada !` döndürüyor; yalnızca boşluk verilince `Merhaba,    !` çıkıyor. Bu bir hatadır.

## Ne değişiyor
`GET /greeting` isteğinde `name` değerinin başındaki ve sonundaki boşluklar kırpılır. Kırpma sonucu boş kalan `name`, verilmemiş gibi ele alınır (`Merhaba, dünya!`). 50 karakter sınırı kırpılmış isme uygulanır.

## Kullanıcı
API'yi çağıran istemciler ve geliştiriciler.

## Kapsam dışı
- `notes` capability'sinde ve `/health`, `/notes` endpoint'lerinde değişiklik.
- İsmin ortasındaki boşlukların değiştirilmesi ve karakter türü doğrulaması.
- Yeni dependency eklenmesi.

## Kısıtlar
Yok

## Başarı kriterleri
Yok

## Etki analizi

### Etkilenen repolar ve sıra
1. `factory-drill-fixture`

### Mevcut durum
- `greeting` handler'ı `name` değerini olduğu gibi kullanır, kırpma yapmaz: `factory-drill-fixture:services/api/src/app/server.py:58`
- Uzunluk kontrolü ham değer üzerinde yapılır: `factory-drill-fixture:services/api/src/app/server.py:59`
- Boş `name` için `dünya` yedeği kullanılır; yalnızca boşluktan oluşan değer bunu tetiklemez: `factory-drill-fixture:services/api/src/app/server.py:61`
- Mevcut selamlama senaryoları kırpılacak boşluk içermez: AC-greeting-001, AC-greeting-003, AC-greeting-004, AC-greeting-005
- Boşluklu isim için mevcut bir senaryo yoktur: `openspec/specs/greeting/spec.md`

### Değişecekler ve eklenecekler
- `server.py`'deki `greeting` handler'ında `name` önce kırpılır; uzunluk kontrolü ve `dünya` yedeği kırpılmış değere uygulanır.
- `greeting` capability'sine AC-greeting-006..008 senaryoları, unit test ve acceptance test eklenir.

### Etkilenen mevcut acceptance example'ler
Yok

### Protected rule'lar
Yok

## Davranış değişiklikleri
Yok
