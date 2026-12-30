İNTERNET_TABANLI_FINAL
# AutoVitrin 🚗

AutoVitrin, otomobil dünyasına ilgi duyan kullanıcılar için geliştirilmiş bir otomobil tanıtım ve bilgi platformudur.

Proje kapsamında farklı otomobil marka ve modelleri listelenebilir, otomobiller hakkında bilgi edinilebilir ve yeni otomobil kayıtları oluşturulabilir.

## Projenin Amacı

Bu projenin amacı, otomobil meraklılarının farklı araçları tek bir platform üzerinden inceleyebilmesini sağlamaktır. Kullanıcı dostu arayüzü sayesinde otomobil bilgilerine kolayca ulaşılabilir.

## Kullanılan Teknolojiler

- HTML5
- CSS3
- JavaScript
- Python
- Flask
- SQLite

## Proje Özellikleri

- Ana sayfa ve proje tanıtımı
- Otomobil listeleme
- Marka ve modele göre canlı arama
- Arama sonuç sayacı
- Sonuç bulunamadı mesajı
- Arama alanını temizleme
- Yeni otomobil ekleme
- SQLite veritabanında kalıcı kayıt
- REST API üzerinden veri alışverişi
- Mobil uyumlu tasarım

## Sayfalar

| Sayfa | Açıklama |
|---|---|
| Ana Sayfa | Proje tanıtımı ve kayıtlı otomobil sayısı |
| Otomobiller | Veritabanındaki otomobillerin listelenmesi |
| Otomobil Ekle | Yeni otomobil kaydı oluşturma |
| Hakkında | Projenin amacı ve özellikleri |

## API Uç Noktaları

| HTTP Metodu | Adres | Açıklama |
|---|---|---|
| GET | `/api/otomobiller` | Otomobilleri listeler |
| POST | `/api/otomobiller` | Yeni otomobil ekler |

## Kurulum

1. Proje klasörünü bilgisayarınıza indirin.
2. Terminali proje klasöründe açın.
3. Flask kütüphanesini yükleyin:

```bash
python -m pip install flask
```

4. Örnek verileri ve veritabanını oluşturun:

```bash
python seed.py
```

5. Uygulamayı başlatın:

```bash
python app.py
```

6. Tarayıcıdan aşağıdaki adresi açın:

```text
http://127.0.0.1:5000
```

## Veritabanı

Projede SQLite kullanılmıştır. Otomobil kayıtları veritabanında saklanır. Uygulama yeniden başlatıldığında kayıtlar korunur.

## Testler

Projenin işlevleri dokuz farklı test senaryosuyla kontrol edilmiştir. Test sonuçları `TEST_NOTLARI.md` dosyasında açıklanmıştır.

## Yapay Zekâ Kullanımı

Proje geliştirme sürecinde yapay zekâdan kodlama, hata giderme, tasarım düzenlemeleri ve test süreçlerinde destek alınmıştır. Kullanılan komutlar ve değerlendirmeler `AI_NOTLARI.md` dosyasında yer almaktadır.

## Geliştirici

**Ad Soyad:** Arda Saban

**Öğrenci Numarası:** 25015221045
