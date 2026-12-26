## factory-drill-fixture

- [ ] 1.1 `services/api/src/app/notes.py` içinde geçerli renkleri (`yellow`, `blue`, `green`, `red`) tanımla; `NoteStore.create` isteğe bağlı rengi alsın, metin olmayan ya da listede olmayan değeri `Renk yellow, blue, green ya da red olmalı` mesajıyla reddetsin
- [ ] 1.2 Geçerli rengi küçük harfle sakla; renk verilmemiş ya da `null` ise nota `color` alanı ekleme
- [ ] 1.3 `services/api/src/app/server.py` içinde `create_note`, gövdedeki `color` alanını depoya iletsin ve renk hatasında `400` dönsün
