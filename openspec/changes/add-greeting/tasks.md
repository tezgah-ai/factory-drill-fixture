## factory-drill-fixture

- [ ] 1.1 `services/api/src/app/server.py` içine `greeting(match, body, query)` handler'ı ekle: `name` yoksa `Merhaba, dünya!`, 50 karakterden uzunsa 400 `{"error": ...}`, aksi halde `Merhaba, <name>!`
- [ ] 1.2 `ROUTES` listesine `("GET", re.compile(r"^/greeting$"), greeting)` ekle
- [ ] 1.3 `services/api/tests/` altına handler için unit test'ler ekle
- [ ] 1.4 `acceptance/greeting/` altına AC-greeting-001…004 için acceptance test'leri ve `trace.yaml` ekle
