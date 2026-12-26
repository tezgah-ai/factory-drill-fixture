# Müh. ünvanıyla selamlama

## Neden

Selamlamada `Prof.` ve `Müh.` ünvanlarının da olması isteniyor. `Prof.` bugün `title=prof` ile `Prof. Dr.` olarak zaten var; eksik olan `Müh.`.

## Ne değişiyor

`GET /greeting` isteğinin `title` parametresi `muh` değerini de tanır ve adın önüne `Müh.` koyar (`Merhaba, Müh. Ada!`). `prof` değeri bugünkü gibi `Prof. Dr.` verir.

## Kullanıcı

API'yi çağıran istemci.

## Kapsam dışı

- `Dr.` içermeyen ayrı bir `Prof.` ünvanı eklemek ya da `prof` değerinin karşılığını değiştirmek.
- `müh` gibi Türkçe harfli ya da `muhendis` gibi başka yazımları tanımak.
- Birden fazla ünvanı birleştirmek (`Prof. Dr. Müh.`).

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture` (tek repo).

### Mevcut durum

- Tanınan ünvanlar `dr`, `av`, `prof`, `doc`: `factory-drill-fixture:services/api/src/app/server.py:46`
- `title=prof` bugün `Prof. Dr.` verir: AC-greeting-010
- `?name=Ada&title=muh` bugün 200 ve `Merhaba, Ada!` döner, çünkü tanınmayan değer yok sayılır: `factory-drill-fixture:services/api/src/app/server.py:57`
- Ünvan değeri küçük harfe çevrilerek eşleşir: `factory-drill-fixture:services/api/src/app/server.py:57`

### Değişecekler ve eklenecekler

- Mevcut davranış değişir: `title=muh` ve bir ad taşıyan isteğin cevabı artık `Müh.` içerir.
- Öteki `title` değerlerinin cevabı değişmez.
- "Ünvanla selamlama" gereksinimine `muh` → `Müh.` eşlemesi ve yeni senaryolar eklenir; mevcut senaryolar aynı kalır.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

- `Ünvanla selamlama`: bugün `title=muh` yok sayılır (`?name=Ada&title=muh` → `Merhaba, Ada!`) → bu işten sonra ünvan adın önüne eklenir (`Merhaba, Müh. Ada!`).
