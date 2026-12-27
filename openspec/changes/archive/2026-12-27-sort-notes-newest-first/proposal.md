# Notları en yeni üstte olacak şekilde sırala

## Neden

Not listesi en eski notu üstte gösteriyor. Kullanıcı en son oluşturduğu notu üstte görmek istiyor.

## Ne değişiyor

`GET /notes` notları oluşturulma zamanına göre, en yenisi önce olacak şekilde döndürür. Aynı sıra arama (`q`) ve etiket (`tag`) sonuçlarında da geçerlidir.

## Kullanıcı

Not oluşturup listeleyen, arayan ve etikete göre bulan kullanıcı.

## Kapsam dışı

- Sıralamayı seçtiren bir parametre ya da ayar eklemek (eski sıraya dönüş seçeneği yok).
- Düzenlenen notu üste taşımak ya da son düzenleme zamanına göre sıralamak.
- Bir notun içindeki etiketlerin sırasını değiştirmek.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

Yalnızca `factory-drill-fixture`.

### Mevcut durum

- `GET /notes` notları eklenme sırasıyla, en eskisi önce döndürür: `factory-drill-fixture:services/api/src/app/notes.py:110`
- Arama ve etiket filtresi aynı listeyi kullandığı için onlar da en eskiyi önce verir: `factory-drill-fixture:services/api/src/app/notes.py:115`, `factory-drill-fixture:services/api/src/app/notes.py:119`
- `q` ile `tag` birlikte verildiğinde filtre arama sonucunun sırasını korur: `factory-drill-fixture:services/api/src/app/server.py:58`
- Düzenlenen not listedeki yerini korur: `factory-drill-fixture:services/api/src/app/notes.py:129`
- Spec en eskinin önce gelmesini istiyor: `openspec/specs/notes/spec.md`, AC-notes-003
- Unit test eski sırayı doğruluyor: `factory-drill-fixture:services/api/tests/test_notes.py:35`

### Değişecekler ve eklenecekler

- `GET /notes` cevabındaki `notes` listesinin sırası tersine döner; bugün en üstte olan en eski not en alta iner.
- `q` ve `tag` sonuçlarının sırası da aynı şekilde değişir.
- Cevabın alanları, `count` değeri ve listede hangi notların yer aldığı değişmez.
- Yeni senaryo ya da endpoint eklenmez; sıraya bağlı mevcut senaryolar güncellenir.

### Etkilenen mevcut acceptance example'ler

- AC-notes-003
- AC-notes-020
- AC-notes-040
- AC-notes-054

### Protected rule'lar

Yok

## Davranış değişiklikleri

- `AC-notes-003`: bugün listede ilk oluşturulan not ikinciden önce geliyor → bu işten sonra ikinci oluşturulan not ilkinden önce gelir.
- `AC-notes-020`: bugün aramada `süt al`, `yarın süt iade et` notundan önce geliyor → bu işten sonra `yarın süt iade et` önce gelir.
- `AC-notes-040`: bugün düzenlenen (daha eski) not ikinci nottan önce geliyor → bu işten sonra yerini yine korur, ama ikinci (daha yeni) nottan sonra gelir.
- `AC-notes-054`: bugün etikete göre bulunan notlar en eskisi önce geliyor → bu işten sonra en yenisi önce gelir.
