## factory-drill-fixture

- [ ] 1.1 `services/api/src/app/server.py`'ye `greeting` handler'ını ekle: `name` yoksa ya da boşsa `Merhaba, dünya!`, varsa `Merhaba, <name>!` döndür; yalnızca standart kütüphane kullan.
- [ ] 1.2 `name` uzunluğu 50'yi aşarsa 400 ve `{"error": ...}` döndür.
- [ ] 1.3 `ROUTES` listesine `GET /greeting` route'unu ekle.
- [ ] 1.4 `services/api/tests` altına AC-greeting-001..005 için unit test'leri yaz.
- [ ] 1.5 `acceptance/greeting/` altına AC-greeting-001..005 için acceptance test'leri ve `trace.yaml` ekle.
