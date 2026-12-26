# İngilizce selamlama

## Neden

Selamlama bugün yalnızca Türkçe alınabiliyor. İstemciler selamlamayı İngilizce de alabilmek istiyor.

## Ne değişiyor

`GET /greeting` isteğe bağlı bir `lang` query parametresi alır. `lang=en` İngilizce mesaj döndürür (`Hello, Ada!`; ad yoksa `Hello, visitor!`). Ünvan İngilizce mesajda da aynı yazımla eklenir (`Hello, Dr. Ada!`). Parametre yoksa ya da başka bir değer taşıyorsa mesaj bugünkü gibi Türkçedir.

## Kullanıcı

API'yi çağıran istemci.

## Kapsam dışı

- Türkçe ve İngilizce dışındaki diller.
- Dili `Accept-Language` header'ından seçmek.
- Hata mesajlarını İngilizceye çevirmek.
- Ünvanları İngilizceye çevirmek.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture` (tek repo).

### Mevcut durum

- `GET /greeting` `lang` parametresini okumaz; `?name=Ada&lang=en` bugün 200 ve `Merhaba, Ada!` döner: `factory-drill-fixture:services/api/src/app/server.py:56`
- Boş ya da yalnızca boşluktan oluşan adda `ziyaretçi` kullanılır; `?lang=en` bugün `Merhaba, ziyaretçi!` döner: `factory-drill-fixture:services/api/src/app/server.py:54`
- Tanınan `title` değeri adın önüne eklenir; `?name=Ada&title=doc&lang=en` bugün `Merhaba, Doç. Dr. Ada!` döner: `factory-drill-fixture:services/api/src/app/server.py:55`
- 80 karakterden uzun ad Türkçe bir `error` mesajıyla 400 alır: `factory-drill-fixture:services/api/src/app/server.py:52`
- İngilizce mesaj içeren bir senaryo yok: `openspec/specs/greeting/spec.md`

### Değişecekler ve eklenecekler

- Mevcut davranış değişir: `lang=en` taşıyan isteğin başarılı cevabı artık Türkçe değil İngilizcedir.
- `lang` parametresi olmayan ya da `en` dışında değer taşıyan isteklerin cevabı değişmez.
- `greeting` capability'sine "İngilizce selamlama" gereksinimi eklenir.
- "Adla selamlama" gereksiniminin metnine İngilizce mesaj için bir cümle eklenir; senaryoları aynı kalır.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

- `Adla selamlama`: bugün `lang` parametresi yok sayılır (`?name=Ada&lang=en` → `Merhaba, Ada!`) → bu işten sonra `lang=en` ile mesaj İngilizce olur (`Hello, Ada!`).
