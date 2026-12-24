## factory-drill-fixture

- [ ] 1.1 `services/api/src/app/server.py`'ye `leap` handler'ı ekle: `year` query'sini ondalık rakamlardan oluşan tam sayı olarak ayrıştır, 1–9999 dışını ve geçersiz değeri 400 + `error` ile reddet, aksi halde `{"year", "leap"}` döndür
- [ ] 1.2 `ROUTES` listesine `("GET", r"^/calendar/leap$", leap)` ekle
- [ ] 1.3 `services/api/tests/test_leap_year.py` altında AC-calendar-001..011 için unit test'leri yaz
- [ ] 1.4 `acceptance/calendar/test_calendar.py` ve `trace.yaml` ekle (AC-calendar-001..011)
