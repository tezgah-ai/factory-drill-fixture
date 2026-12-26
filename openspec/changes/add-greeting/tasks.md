## factory-drill-fixture

- [ ] 1.1 `services/api/src/app/server.py` içine `greeting` handler'ını ekle: `name` yoksa `Merhaba, dünya!`, varsa `Merhaba, <ad>!` mesajını `message` alanında 200 ile dön
- [ ] 1.2 Handler'da 50 karakterden uzun `name` için `error` alanlı 400 cevabı dön
- [ ] 1.3 `ROUTES` listesine `GET /greeting` route'unu ekle
- [ ] 1.4 `services/api/tests` altına adlı, adsız, boş ad, 50 ve 51 karakter durumları için unit test'ler ekle
