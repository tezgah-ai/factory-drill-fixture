## factory-drill-fixture

- [ ] 1.1 `services/api/src/app/server.py`'ye `greeting(match, body, query)` handler'ı ekle: `name` yoksa `Merhaba, dünya!`, varsa `Merhaba, <name>!` dön; 50 karakterden uzunsa `(400, {"error": ...})` dön
- [ ] 1.2 `ROUTES` listesine `("GET", re.compile(r"^/greeting$"), greeting)` ekle
- [ ] 1.3 `services/api/tests/` altına greeting unit test'lerini ekle (ad, adsız, 50 ve 51 karakter)
- [ ] 1.4 `acceptance/greeting/` altına AC-greeting-001..005 için acceptance test'lerini ve `trace.yaml` dosyasını ekle
