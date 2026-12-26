# Notlara renk

## Neden

Kullanıcı notlarına renk vererek onları birbirinden ayırabilmek istiyor. Bugün bir not yalnızca kimlik ve metin taşıyor.

## Ne değişiyor

Not oluştururken isteğe bağlı bir `color` alanı verilebilecek. Geçerli değerler `yellow` (sarı), `blue` (mavi), `green` (yeşil) ve `red` (kırmızı). Renk, not okunurken ve listelenirken geri döner. Listede olmayan bir değer reddedilir.

## Kullanıcı

API üzerinden not oluşturan ve okuyan kullanıcı.

## Kapsam dışı

- Var olan bir notun rengini değiştirmek ya da kaldırmak.
- Renge göre filtreleme ya da sıralama.
- Dört renk dışındaki renkler, hex kodları ve Türkçe renk adları.
- Renksiz notlara varsayılan renk atamak.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture`: tek repo.

### Mevcut durum

- Bir not yalnızca `id` ve `text` alanlarından oluşur: `factory-drill-fixture:services/api/src/app/notes.py:32`
- `POST /notes` gövdeden yalnızca `text` alanını alır. Bugün `color` alanı taşıyan bir istek, değeri ne olursa olsun (`"mor"`, `5`), metin geçerliyse `201` döner ve `color` yok sayılır: `factory-drill-fixture:services/api/src/app/server.py:26`
- Var olan bir notu güncelleyen bir endpoint yoktur: `factory-drill-fixture:services/api/src/app/server.py:61`
- Notlar bellekte tutulur, taşınacak kalıcı veri yoktur: `factory-drill-fixture:services/api/src/app/notes.py:21`

### Değişecekler ve eklenecekler

- `POST /notes` isteğe bağlı `color` alanını kabul edip saklayacak.
- `GET /notes/{id}` ve `GET /notes`, rengi olan notlarda `color` alanını döndürecek. Renksiz notların cevabı bugünküyle aynı kalacak.
- Değişen davranış: listede olmayan bir `color` değeri taşıyan istek bugün `201` dönüyor, bu işten sonra `400` dönecek ve not kaydedilmeyecek.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

- `Not oluşturma ve okuma`: bugün geçerli metinli bir istek `color` alanında ne olursa olsun `201` döner ve alan yok sayılır → bu işten sonra geçerli bir renk saklanır, geçersiz bir değer `400` ile reddedilir.
