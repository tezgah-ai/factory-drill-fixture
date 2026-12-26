# Bütün notları tek seferde silme

## Neden

Kullanıcı notlarını yalnızca tek tek, kimlik vererek silebiliyor. Hepsinden kurtulmak için not sayısı kadar istek göndermesi gerekiyor.

## Ne değişiyor

- `DELETE /notes` isteği kayıtlı bütün notları siler ve gövdesiz `204` döner.
- Sorgu parametresi taşıyan `DELETE /notes` isteği `400` ile reddedilir ve hiçbir not silinmez.

## Kullanıcı

Not API'sini kullanan ve bütün notlarını temizlemek isteyen kişi.

## Kapsam dışı

- Silinen notları geri alma ya da çöp kutusu.
- Yalnızca bir kısmını silme (aramaya, renge ya da kimlik listesine göre).
- Onay adımı ya da onay parametresi.
- Kullanıcı hesabı, oturum ve notların kişiye göre ayrılması.
- Cevapta silinen not sayısını döndürme.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture`: tek repo.

### Mevcut durum

- Silme yalnızca kimlikle yapılabiliyor: `DELETE /notes/{id}`. `factory-drill-fixture:services/api/src/app/server.py:66`
- Bugün `DELETE /notes` isteği, sorgu parametresi olsun olmasın, `404` ve `{"error": "Bulunamadı"}` döner. `factory-drill-fixture:services/api/src/app/server.py:85`
- Notların sahibi yok; liste, API'ye erişen herkese bütün notları verir. `factory-drill-fixture:services/api/src/app/notes.py:66`
- Notlar bellekte tutulur, silinen not geri getirilemez. `factory-drill-fixture:services/api/src/app/notes.py:37`
- Kimlikler artan bir sayaçtan verilir. `factory-drill-fixture:services/api/src/app/notes.py:39`
- Sorgu ayrıştırılırken değeri boş parametreler atılır. `factory-drill-fixture:services/api/src/app/server.py:83`

### Değişecekler ve eklenecekler

- Not deposuna bütün notları silen bir işlem eklenecek.
- API'ye `DELETE /notes` route'u eklenecek; bugün `404` dönen bu istek `204`, sorgu parametreliyse `400` dönecek.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

Yok
