# Selamlama endpoint'i ekle

## Neden

Fabrikanın regression senaryosu (V9): aynı intent, sıfırlanmış fixture repoda tekrar tekrar koşar. Bunun için API'de küçük, deterministik bir selamlama endpoint'i gerekir.

## Ne değişiyor

API'ye `GET /greeting` endpoint'i eklenir. `name` sorgu parametresi verilirse kullanıcı `Merhaba, <name>!` mesajıyla selamlanır; verilmezse `Merhaba, dünya!` döner. 50 karakterden uzun ad reddedilir.

## Kullanıcı

API'yi çağıran istemciler.

## Kapsam dışı

- `notes` capability'sinin davranışı değişmez.
- Yeni dependency eklenmez; yalnızca standart kütüphane kullanılır.
- Ad üzerinde 50 karakter sınırı dışında doğrulama, temizleme ya da yerelleştirme yapılmaz.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

- `factory-drill-fixture` (tek repo)

### Mevcut durum

- `GET /greeting` bugün tanımlı bir route'a sahip değil; eşleşmeyen istek 404 `{"error": "Bulunamadı"}` döner: `factory-drill-fixture:services/api/src/app/server.py:58`.
- Route'lar `ROUTES` listesindeki (method, regex, handler) üçlüleriyle tanımlanır: `factory-drill-fixture:services/api/src/app/server.py:36`.
- Sorgu parametreleri handler'a `query` sözlüğü olarak geçer: `factory-drill-fixture:services/api/src/app/server.py:56`.
- Hata cevapları `{"error": ...}` biçimindedir: `factory-drill-fixture:services/api/src/app/server.py:28`.
- Mevcut capability yalnızca `notes`: `openspec/specs/notes/spec.md`; `greeting` capability'si yoktur.

### Değişecekler ve eklenecekler

- `services/api/src/app/server.py`'ye greeting handler'ı ve `ROUTES`'a `GET /greeting` kaydı eklenir.
- Yeni capability `greeting` için spec: `AC-greeting-001` … `AC-greeting-004`.
- Yeni unit test ve acceptance testleri eklenir.
- Mevcut hiçbir girdinin bugünkü cevabı değişmez (`/greeting` bugün yalnızca 404 verir ve bu bir iş davranışı değildir).

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

Yok
