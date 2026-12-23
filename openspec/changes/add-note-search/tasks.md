## factory-drill-fixture

- [ ] 1.1 `NoteStore`'a `search(query)` ekle: metni `query` değerini büyük-küçük harfe duyarsız içeren notları artan id sırasıyla `{"id","text"}` kopyaları olarak döndürsün.
- [ ] 1.2 `server.py`'ye `search_notes` handler'ını ekle: `q` yoksa, boşsa ya da yalnızca boşluksa 400 `{"error": ...}`; aksi halde 200 `{"notes": [...]}`.
- [ ] 1.3 `ROUTES` listesine `GET ^/notes/search$` route'unu ekle.
- [ ] 1.4 AC-notes-022 ... AC-notes-028 için unit test ve acceptance testlerini yaz.
