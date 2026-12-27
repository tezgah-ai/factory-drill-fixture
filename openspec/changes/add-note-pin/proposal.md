# Not sabitleme

## Neden

Kullanıcı önemli notunun hep listenin en üstünde durmasını istiyor. Bugün liste yalnızca oluşturulma sırasını izliyor; eski notlar önde, sonradan yazılan önemli bir not altta kalıyor.

## Ne değişiyor

- Bir not `POST /notes/{id}/pin` ile sabitlenir, `DELETE /notes/{id}/pin` ile sabitliği kaldırılır.
- Sabit notlar `GET /notes` cevabında (arama ve etiket filtresi dahil) öteki notlardan önce gelir.
- Sabit not cevaplarda `pinned: true` alanını taşır.

## Kullanıcı

Not tutan ve bazı notlarını her zaman ilk sırada görmek isteyen kullanıcı.

## Kapsam dışı

- Sabit notların süresini uzatmak: sabit not da oluşturulmasından 30 gün sonra silinir.
- Sabit notları toplu silmeden korumak.
- Sabit notları kendi aralarında elle sıralamak.
- Not oluştururken ya da düzenlerken `pinned` alanıyla sabitlemek.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture` (tek repo)

### Mevcut durum

- `GET /notes` notları oluşturulma sırasıyla verir: `factory-drill-fixture:services/api/src/app/notes.py:107`
- Arama ve etiket filtresi aynı sırayı kullanır: `factory-drill-fixture:services/api/src/app/notes.py:112`, `factory-drill-fixture:services/api/src/app/notes.py:117`
- Sabitleme adresi yoktur; tanınmayan istek `404` ve `Bulunamadı` alır: `factory-drill-fixture:services/api/src/app/server.py:153`
- Metin düzenleme notun öteki alanlarını korur: `factory-drill-fixture:services/api/src/app/notes.py:130`
- Süresi dolan her not silinir: `factory-drill-fixture:services/api/src/app/notes.py:185`
- Toplu silme bütün notları siler: `factory-drill-fixture:services/api/src/app/notes.py:141`
- Paylaşım adresi yalnızca `text` ve `color` döndürür: `factory-drill-fixture:services/api/src/app/server.py:105`

### Değişecekler ve eklenecekler

- Eklenecek: `POST /notes/{id}/pin` ve `DELETE /notes/{id}/pin`.
- Eklenecek: sabit notların cevaplarında `pinned: true`.
- Değişecek: en az bir not sabitken `GET /notes` sırası; sabit notlar öne geçer. Hiç sabit not yokken cevap bugünkünün aynısıdır.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

- `Notları listeleme`: bugün bütün notlar en eskiden en yeniye sıralanır → bu işten sonra sabit notlar önce gelir, her grup kendi içinde en eskiden en yeniye sıralanır.
- `Notlarda arama`: bugün eşleşen notlar oluşturulma sırasıyla gelir → bu işten sonra eşleşenlerin sabit olanları önce gelir, her grup oluşturulma sırasıyla listelenir.
- `Etikete göre bulma`: bugün etiketi taşıyan notlar oluşturulma sırasıyla gelir → bu işten sonra bunların sabit olanları önce gelir, her grup oluşturulma sırasıyla listelenir.
