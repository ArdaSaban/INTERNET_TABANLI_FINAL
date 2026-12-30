
# AutoVitrin - Test Notları

## T1 - API Üzerinden Otomobil Listeleme

- **Test işlemi:** Tarayıcı üzerinden `/api/otomobiller` adresine GET isteği gönderildi.
- **Beklenen sonuç:** Veritabanında kayıtlı otomobillerin JSON formatında listelenmesi.
- **Gerçekleşen sonuç:** API başarılı şekilde yanıt verdi. Toplam 7 otomobil JSON formatında görüntülendi.
- **Durum:** BAŞARILI


## T2 - Başlık Arama Testi

- **Test işlemi:** Arama kutusuna küçük harflerle `bmw` yazıldı.
- **Beklenen sonuç:** Yalnızca BMW 320i otomobilinin görüntülenmesi.
- **Gerçekleşen sonuç:** Arama işlemi büyük/küçük harf duyarsız şekilde çalıştı ve yalnızca BMW 320i kartı görüntülendi.
- **Durum:** BAŞARILI


## T3 - Sonuç Bulunamama Testi

- **Test işlemi:** Arama kutusuna `Ferrari` yazıldı.
- **Beklenen sonuç:** Eşleşen otomobil bulunmaması, sonuç sayısının 0 olması ve sonuç bulunamadı mesajının görüntülenmesi.
- **Gerçekleşen sonuç:** Otomobil kartı görüntülenmedi, sonuç sayısı 0 oldu.
- **Durum:** BAŞARILI

## T4 - Temizle Butonu Testi

- **Test işlemi:** Arama kutusuna `BMW` yazıldı ve Temizle butonuna basıldı.
- **Beklenen sonuç:** Arama alanının temizlenmesi ve tüm otomobillerin yeniden listelenmesi.
- **Gerçekleşen sonuç:** Arama alanı boşaltıldı ve 7 otomobilin tamamı tekrar görüntülendi.
- **Durum:** BAŞARILI

## T5 - Menü ve Sayfa Geçişleri

- **Test işlemi:** Ana Sayfa, Otomobiller, Otomobil Ekle ve Hakkında menü bağlantıları kontrol edildi.
- **Beklenen sonuç:** Tüm bağlantıların doğru sayfaları açması.
- **Gerçekleşen sonuç:** Dört sayfaya da sorunsuz geçiş yapıldı.
- **Durum:** BAŞARILI

## T6 - Mobil Uyumluluk ve Klavye Erişilebilirliği

- **Test işlemi:** Site 390 px genişliğinde mobil görünümde açıldı ve Tab tuşuyla bağlantı ve form alanları kontrol edildi.
- **Beklenen sonuç:** Yatay taşma olmaması ve klavye ile sayfa öğelerine erişilebilmesi.
- **Gerçekleşen sonuç:** Mobil görünümde yatay taşma görülmedi. Menü bağlantıları ve form alanları Tab tuşuyla seçilebildi.
- **Durum:** BAŞARILI

## T7 - Otomobil Ekleme ve Kalıcılık Testi

- **Test işlemi:** Ford Focus otomobil bilgileri form üzerinden gönderildi ve sayfa yenilendi.
- **Beklenen sonuç:** Yeni otomobilin SQLite veritabanına kaydedilmesi ve yenileme sonrasında listede kalması.
- **Gerçekleşen sonuç:** Ford Focus başarıyla eklendi ve sayfa yenilendiğinde listede görüntülenmeye devam etti.
- **Durum:** BAŞARILI

## T8 - Sunucu Yeniden Başlatma Testi

- **Test işlemi:** Flask sunucusu durduruldu ve tekrar başlatıldı.
- **Beklenen sonuç:** Daha önce eklenen otomobillerin veritabanında korunması.
- **Gerçekleşen sonuç:** Sunucu yeniden başlatıldıktan sonra Ford Focus dahil tüm otomobiller listede görüntülendi.
- **Durum:** BAŞARILI

## T9 - Boş Alan Kontrolü

- **Test işlemi:** Marka, model ve açıklama alanları boş bırakılarak form gönderilmeye çalışıldı.
- **Beklenen sonuç:** Boş otomobil kaydının engellenmesi ve kullanıcıya uyarı verilmesi.
- **Gerçekleşen sonuç:** Form boş gönderilemedi ve zorunlu alanlar için uyarı görüntülendi.
- **Durum:** BAŞARILI

---

## Genel Test Sonucu

Toplam 9 test gerçekleştirilmiştir. Tüm testler başarılı sonuçlanmıştır.
