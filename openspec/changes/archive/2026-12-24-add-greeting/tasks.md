## factory-drill-fixture

- [ ] 1.1 `services/api/src/app/server.py`'ye `greeting(match, body, query)` handler'ını ekle: `name` yoksa `Merhaba, dünya!`, varsa `Merhaba, <name>!`; `len(name) > 50` ise `(400, {"error": ...})`.
- [ ] 1.2 `ROUTES` listesine `("GET", re.compile(r"^/greeting$"), greeting)` ekle.
- [ ] 1.3 `services/api/tests/` altına handler için unit test'ler ekle (ad var, ad yok, 50 ve 51 karakter).
- [ ] 1.4 `acceptance/greeting/` altına AC-greeting-001..004 için acceptance test'leri ve `trace.yaml` ekle.
