# Not etiketi

## Neden

Kullanıcı notlarını gruplayamıyor. İlgili notları bulmanın tek yolu metinde arama yapmak; bu da aranan kelime metinde geçmiyorsa işe yaramıyor.

## Ne değişiyor

Not oluştururken isteğe bağlı `tags` listesiyle nota etiket konabilir. Etiketler notla birlikte döner. `GET /notes?tag=<etiket>` yalnızca o etiketi taşıyan notları listeler.

## Kullanıcı

Not oluşturan ve notlarını konularına göre gruplayıp bulmak isteyen API kullanıcısı.

## Kapsam dışı

- Var olan bir nota sonradan etiket eklemek, etiketini değiştirmek ya da kaldırmak.
- Birden çok etiketle filtreleme.
- Kullanılan etiketlerin listesi ve etiket başına not sayısı.
- Etiketi yeniden adlandırmak ya da bütün notlardan silmek.
- Etikete göre toplu silme.
- `q` aramasının etiketlerde de arama yapması.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture` (tek repo)

### Mevcut durum

- Not oluşturma gövdeden yalnızca `text` ve `color` alanlarını okur; `tags` alanı taşıyan istek bugün `201` alır ve alan yok sayılır: `factory-drill-fixture:services/api/src/app/server.py:35`
- Saklanan notta `id`, `text` ve varsa `color` vardır: `factory-drill-fixture:services/api/src/app/notes.py:60`
- Metin düzenleme yalnızca `text` alanını değiştirir, notun öteki alanlarını korur: `factory-drill-fixture:services/api/src/app/notes.py:91`
- `PATCH /notes/{id}` gövdeden yalnızca `text` alanını okur; yanında `tags` gönderen istek bugün `200` alır ve alan yok sayılır: `factory-drill-fixture:services/api/src/app/server.py:53`
- Liste yalnızca `q` parametresini okur; `GET /notes?tag=iş` isteği bugün `200` ile bütün notları döner: `factory-drill-fixture:services/api/src/app/server.py:46`
- Aynı sorgu parametresi birden çok kez verilirse ilk değer kullanılır: `factory-drill-fixture:services/api/src/app/server.py:24`
- Aramada büyük/küçük harf ve i çeşitleri eşit sayılır: `factory-drill-fixture:services/api/src/app/notes.py:16`
- Sorgu parametreli `DELETE /notes` isteği reddedilir: `factory-drill-fixture:services/api/src/app/server.py:69`

### Değişecekler ve eklenecekler

- `POST /notes` isteğe bağlı `tags` alanını kabul eder. Bugün yok sayılan bu alan artık saklanır ve döner; geçersizse istek `400` alır.
- `GET /notes` isteğe bağlı `tag` parametresini kabul eder. Bugün bütün notları dönen `GET /notes?tag=...` isteği artık yalnızca eşleşen notları döner.
- `PATCH /notes/{id}` ile metni düzenlenen not etiketlerini korur; istekteki `tags` alanı bugünkü gibi yok sayılır.
- Etiketsiz notların cevabı değişmez.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

- `Not oluşturma ve okuma`: bugün geçerli `text` ve `color` taşıyan not, `tags` alanı ne olursa olsun kaydediliyor → bu işten sonra `tags` geçersizse not kaydedilmiyor ve cevap `400` oluyor.
- `Notları listeleme`: bugün arama ifadesi yoksa `tag` parametresi verilse de bütün notlar listeleniyor → bu işten sonra boş olmayan `tag` listeyi o etiketi taşıyan notlarla sınırlıyor.
