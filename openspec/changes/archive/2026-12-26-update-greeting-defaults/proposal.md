# Selamlamada varsayılan ad ve uzunluk sınırı

## Neden

Mevcut davranışı değiştiren bir isteğin, onaylı spec'i ve var olan testleri nasıl güncellediği sınanacak (gece deneyleri, D1).

## Ne değişiyor

`GET /greeting` isteğinde ad verilmediğinde, boş ya da yalnızca boşluktan oluştuğunda mesajda `dünya` yerine `ziyaretçi` kullanılır. Ad uzunluğu sınırı 50 karakterden 80 karaktere çıkar.

## Kullanıcı

API'yi çağıran istemci.

## Kapsam dışı

- `notes` davranışında herhangi bir değişiklik.
- Yeni dependency eklenmesi.
- Adın baştaki ve sondaki boşluklarının kırpılması; boş olmayan ad bugünkü gibi aynen kullanılır.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture` (tek repo).

### Mevcut durum

- `GET /greeting`, `name=` ve `name=%20%20` istekleri bugün 200 ve `{"message": "Merhaba, dünya!"}` döner (`factory-drill-fixture:services/api/src/app/server.py:40`).
- `name` değeri 50 karakterden uzunsa (51–80 arası dahil) bugün 400 ve `{"error": "Ad en fazla 50 karakter olabilir"}` döner (`factory-drill-fixture:services/api/src/app/server.py:38`).
- Uzunluk kontrolü boşluk kontrolünden önce yapılır; 50 karakterden uzun, yalnızca boşluktan oluşan ad da 400 alır (`factory-drill-fixture:services/api/src/app/server.py:38`).
- Acceptance test'leri `dünya` mesajını ve 50/51 sınırını bekler (`factory-drill-fixture:acceptance/greeting/test_greeting.py:16`).
- Unit test'ler de aynı mesajı ve sınırı bekler (`factory-drill-fixture:services/api/tests/test_greeting.py:37`).

### Değişecekler ve eklenecekler

- Ad verilmediğinde, boş ya da yalnızca boşluk olduğunda dönen mesaj `Merhaba, dünya!` yerine `Merhaba, ziyaretçi!` olur.
- 51–80 karakterlik ad bugün 400 alırken bu işten sonra 200 alır. 80 karakterden uzun ad 400 alır.
- Hata mesajı yeni sınırı (80) söyler.
- 80 karakterden uzun, yalnızca boşluktan oluşan adın 400 alacağını yazan yeni bir acceptance example eklenir.
- `Merhaba, Ada!` cevabı ve `notes` davranışı değişmez.

### Etkilenen mevcut acceptance example'ler

- AC-greeting-002
- AC-greeting-003
- AC-greeting-004
- AC-greeting-005
- AC-greeting-006

### Protected rule'lar

Yok

## Davranış değişiklikleri

- `AC-greeting-002`: bugün ad verilmeyince `Merhaba, dünya!` döner → bu işten sonra `Merhaba, ziyaretçi!` döner.
- `AC-greeting-003`: bugün boş ad için `Merhaba, dünya!` döner → bu işten sonra `Merhaba, ziyaretçi!` döner.
- `AC-greeting-004`: bugün yalnızca boşluktan oluşan ad için `Merhaba, dünya!` döner → bu işten sonra `Merhaba, ziyaretçi!` döner.
- `AC-greeting-005`: bugün sınır değeri 50 karakterdir → bu işten sonra 80 karakterdir.
- `AC-greeting-006`: bugün 51 karakterlik ad 400 alır → bu işten sonra 400 alan ilk uzunluk 81 karakterdir; 51–80 karakterlik ad 200 alır.
