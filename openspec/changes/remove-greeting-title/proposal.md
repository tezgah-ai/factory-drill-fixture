# Selamlamadan ünvanı kaldırma

## Neden

Selamlamadaki ünvan özelliğini kullanan yok; kaldırılması isteniyor.

## Ne değişiyor

`GET /greeting` artık `title` query parametresini dikkate almaz. Parametreyi gönderen istek hata almaz; cevap ünvansız döner (`?name=Ada&title=dr` → `Merhaba, Ada!`). Türkçe ve İngilizce mesaj için aynıdır.

## Kullanıcı

`GET /greeting` endpoint'ini çağıran istemci.

## Kapsam dışı

- `title` gönderen isteği hata ile reddetmek.
- `name` içine yazılmış ünvanı ayıklamak (`?name=Dr.%20Ada` yine `Merhaba, Dr. Ada!` döner).
- Ad uzunluğu sınırını, `ziyaretçi` kuralını ve dil seçimini değiştirmek.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture` (tek repo)

### Mevcut durum

- Tanınan ünvanlar sabit bir eşlemede tutuluyor: `factory-drill-fixture:services/api/src/app/server.py:46`
- Ad doluysa tanınan `title` adın önüne ekleniyor; `?name=Ada&title=dr` bugün 200 ve `Merhaba, Dr. Ada!` döner: `factory-drill-fixture:services/api/src/app/server.py:57`
- `?name=Ada&title=muh` bugün `Merhaba, Müh. Ada!` döner: `AC-greeting-025`
- `?name=Ada&title=doc&lang=en` bugün `Hello, Doç. Dr. Ada!` döner: `AC-greeting-023`
- Ünvan davranışı spec'te ayrı bir gereksinim: `openspec/specs/greeting/spec.md`
- Ünvanı doğrulayan unit test'ler var: `factory-drill-fixture:services/api/tests/test_greeting.py:74`
- Ünvanı doğrulayan acceptance test'ler var: `factory-drill-fixture:acceptance/greeting/test_greeting.py:57`

### Değişecekler ve eklenecekler

- Tanınan `title` ve ad taşıyan isteğin cevabı değişir: ünvan artık eklenmez.
- "Ünvanla selamlama" gereksinimi kaldırılır.
- "İngilizce selamlama" gereksinimi kaldırılır; ünvanla ilgisi olmayan senaryoları "İngilizce mesaj" gereksinimine değişmeden taşınır.
- "Adla selamlama" gereksiniminin metni `title` parametresinin yok sayıldığını söyler.
- `AC-greeting-027` ve `AC-greeting-028` eklenir.
- Ünvan bekleyen mevcut unit test ve acceptance test'ler yeni davranışa göre güncellenir ya da kaldırılır.

### Etkilenen mevcut acceptance example'ler

- `AC-greeting-008`
- `AC-greeting-009`
- `AC-greeting-010`
- `AC-greeting-011`
- `AC-greeting-012`
- `AC-greeting-013`
- `AC-greeting-014`
- `AC-greeting-015`
- `AC-greeting-023`
- `AC-greeting-024`
- `AC-greeting-025`
- `AC-greeting-026`

### Protected rule'lar

Yok

## Davranış değişiklikleri

- `AC-greeting-008`: bugün `title=dr` ile `Merhaba, Dr. Ada!` döner → kaldırılıyor (ünvan özelliği kalkıyor; cevap `Merhaba, Ada!` olur).
- `AC-greeting-009`: bugün `title=av` ile `Merhaba, Av. Ada!` döner → kaldırılıyor (ünvan özelliği kalkıyor).
- `AC-greeting-010`: bugün `title=prof` ile `Merhaba, Prof. Dr. Ada!` döner → kaldırılıyor (ünvan özelliği kalkıyor).
- `AC-greeting-011`: bugün `title=doc` ile `Merhaba, Doç. Dr. Ada!` döner → kaldırılıyor (ünvan özelliği kalkıyor).
- `AC-greeting-012`: bugün `title=DR` ile `Merhaba, Dr. Ada!` döner → kaldırılıyor (ünvan özelliği kalkıyor).
- `AC-greeting-013`: bugün tanınmayan `title` yok sayılır → kaldırılıyor (her `title` değeri yok sayılacağı için ayrı kural kalmıyor).
- `AC-greeting-014`: bugün adsız `title=dr` isteği `Merhaba, ziyaretçi!` döner → kaldırılıyor (ünvan senaryosu; cevap aynı kalır).
- `AC-greeting-015`: bugün 80 karakterlik ad ve `title=dr` ile mesajda `Dr.` bulunur → kaldırılıyor (ünvan özelliği kalkıyor; ad sınırı aynı kalır).
- `AC-greeting-023`: bugün `title=doc&lang=en` ile `Hello, Doç. Dr. Ada!` döner → kaldırılıyor (cevap `Hello, Ada!` olur).
- `AC-greeting-024`: bugün adsız `title=dr&lang=en` isteği `Hello, visitor!` döner → kaldırılıyor (ünvan senaryosu; cevap aynı kalır).
- `AC-greeting-025`: bugün `title=muh` ile `Merhaba, Müh. Ada!` döner → kaldırılıyor (ünvan özelliği kalkıyor; cevap `Merhaba, Ada!` olur).
- `AC-greeting-026`: bugün `title=müh` tanınmaz ve `Merhaba, Ada!` döner → kaldırılıyor (her `title` değeri yok sayılacağı için ayrı kural kalmıyor; cevap aynı kalır).
