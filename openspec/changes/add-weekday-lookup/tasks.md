## factory-drill-fixture

- [ ] 1.1 `server.py`'ye `weekday` handler'ı ekle: `date` eksik/boş ise 400; `^\d{4}-\d{2}-\d{2}$` ile eşleşmezse 400; `datetime.date` ile geçersiz tarih (yıl 0 dahil) ise 400; aksi halde `{"date", "weekday"}` (İngilizce küçük harf) ile 200
- [ ] 1.2 `ROUTES`'a `GET /calendar/weekday` route'unu ekle
- [ ] 1.3 `services/api/tests/test_weekday.py` altında AC-calendar-012..020 için unit test'leri yaz
- [ ] 1.4 `acceptance/calendar/test_calendar.py` ve `trace.yaml` dosyalarına AC-calendar-012..020'yi ekle
