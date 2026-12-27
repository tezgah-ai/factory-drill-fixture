# Not için paylaşım linki

## Neden

Kullanıcı notunu arkadaşıyla paylaşmak istiyor. Bugün bunun tek yolu notun numarasını söylemek; numaralar tahmin edilebilir ve paylaşıma özel bir adres yok. Kullanıcı, paylaşım linkinin yeterli olduğunu belirtti. Linki yanlış kişiye gönderirse iptal edebilmek de istiyor.

## Ne değişiyor

- Her not için tahmin edilemeyen bir paylaşım linki oluşturulabilir: `POST /notes/{id}/share`.
- Link `GET /shared/{token}` ile açılır ve yalnızca o notun metnini ve rengini gösterir.
- Link yalnızca okumaya yarar; not silinince ya da süresi dolunca çalışmaz.
- Link `DELETE /notes/{id}/share` ile iptal edilir; not silinmez. Not yeniden paylaşılırsa yeni bir link verilir.

## Kullanıcı

Notunu bir arkadaşına göstermek isteyen not sahibi ve linki alan arkadaş.

## Kapsam dışı

- Notları gizli yapmak, hesap, oturum ya da erişim kısıtı. `GET /notes` ve `GET /notes/{id}` herkese açık kalır.
- Linki alan kişinin daha önce gördüğü ya da kopyaladığı içeriği geri almak.
- Linke ayrı bir süre vermek.
- Linkin açtığı görsel bir web sayfası; cevap JSON'dur.
- Linki e-posta ya da mesajla göndermek.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture`

### Mevcut durum

- Bir notu numarasını bilen herkes okuyabiliyor: `factory-drill-fixture:services/api/src/app/server.py:47`
- Notların listesi herkese açık: `factory-drill-fixture:services/api/src/app/server.py:52`
- Paylaşım endpoint'i yok; tanımsız adresler `404` ve `Bulunamadı` döner: `factory-drill-fixture:services/api/src/app/server.py:124`
- Notlar bellekte tutuluyor: `factory-drill-fixture:services/api/src/app/notes.py:47`
- Silinen notların kimliği yeniden kullanılmıyor: `AC-notes-007`
- Süresi dolan notlar depodan siliniyor: `factory-drill-fixture:services/api/src/app/notes.py:107`

### Değişecekler ve eklenecekler

- `POST /notes/{id}/share` endpoint'i eklenir.
- `GET /shared/{token}` endpoint'i eklenir.
- `DELETE /notes/{id}/share` endpoint'i eklenir.
- Not deposu her paylaşılan notun link anahtarını tutar; not silinince ya da link iptal edilince anahtar da silinir.
- Mevcut not endpoint'lerinin cevapları değişmez.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

Yok
