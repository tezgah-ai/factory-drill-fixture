# Not renklerini kaldırma

## Neden

Issue'ya göre not renklerini kimse kullanmıyor.

## Ne değişiyor

Notların rengi kalkıyor. Not oluştururken gönderilen `color` alanı, değeri ne olursa olsun, yok sayılır. Hiçbir not cevabı ve paylaşım linki cevabı `color` alanı taşımaz.

## Kullanıcı

API ile not oluşturan, okuyan ve paylaşan kullanıcı ile paylaşım linkini açan kişi.

## Kapsam dışı

- `color` gönderen isteği hata ile reddetmek.
- Etiketlerde, aramada, silmede ve selamlamada davranış değişikliği.
- Rengin yerine yeni bir işaretleme özelliği eklemek.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture`: tek repo.

### Mevcut durum

- `POST /notes` isteğindeki `color` alanı depoya iletiliyor: `factory-drill-fixture:services/api/src/app/server.py:42`
- `yellow`, `blue`, `green`, `red` değerleri küçük harfle saklanıyor, başka değer `400` ve `Renk yellow, blue, green ya da red olmalı` alıyor: `factory-drill-fixture:services/api/src/app/notes.py:86`
- Renkli notun okuma ve liste cevapları `color` alanını taşıyor: `factory-drill-fixture:services/api/src/app/notes.py:94`
- Paylaşım linki `text` ve varsa `color` döndürüyor: `factory-drill-fixture:services/api/src/app/server.py:105`
- `PATCH /notes/{id}` gövdesindeki `color` alanı bugün de yok sayılıyor: `factory-drill-fixture:services/api/src/app/server.py:64`
- Notlar bellekte tutuluyor, kalıcı bir renk verisi yok: `factory-drill-fixture:services/api/src/app/notes.py:76`

### Değişecekler ve eklenecekler

- `POST /notes`: geçerli renkle gelen istek yine `201` alır, ama not renksiz kaydedilir ve cevapta `color` olmaz (değişir).
- `POST /notes`: geçersiz renkle gelen istek bugün `400` alıyor, bundan sonra `201` alır (değişir).
- `GET /notes`, `GET /notes/{id}`, `PATCH /notes/{id}` ve `GET /shared/{token}` cevaplarında `color` olmaz (değişir).
- Renk doğrulaması ve renk hata mesajı koddan kalkar.

### Etkilenen mevcut acceptance example'ler

- AC-notes-012
- AC-notes-013
- AC-notes-014
- AC-notes-015
- AC-notes-016
- AC-notes-017
- AC-notes-018
- AC-notes-019
- AC-notes-028
- AC-notes-034
- AC-notes-041
- AC-sharing-005
- AC-sharing-006

### Protected rule'lar

Yok

## Davranış değişiklikleri

- `AC-notes-012`: bugün renkli not oluşturulup renkle okunuyor → kaldırılıyor; renk özelliği kalkıyor.
- `AC-notes-013`: bugün listede notun rengi görünüyor → kaldırılıyor; renk özelliği kalkıyor.
- `AC-notes-014`: bugün dört renk kabul edilip döndürülüyor → kaldırılıyor; renk özelliği kalkıyor.
- `AC-notes-015`: bugün büyük harfli renk küçük harfle dönüyor → kaldırılıyor; renk özelliği kalkıyor.
- `AC-notes-016`: bugün renksiz notun cevabında `color` yok → kaldırılıyor; artık bütün notlar renksiz (`AC-notes-069`).
- `AC-notes-017`: bugün `null` renk renksiz not oluşturuyor → kaldırılıyor; her değer yok sayılıyor (`AC-notes-070`).
- `AC-notes-018`: bugün listede olmayan renk `400` alıyor → kaldırılıyor; istek `201` alır (`AC-notes-070`).
- `AC-notes-019`: bugün metin olmayan ya da boş renk `400` alıyor → kaldırılıyor; istek `201` alır (`AC-notes-070`).
- `AC-notes-028`: bugün arama sonucunda renk korunuyor → kaldırılıyor; korunacak renk kalmıyor.
- `AC-notes-034`: bugün toplu silme örneğinde notlardan biri renkli → bu işten sonra iki sıradan notla yapılır; silme davranışı aynı.
- `AC-notes-041`: bugün düzenleme notun rengini koruyor → kaldırılıyor; düzenleme cevabında renk yok (`AC-notes-071`).
- `AC-sharing-005`: bugün linkten `text` ve `color` dönüyor → bu işten sonra yalnızca `text` döner.
- `AC-sharing-006`: bugün renksiz notun linkinde `color` yok → kaldırılıyor; `AC-sharing-005` bunu kapsıyor.
- Not oluşturma ve okuma: bugün kayıt `color` ve `tags` alanlarının geçerli olmasına bağlı → bu işten sonra yalnızca `tags` alanına bağlı.
