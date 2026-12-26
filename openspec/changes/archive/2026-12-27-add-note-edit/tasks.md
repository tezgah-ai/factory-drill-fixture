## factory-drill-fixture

- [ ] 1.1 Not metni kurallarını (metin tipi, kırpma, boş metin, 1000 karakter) oluşturma ve düzenlemenin ortak kullanacağı tek bir yere al
- [ ] 1.2 `NoteStore`'a metin güncelleme işlemi ekle: kilit altında süresi dolanları temizle, not yoksa bulunamadı döndür, kimliği, rengi, sırayı ve oluşturulma zamanını koru
- [ ] 1.3 Aynı anda silme, toplu silme ve okumaya karşı güncellemeyi aynı kilit altında yap; silinmiş not geri gelmesin, daha önce döndürülmüş not nesnesi yerinde değiştirilmesin
- [ ] 1.4 `PATCH /notes/{id}` route'unu ve handler'da `do_PATCH` metodunu ekle; gövde JSON nesnesi değilse boş metin hatasını döndür
- [ ] 1.5 Unit test ekle: düzenleme 30 günlük süreyi uzatmaz; süresi dolan notu düzenleme bulunamadı döner
