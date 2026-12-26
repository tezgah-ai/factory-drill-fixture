# Daha samimi selam

## Neden

Türkçe selamlamadaki `Merhaba` çok resmi duruyor. İstenen, selamın biraz daha samimi olması.

## Ne değişiyor

`GET /greeting` Türkçe mesajı `Merhaba, <ad>!` yerine `Selam, <ad>!` olarak verir. Ad kullanılamadığında mesaj `Selam, ziyaretçi!` olur.

## Kullanıcı

`GET /greeting` endpoint'ini çağıran istemci. İstemcinin isteğini değiştirmesi gerekmez.

## Kapsam dışı

- İngilizce mesaj: `lang=en` ile `Hello` kullanılmaya devam eder.
- `ziyaretçi` sözcüğünün ve noktalama biçiminin değişmesi.
- Selamın istemci tarafından seçilebilmesi (yeni query parametresi).
- Saate göre selamlama; bu, ayrı bir işin (#227) konusudur.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture`: tek repo.

### Mevcut durum

- Türkçe selam `Merhaba`, İngilizce selam `Hello`: `factory-drill-fixture:services/api/src/app/server.py:70`
- `GET /greeting?name=Ada` bugün `{"message": "Merhaba, Ada!"}` döner: AC-greeting-001
- Ad yoksa, boşsa ya da yalnızca boşluksa bugün `{"message": "Merhaba, ziyaretçi!"}` döner: `factory-drill-fixture:services/api/src/app/server.py:72`
- Unit test'ler `Merhaba` bekliyor: `factory-drill-fixture:services/api/tests/test_greeting.py:35`
- Acceptance test'ler de `Merhaba` bekliyor: `factory-drill-fixture:acceptance/greeting/test_greeting.py:9`

### Değişecekler ve eklenecekler

- Türkçe mesajın selamı `Merhaba` yerine `Selam` olarak **değişir**.
- Unit test'lerdeki Türkçe beklentiler yeni selama göre güncellenir.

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

- `AC-greeting-001`: bugün `Merhaba, Ada!` → bu işten sonra `Selam, Ada!`
- `AC-greeting-002`: bugün ad verilmeyince `Merhaba, ziyaretçi!` → bu işten sonra `Selam, ziyaretçi!`
- `AC-greeting-003`: bugün boş ada `Merhaba, ziyaretçi!` → bu işten sonra `Selam, ziyaretçi!`
- `AC-greeting-004`: bugün boşluktan oluşan ada `Merhaba, ziyaretçi!` → bu işten sonra `Selam, ziyaretçi!`
- `AC-greeting-005`: bugün 80 karakterlik ada `Merhaba, <ad>!` → bu işten sonra `Selam, <ad>!`
- `AC-greeting-020`: bugün `lang=tr` ile `Merhaba, Ada!` → bu işten sonra `Selam, Ada!`
- `AC-greeting-021`: bugün tanınmayan `lang` ile `Merhaba, Ada!` → bu işten sonra `Selam, Ada!`
- `AC-greeting-027`: bugün `title` ile `Merhaba, Ada!` → bu işten sonra `Selam, Ada!`
