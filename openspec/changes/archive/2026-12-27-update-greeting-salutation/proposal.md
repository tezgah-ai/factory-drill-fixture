# Daha samimi selam

## Neden

Türkçe selamlamadaki `Merhaba` çok resmi duruyor. İstenen, selamın biraz daha samimi olması.

## Ne değişiyor

`GET /greeting` Türkçe mesajda `Merhaba` yerine `Selam` kullanır: İstanbul saati 05:00–11:59 dışında mesaj `Selam, <ad>!`, ad kullanılamadığında `Selam, ziyaretçi!` olur. Sabah saatlerinde `Günaydın` kullanılmaya devam eder.

## Kullanıcı

`GET /greeting` endpoint'ini çağıran istemci. İstemcinin isteğini değiştirmesi gerekmez.

## Kapsam dışı

- Sabah selamı: 05:00–11:59 arasında `Günaydın` ve bu saat aralığı değişmez.
- İngilizce mesaj: `lang=en` ile `Hello` kullanılmaya devam eder.
- `ziyaretçi` sözcüğünün ve noktalama biçiminin değişmesi.
- Selamın istemci tarafından seçilebilmesi (yeni query parametresi).

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture`: tek repo.

### Mevcut durum

- Türkçe selam İstanbul saati 05:00–11:59 arasında `Günaydın`, diğer saatlerde `Merhaba`; İngilizce selam her saatte `Hello`: `factory-drill-fixture:services/api/src/app/server.py:91`
- Sabah saatleri dışında `GET /greeting?name=Ada` bugün `{"message": "Merhaba, Ada!"}` döner: AC-greeting-001
- Sabah saatleri dışında ad yoksa, boşsa ya da yalnızca boşluksa bugün `{"message": "Merhaba, ziyaretçi!"}` döner: `factory-drill-fixture:services/api/src/app/server.py:93`
- Unit test'ler `Merhaba` bekliyor: `factory-drill-fixture:services/api/tests/test_greeting.py:55`
- Acceptance test'ler de sabah dışında `Merhaba` bekliyor: `factory-drill-fixture:acceptance/greeting/test_greeting.py:9`

### Değişecekler ve eklenecekler

- Türkçe mesajın sabah dışındaki selamı `Merhaba` yerine `Selam` olarak **değişir**.
- Unit test'lerdeki `Merhaba` beklentileri yeni selama göre güncellenir.

### Etkilenen mevcut acceptance example'ler

- AC-greeting-001
- AC-greeting-002
- AC-greeting-003
- AC-greeting-004
- AC-greeting-005
- AC-greeting-020
- AC-greeting-021
- AC-greeting-027
- AC-greeting-029

### Protected rule'lar

Yok

## Davranış değişiklikleri

- `AC-greeting-001`: bugün sabah dışında `Merhaba, Ada!` → bu işten sonra `Selam, Ada!`
- `AC-greeting-002`: bugün sabah dışında ad verilmeyince `Merhaba, ziyaretçi!` → bu işten sonra `Selam, ziyaretçi!`
- `AC-greeting-003`: bugün sabah dışında boş ada `Merhaba, ziyaretçi!` → bu işten sonra `Selam, ziyaretçi!`
- `AC-greeting-004`: bugün sabah dışında boşluktan oluşan ada `Merhaba, ziyaretçi!` → bu işten sonra `Selam, ziyaretçi!`
- `AC-greeting-005`: bugün sabah dışında 80 karakterlik ada `Merhaba, <ad>!` → bu işten sonra `Selam, <ad>!`
- `AC-greeting-020`: bugün sabah dışında `lang=tr` ile `Merhaba, Ada!` → bu işten sonra `Selam, Ada!`
- `AC-greeting-021`: bugün sabah dışında tanınmayan `lang` ile `Merhaba, Ada!` → bu işten sonra `Selam, Ada!`
- `AC-greeting-027`: bugün sabah dışında `title` ile `Merhaba, Ada!` → bu işten sonra `Selam, Ada!`
- `AC-greeting-029`: bugün sabah dışında `Merhaba, Ayşe!` → bu işten sonra `Selam, Ayşe!`
