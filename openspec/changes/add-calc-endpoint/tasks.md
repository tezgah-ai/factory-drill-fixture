## factory-drill-fixture

- [ ] 1.1 `server.py`'ye `calc` handler'ı ekle: `expression` string değilse, boşsa ya da 100 karakterden uzunsa 400 `error` dön
- [ ] 1.2 Yalnızca izinli karakterleri (rakam, `+`, `-`, `*`, parantez, boşluk) kabul eden güvenli özyinelemeli ayrıştırıcı yaz (`eval` kullanma); ayrıştırma hatasında 400 dön
- [ ] 1.3 `POST /calc` route'unu `ROUTES` listesine ekle
- [ ] 1.4 `services/api/tests/test_calc.py` altında AC-calc-001..015 için unit test yaz
- [ ] 1.5 `acceptance/calc/` altında acceptance test ve `trace.yaml` ekle
