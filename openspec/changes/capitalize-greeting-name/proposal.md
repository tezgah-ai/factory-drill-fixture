# Selamda ad büyük harfle başlasın

## Neden

Kullanıcı adını küçük harfle yazdığında selam da küçük harfle çıkıyor (`Merhaba, ada!`). Kullanıcı, adının selamda büyük harfle başlamasını istiyor.

## Ne değişiyor

`GET /greeting` mesajında verilen adın ilk karakteri büyük harfe çevrilir. Adın geri kalanı yazıldığı gibi kalır. Türkçe mesajda `i` → `İ`, `ı` → `I`; İngilizce mesajda (`lang=en`) `i` → `I` olur.

## Kullanıcı

`GET /greeting` endpoint'ine ad veren API istemcisi.

## Kapsam dışı

- Adın ilk harfinden sonraki harfleri değiştirmek: ikinci ve sonraki kelimeler büyütülmez, büyük yazılmış harfler küçültülmez.
- Varsayılan adları (`ziyaretçi`, `visitor`) büyük harfle yazmak.
- Adın baştaki ve sondaki boşluklarını kırpmak.
- Notlar (`/notes`) üzerinde herhangi bir değişiklik.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture` (tek repo).

### Mevcut durum

- Verilen ad mesaja olduğu gibi yazılıyor; `name=ada` bugün `Merhaba, ada!` döner: `factory-drill-fixture:services/api/src/app/server.py:57`
- Baştaki boşluk korunuyor; `name=%20ada` bugün `Merhaba,  ada!` (iki boşluk) döner: `factory-drill-fixture:services/api/src/app/server.py:57`
- Boş ya da yalnızca boşluktan oluşan adda `ziyaretçi` / `visitor` kullanılıyor: `factory-drill-fixture:services/api/src/app/server.py:55`
- 80 karakter sınırı, gelen ad üzerinde kontrol ediliyor: `factory-drill-fixture:services/api/src/app/server.py:51`
- 80 adet `ş` gönderildiğinde bugün 80 adet `ş` aynen döner: AC-greeting-005

### Değişecekler ve eklenecekler

- Küçük harfle başlayan adlar için cevap **değişir**: ilk karakter büyük harfle döner (`Merhaba, ada!` → `Merhaba, Ada!`).
- AC-greeting-005'in beklenen mesajı değişir: 80 adet `ş` gönderilince `Ş` + 79 adet `ş` döner.
- Yeni bir gereksinim ve senaryoları eklenir: AC-greeting-029 – AC-greeting-037.
- Uzunluk sınırı, hata cevapları ve varsayılan adlar aynı kalır.

### Etkilenen mevcut acceptance example'ler

- AC-greeting-005

### Protected rule'lar

Yok

## Davranış değişiklikleri

- `AC-greeting-005`: bugün 80 adet `ş` gönderilince mesajda ad aynen döner → bu işten sonra adın ilk harfi `Ş`, kalan 79 harfi `ş` olur.
