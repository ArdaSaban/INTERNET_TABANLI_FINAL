
# AutoVitrin - Yapay Zekâ Kullanım Notları

## 1. Yapay Zekâ Kullanım Amacı

AutoVitrin projesinin geliştirilme sürecinde yapay zekâdan araştırma, teknik konularda danışma, hata çözümü ve mevcut kodların iyileştirilmesi amacıyla yararlanılmıştır.

Projenin geliştirme aşamaları tarafımdan yürütülmüş, yapay zekâdan alınan öneriler incelenerek uygun görülenler projeye uygulanmıştır. Kodların çalışması tarayıcı ve yerel geliştirme ortamında kontrol edilmiştir.

## 2. Kullanılan Yapay Zekâ Aracı

- **Araç:** Yapay Zeka
- **Tarih:** 20.12.2026
- **Kullanım alanı:** Yazılım geliştirme desteği, hata giderme, kod açıklamaları ve tasarım önerileri.

## 3. Yapay Zekâya Yöneltilen Sorular

### Soru 1 - Flask ve SQLite Kullanımı

**Amaç:** Flask uygulamasında SQLite bağlantısının nasıl yönetileceğini öğrenmek.

**Yöneltilen soru:**

> Flask ile geliştirdiğim web projesinde SQLite veritabanına bağlantı kurarken nelere dikkat etmeliyim? Veritabanı bağlantısını ayrı bir fonksiyonda yönetmenin avantajları nelerdir?

**Yanıt özeti:** Veritabanı bağlantısının ayrı bir fonksiyonda tutulması, satırların sözlük benzeri yapıda alınabilmesi ve işlemler tamamlandıktan sonra bağlantının kapatılması açıklandı.

**Değerlendirme:** Öneri incelendi ve veritabanı bağlantı işlemlerinin daha düzenli yönetilmesi için uygulandı.

### Soru 2 - REST API ve JSON İşlemleri

**Amaç:** API üzerinden veri alışverişinin mantığını anlamak.

**Yöneltilen soru:**

> Flask kullanarak oluşturduğum REST API'de GET ve POST metotlarının görevleri nelerdir? JSON verisi alırken zorunlu alanları nasıl kontrol edebilirim ve uygun HTTP durum kodlarını nasıl kullanmalıyım?

**Yanıt özeti:** GET ve POST metotlarının kullanım amaçları, JSON veri kontrolü ve HTTP 400 ile 201 durum kodlarının hangi durumlarda tercih edildiği açıklandı.

**Değerlendirme:** Açıklamalar incelendi ve otomobil listeleme ile yeni otomobil ekleme işlemlerinde kullanıldı.

### Soru 3 - JavaScript Arama İşlemi

**Amaç:** Arama sistemindeki metin karşılaştırmalarını doğru gerçekleştirmek.

**Yöneltilen soru:**

> JavaScript ile hazırladığım otomobil arama sisteminde büyük ve küçük harf farklılıklarını ortadan kaldırmak istiyorum. Ayrıca kullanıcının girdiği metnin başında ve sonunda boşluk varsa bunları nasıl temizleyebilirim? Türkçe karakterler için hangi yöntemi kullanmam gerekir?

**Yanıt özeti:** `trim()` ve `toLocaleLowerCase("tr-TR")` yöntemlerinin kullanımı açıklandı.

**Değerlendirme:** Öneriler uygulandı. Farklı harf kullanımları ve gereksiz boşluklar içeren aramalar test edildi.

### Soru 4 - CSS ve Mobil Uyumluluk

**Amaç:** Web sitesinin farklı ekran boyutlarında düzgün görüntülenmesini sağlamak.

**Yöneltilen soru:**

> CSS Grid ve Flexbox arasındaki temel farklar nelerdir? Otomobil tanıtım kartlarından oluşan bir web sayfasında bu yöntemleri nasıl kullanabilirim? Mobil ekranlarda yatay taşmayı önlemek için medya sorguları nasıl düzenlenmelidir?

**Yanıt özeti:** Grid ve Flexbox kullanım alanları, medya sorguları ve mobil ekranlara uygun yerleşim yöntemleri açıklandı.

**Değerlendirme:** Açıklamalar incelenerek mevcut CSS tasarımı geliştirildi. Mobil görünüm 390 piksel genişliğinde kontrol edildi.

### Soru 5 - JavaScript Event Listener

**Amaç:** JavaScript olaylarının çalışma mantığını öğrenmek.

**Yöneltilen soru:**

> JavaScript içerisinde addEventListener yöntemi ne işe yarar? DOMContentLoaded olayı hangi durumda kullanılır? Sayfa yüklenmeden HTML elemanlarına erişmeye çalışmanın oluşturabileceği sorunlar nelerdir?

**Yanıt özeti:** Event Listener yapısının olayları dinlemek için kullanıldığı, DOMContentLoaded olayının HTML belgesi yüklendikten sonra kodların çalışmasını sağladığı açıklandı.

**Değerlendirme:** Açıklama incelendi ve projedeki JavaScript kodlarının çalışma sırasını anlamak için kullanıldı.

## 4. Projede Kullanılan JavaScript Yapılarının Açıklaması

**Dosya:** `static/script.js`

Projede `DOMContentLoaded` olayı kullanılarak HTML belgesinin yüklenmesi tamamlandıktan sonra JavaScript işlemlerinin başlatılması sağlanmıştır.

Örnek:

```javascript
document.addEventListener("DOMContentLoaded", () => {
    // Sayfa yüklendikten sonra çalışacak işlemler
});
```

Bu yöntem, JavaScript kodlarının ihtiyaç duyduğu HTML elemanları oluşturulduktan sonra çalışmasına yardımcı olur.

## 5. Arama ve Filtreleme Koşulunun Açıklaması

**Dosya:** `static/script.js`

Arama sisteminde kullanıcıdan alınan metin düzenlenerek otomobil marka ve model bilgileriyle karşılaştırılmaktadır.

Örnek:

```javascript
const aramaMetni = searchInput.value
    .trim()
    .toLocaleLowerCase("tr-TR");

const filtrelenmisOtomobiller = otomobiller.filter((otomobil) => {
    const baslik = `${otomobil.marka} ${otomobil.model}`
        .toLocaleLowerCase("tr-TR");

    return baslik.includes(aramaMetni);
});
```

Bu kodda:

- `trim()` gereksiz baştaki ve sondaki boşlukları temizler.
- `toLocaleLowerCase("tr-TR")` Türkçe karakterlere uygun küçük harf dönüşümü yapar.
- `filter()` arama koşuluna uyan kayıtları seçer.
- `includes()` aranan ifadenin başlık içerisinde bulunup bulunmadığını kontrol eder.

## 6. Yapay Zekâ Önerilerinin Değerlendirilmesi

Yapay zekâdan alınan yanıtlar doğrudan uygulanmak yerine proje ihtiyaçlarına göre değerlendirilmiştir. Kullanılan öneriler geliştirme ortamında denenmiş, gerekli görülen yerlerde düzenlenmiştir.

Projenin tasarım, veritabanı, API ve arama özellikleri geliştirme sürecinde kontrol edilmiştir.

## 7. Genel Sonuç

Yapay zekâ, AutoVitrin projesinde yardımcı bir araç olarak kullanılmıştır. Teknik konuların anlaşılması, karşılaşılan sorunların giderilmesi ve mevcut kodların geliştirilmesi aşamalarında destek sağlamıştır. Projenin uygulanması ve test edilmesi geliştirme sürecinin bir parçası olarak yürütülmüştür.
