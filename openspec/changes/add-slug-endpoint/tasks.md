## factory-drill-fixture

- [ ] 1.1 Slug üreten yardımcı fonksiyonu yaz (`İ` ve `I` küçültmeden önce eşlenir; Türkçe harfler ASCII'ye çevrilir; `[^a-z0-9]+` → `-`; baş/son `-` atılır)
- [ ] 1.2 `server.py`'ye `slug` handler'ını ekle: `text` yoksa ya da slug boşsa 400 ve `error`, aksi halde 200 ve `{"slug": ...}`
- [ ] 1.3 `ROUTES` listesine `GET /slug` route'unu ekle
- [ ] 1.4 AC-slug-001..007 için unit test yaz (`services/api/tests`)
- [ ] 1.5 AC-slug-001..007 için acceptance test ve `trace.yaml` ekle (`acceptance/slug`)
