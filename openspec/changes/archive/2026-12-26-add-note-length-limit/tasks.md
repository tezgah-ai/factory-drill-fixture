## factory-drill-fixture

- [ ] 1.1 `services/api/src/app/notes.py` içinde, boşlukları atılmış metin 1000 karakterden uzunsa notu kaydetmeden ve kimlik ayırmadan boş nottan ayrı bir hata fırlat
- [ ] 1.2 `services/api/src/app/server.py` içindeki `create_note` handler'ında bu hatayı `400` ve `{"error": "Not en fazla 1000 karakter olabilir"}` cevabına çevir
