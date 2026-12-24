## factory-drill-fixture

- [ ] 1.1 `services/api/src/app/server.py` içine `greeting` handler'ını ekle: `name` yoksa `Merhaba, dünya!`, 50 karakterden uzunsa 400 `{"error": ...}`, aksi halde `Merhaba, <name>!`
- [ ] 1.2 Handler'ı `ROUTES` listesine `GET ^/greeting$` olarak kaydet
- [ ] 1.3 `services/api/tests/` altına greeting unit test'lerini ekle (ad var, ad yok, 50 karakter, 51 karakter)
- [ ] 1.4 `acceptance/greeting/` altına AC-greeting-001…004 için acceptance test'lerini ve `trace.yaml` dosyasını ekle
