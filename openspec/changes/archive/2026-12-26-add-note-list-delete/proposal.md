# Notları listeleme ve silme

## Neden

Kullanıcı not oluşturabiliyor, ama bir notu yalnızca kimliğini biliyorsa okuyabiliyor. Yazdığı notların hepsini göremiyor ve istemediği notu silemiyor.

## Ne değişiyor

- `GET /notes` bütün notları oluşturulma sırasıyla (en eski önce) döner.
- `DELETE /notes/{id}` verilen notu siler.

## Kullanıcı

API ile not oluşturan kullanıcı.

## Kapsam dışı

- Kullanıcı hesabı, oturum ve not sahipliği: API'ye erişen herkes bütün notları görür ve silebilir.
- Sayfalama, arama, filtreleme ve sıralama seçenekleri.
- Toplu silme, silineni geri alma ve not düzenleme.
- Notların kalıcı saklanması: notlar bugünkü gibi bellekte tutulur.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture`: tek repo.

### Mevcut durum

- Notlar bellekte, kimliğe göre bir sözlükte tutulur; depoda yalnızca oluşturma ve okuma vardır. `factory-drill-fixture:services/api/src/app/notes.py:12`
- Kimlikler artan bir sayaçtan verilir. `factory-drill-fixture:services/api/src/app/notes.py:15`
- Notlar için yalnızca `POST /notes` ve `GET /notes/{id}` route'ları vardır. `factory-drill-fixture:services/api/src/app/server.py:46`
- Bugün `GET /notes` ve `DELETE /notes/{id}` istekleri `404` ve `{"error": "Bulunamadı"}` döner. `factory-drill-fixture:services/api/src/app/server.py:66`
- Her cevap bir JSON gövdesiyle gönderilir; gövdesiz cevap yolu yoktur. `factory-drill-fixture:services/api/src/app/server.py:68`
- Mevcut spec yalnızca not oluşturma, okuma ve boş not reddini tanımlar. `openspec/specs/notes/spec.md`

### Değişecekler ve eklenecekler

- Not deposuna listeleme ve silme eklenecek.
- API'ye `GET /notes` ve `DELETE /notes/{id}` route'ları eklenecek; bugün `404` dönen bu istekler artık başarılı cevap verebilecek.
- Başarılı silme için gövdesiz `204` cevabı desteklenecek.
- Not oluşturma ve okuma davranışı değişmeyecek.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

Yok
