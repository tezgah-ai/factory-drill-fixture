# Sabahları günaydın

## Neden

Selamlama günün her saatinde `Merhaba` diyor. İstenen, sabahları bunun yerine `Günaydın` demesi.

## Ne değişiyor

`GET /greeting` Türkçe mesajı İstanbul saatiyle 05:00 (dahil) ile 12:00 (hariç) arasında `Günaydın, <ad>!` olarak verir. Diğer saatlerde `Merhaba, <ad>!` kalır. Ad verilmediğinde de aynı kural geçerlidir (`Günaydın, ziyaretçi!`).

## Kullanıcı

`GET /greeting` endpoint'ini çağıran istemci. İstemcinin isteğini değiştirmesi gerekmez.

## Kapsam dışı

- İngilizce mesaj: `lang=en` her saatte `Hello` demeye devam eder.
- İstemcinin saatine ya da saat dilimine göre selamlama; yeni query parametresi eklenmez.
- Öğleden sonra, akşam ya da gece için ayrı selamlar (`İyi akşamlar` gibi).
- Sabah aralığının ya da saat diliminin ayarlanabilir olması.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture`: tek repo.

### Mevcut durum

- Türkçe selam her saatte `Merhaba`, İngilizce selam `Hello`; saate bakılmıyor: `factory-drill-fixture:services/api/src/app/server.py:54`
- `GET /greeting?name=Ada` bugün her saatte `{"message": "Merhaba, Ada!"}` döner: AC-greeting-001
- Ad yoksa, boşsa ya da yalnızca boşluksa `ziyaretçi` kullanılıyor: `factory-drill-fixture:services/api/src/app/server.py:55`
- 80 karakterden uzun ad 400 alıyor: `factory-drill-fixture:services/api/src/app/server.py:51`
- Mevcut unit test'ler `Merhaba` bekliyor ve saati sabitlemiyor: `factory-drill-fixture:services/api/tests/test_greeting.py:35`
- Mevcut acceptance test'ler de `Merhaba` bekliyor: `factory-drill-fixture:acceptance/greeting/test_greeting.py:9`

### Değişecekler ve eklenecekler

- Sabah saatlerinde Türkçe mesajın selamı `Merhaba` yerine `Günaydın` olarak **değişir**.
- Selamın saate göre seçilmesi eklenir; saat sunucunun yerel ayarından bağımsız olarak İstanbul saatidir (UTC+3).
- Mevcut unit test'ler saati sabitleyecek biçimde güncellenir ve sınır saatleri için yeni unit test'ler eklenir.

### Etkilenen mevcut acceptance example'ler

- AC-greeting-001
- AC-greeting-002
- AC-greeting-003
- AC-greeting-004
- AC-greeting-005
- AC-greeting-020
- AC-greeting-021
- AC-greeting-027

### Protected rule'lar

Yok

## Davranış değişiklikleri

- `AC-greeting-001`: bugün her saatte `Merhaba, Ada!` → bu işten sonra sabahları `Günaydın, Ada!`
- `AC-greeting-002`: bugün her saatte `Merhaba, ziyaretçi!` → bu işten sonra sabahları `Günaydın, ziyaretçi!`
- `AC-greeting-003`: bugün boş ada her saatte `Merhaba, ziyaretçi!` → bu işten sonra sabahları `Günaydın, ziyaretçi!`
- `AC-greeting-004`: bugün boşluktan oluşan ada her saatte `Merhaba, ziyaretçi!` → bu işten sonra sabahları `Günaydın, ziyaretçi!`
- `AC-greeting-005`: bugün 80 karakterlik ada her saatte `Merhaba, <ad>!` → bu işten sonra sabahları `Günaydın, <ad>!`
- `AC-greeting-020`: bugün `lang=tr` ile her saatte `Merhaba, Ada!` → bu işten sonra sabahları `Günaydın, Ada!`
- `AC-greeting-021`: bugün tanınmayan `lang` ile her saatte `Merhaba, Ada!` → bu işten sonra sabahları `Günaydın, Ada!`
- `AC-greeting-027`: bugün `title` ile her saatte `Merhaba, Ada!` → bu işten sonra sabahları `Günaydın, Ada!`
