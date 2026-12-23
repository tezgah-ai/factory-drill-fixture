# Notlarda arama

## Neden

İstemciler bugün bütün notları indirip kendileri süzüyor. Sunucu tarafında arama bu gereksiz veri aktarımını ortadan kaldırır.

## Ne değişiyor

`GET /notes/search?q=<metin>` endpoint'i eklenir. Metni `q` değerini içeren notlar, büyük-küçük harf ayrımı yapılmadan, `{"notes": [{"id", "text"}, ...]}` biçiminde döner. Eşleşme yoksa liste boştur; `q` verilmezse ya da boşsa 400 döner.

## Kullanıcı

Notes API'sini kullanan istemci geliştiriciler.

## Kapsam dışı

- Mevcut endpoint'lerin (`/notes`, `/notes/count`, `/notes/{id}`, `/notes/{id}/words`) davranışı değişmez.
- Sayfalama, sıralama seçeneği, bulanık (fuzzy) eşleşme ve birden çok terimle arama yapılmaz.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

1. `factory-drill-fixture` (tek repo)

### Mevcut durum

- `GET /notes/search` için route yoktur; bugün bu yol 404 `{"error": "Bulunamadı"}` döner: factory-drill-fixture:services/api/src/app/server.py:114
- Route listesi `/notes/(\d+)` kalıplarını kullanır, `search` yolu bunlarla çakışmaz: factory-drill-fixture:services/api/src/app/server.py:92
- `NoteStore` arama yöntemi içermez; `list()` notları artan id sırasıyla verir: factory-drill-fixture:services/api/src/app/notes.py:33
- Silinen notlar depodan kaldırılır, dolayısıyla aramada görünmez: factory-drill-fixture:services/api/src/app/notes.py:47
- Hata gövdesi biçimi `{"error": ...}`: AC-notes-010
- Liste biçimi `{"notes": [{"id","text"}]}` zaten tanımlıdır: AC-notes-016

### Değişecekler ve eklenecekler

- `NoteStore`'a büyük-küçük harfe duyarsız alt dize araması eklenir.
- `server.py`'ye `search_notes` handler'ı ve `GET /notes/search` route'u eklenir.
- `openspec/specs/notes` capability'sine AC-notes-022 ... AC-notes-028 senaryoları eklenir.
- Bugün 404 dönen `GET /notes/search` isteği artık 200 ya da 400 döner; bu, daha önce hiçbir acceptance example'in kapsamadığı bir yoldur.

### Etkilenen mevcut acceptance example'ler

Yok

### Protected rule'lar

Yok

## Davranış değişiklikleri

Yok
