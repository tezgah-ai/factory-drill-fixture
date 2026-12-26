# Ünvanla selamlama

## Neden

Doktor, avukat gibi ünvanı olan kişiler ünvanlarıyla selamlanmak isteniyor (`Dr. Ada`, `Av. Ada`).

## Ne değişiyor

`GET /greeting` isteğe bağlı bir `title` query parametresi alır. Tanınan değerler ve mesajdaki karşılıkları: `dr` → `Dr.`, `av` → `Av.`, `prof` → `Prof. Dr.`, `doc` → `Doç. Dr.`.

## Kullanıcı

API'yi çağıran istemci.

## Kapsam dışı

- Listedeki dört ünvan dışındaki ünvanlar ve istemcinin serbest metin ünvan göndermesi.
- Ünvanı addan ya da başka bir bilgiden tahmin etmek.
- `name` içine zaten yazılmış ünvanı ayıklamak ya da tekrarını önlemek.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture` (tek repo).

### Mevcut durum

- `GET /greeting` yalnızca `name` parametresini okur; `title` yok sayılır, `?name=Ada&title=dr` bugün 200 ve `Merhaba, Ada!` döner: `factory-drill-fixture:services/api/src/app/server.py:37`
- Boş ya da yalnızca boşluktan oluşan adda `ziyaretçi` kullanılır: `factory-drill-fixture:services/api/src/app/server.py:40`
- 80 karakterden uzun ad 400 alır: `factory-drill-fixture:services/api/src/app/server.py:38`
- Ünvan içeren bir senaryo yok: `openspec/specs/greeting/spec.md`

### Değişecekler ve eklenecekler

- Mevcut davranış değişir: tanınan bir `title` ve bir ad taşıyan isteğin cevabı artık ünvanı içerir.
- `title` parametresi olmayan ya da tanınmayan değer taşıyan isteklerin cevabı değişmez.
- `greeting` capability'sine "Ünvanla selamlama" gereksinimi eklenir.
- "Adla selamlama" gereksiniminin cümlesine ünvana atıf eklenir; senaryoları aynı kalır.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

- `Adla selamlama`: bugün `title` parametresi yok sayılır (`?name=Ada&title=dr` → `Merhaba, Ada!`) → bu işten sonra tanınan ünvan adın önüne eklenir (`Merhaba, Dr. Ada!`).
