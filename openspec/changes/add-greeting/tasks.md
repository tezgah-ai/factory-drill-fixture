## factory-drill-fixture

- [ ] 1.1 `services/api/src/app/server.py` içine `greeting(match, body, query)` handler'ını ekle: `name` yoksa ya da boşsa `Merhaba, dünya!`, 50 karakterden uzunsa 400 ve `error`, aksi halde `Merhaba, <name>!` dön
- [ ] 1.2 `ROUTES` listesine `("GET", re.compile(r"^/greeting$"), greeting)` ekle
- [ ] 1.3 `services/api/tests/` altına greeting için unit test'ler ekle (ad, varsayılan, 50 ve 51 karakter)
- [ ] 1.4 `acceptance/greeting/` altına AC-greeting-001..006 için acceptance test'leri ve `trace.yaml` ekle
