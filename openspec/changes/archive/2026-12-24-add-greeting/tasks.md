## factory-drill-fixture

- [ ] 1.1 `services/api/src/app/server.py`'ye `greeting(match, body, query)` handler'ını ekle: `name` yoksa `Merhaba, dünya!`, 50 karakter veya daha kısaysa `Merhaba, <name>!` (200), 50'den uzunsa 400 ve `{"error": ...}` döndür.
- [ ] 1.2 `ROUTES` listesine `("GET", re.compile(r"^/greeting$"), greeting)` ekle.
- [ ] 1.3 `services/api/tests/test_greeting.py` altına unit testleri ekle (ad, adsız, 50 karakter, 51 karakter).
- [ ] 1.4 `acceptance/greeting/` altına AC-greeting-001..004 için acceptance testleri ve `trace.yaml` ekle.
