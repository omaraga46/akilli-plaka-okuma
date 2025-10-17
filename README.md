# 🚗 Akıllı Plaka Okuma Sistemi

**Profesyonel IP Kamera Tabanlı Plaka Tanıma Uygulaması**

Bu uygulama, okul, site veya kurum girişlerinde bulunan IP kameraların RTSP akışını kullanarak araç plakalarını otomatik okur. Okunan plakalar tarih ve saat bilgisiyle birlikte yerel CSV dosyasına kaydedilir.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-4.8+-green.svg)
![YOLO](https://img.shields.io/badge/YOLO-v8-red.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

---

## 📋 İçindekiler

- [Özellikler](#-özellikler)
- [Teknolojiler](#-teknolojiler)
- [Kurulum](#-kurulum)
- [Kullanım](#-kullanım)
- [Proje Yapısı](#-proje-yapısı)
- [Sistem Gereksinimleri](#-sistem-gereksinimleri)
- [Sorun Giderme](#-sorun-giderme)
- [Katkıda Bulunma](#-katkıda-bulunma)

---

## 🎯 Özellikler

### ✨ Ana Özellikler

- ✅ **RTSP Kamera Desteği**: IP kameralardan canlı video akışı alır
- ✅ **Yapay Zeka Tabanlı Tespit**: YOLOv8 ile hızlı ve doğru plaka tespiti
- ✅ **OCR Okuma**: EasyOCR ile Türkçe karakter destekli plaka okuma
- ✅ **Otomatik Kayıt**: Tarih-saat damgalı CSV kayıtları
- ✅ **Kullanıcı Dostu Arayüz**: Tkinter ile modern ve basit GUI
- ✅ **Düşük Donanım Optimizasyonu**: i3 işlemci, 4GB RAM'de çalışır
- ✅ **Çoklu Kurum Desteği**: Her okul/kurum için ayrı kayıt dosyaları
- ✅ **Gerçek Zamanlı İstatistikler**: Anlık kayıt sayısı ve istatistikler

### 🔧 Teknik Özellikler

- Tekrarlı okuma engelleme (60 saniye timeout)
- FPS göstergesi
- Plaka format doğrulama (Türk plaka standartları)
- Görüntü ön işleme ve optimizasyon
- Thread tabanlı video işleme
- Hata yönetimi ve otomatik yeniden bağlanma

---

## 🛠 Teknolojiler

| Teknoloji | Versiyon | Kullanım Amacı |
|-----------|----------|----------------|
| **Python** | 3.8+ | Ana programlama dili |
| **OpenCV** | 4.8.1 | Görüntü işleme ve video akışı |
| **YOLOv8** | 8.0.227 | Plaka bölgesi tespiti |
| **EasyOCR** | 1.7.1 | Optik karakter tanıma |
| **Tkinter** | Built-in | Masaüstü GUI |
| **Pandas** | 2.1.4 | CSV veri yönetimi |
| **PyTorch** | 2.1.2 | YOLO modeli backend |
| **Pillow** | 10.1.0 | Görüntü formatları |

---

## 📥 Kurulum

### Adım 1: Python Kurulumu

Python 3.8 veya üzeri sürümünü indirin:
- **Windows**: [python.org](https://www.python.org/downloads/)
- **Linux**: 
  ```bash
  sudo apt update
  sudo apt install python3 python3-pip
  ```

### Adım 2: Projeyi İndirin

```bash
# Git ile
git clone <repo-url>
cd plaka

# Veya ZIP olarak indirip açın
```

### Adım 3: Sanal Ortam Oluşturun (Önerilen)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Adım 4: Kütüphaneleri Yükleyin

```bash
pip install -r requirements.txt
```

**Not**: İlk kurulum 5-10 dakika sürebilir (PyTorch, YOLO modelleri indirilecek).

### Adım 5: Modelleri İndirin

İlk çalıştırmada YOLOv8 nano modeli otomatik indirilecektir (~6 MB).
EasyOCR Türkçe modeli de otomatik indirilecektir (~100 MB).

---

## 🚀 Kullanım

### Hızlı Başlangıç

```bash
python main.py
```

### Adım Adım Kullanım

1. **Uygulamayı Başlatın**
   - `python main.py` komutu ile uygulamayı çalıştırın
   - GUI penceresi açılacaktır

2. **RTSP Bağlantısını Ayarlayın**
   - "RTSP URL" alanına kameranızın RTSP adresini girin
   - Örnek: `rtsp://169.254.23.108:554/avstream/channel=1/stream=0.sdp`
   - Örnek: `rtsp://kullanici:sifre@192.168.1.100:554/stream`

3. **Okul/Kurum Adını Girin**
   - "Okul/Kurum Adı" alanına kurum adınızı girin
   - Örnek: `ahmet_yesevi_okulu`, `site_a_blok`, `kurum_giris`
   - Bu isim CSV dosya adı olarak kullanılacaktır

4. **Başlatın**
   - "▶ BAŞLAT" butonuna tıklayın
   - Kamera görüntüsü yüklenecek ve plaka okuma başlayacaktır

5. **Kayıtları Görüntüleyin**
   - "📋 KAYITLARI GÖR" butonu ile tüm kayıtları görebilirsiniz
   - Alt panelde son 10 kayıt otomatik görünür

### RTSP URL Formatları

```bash
# Şifresiz kamera
rtsp://IP:PORT/PATH

# Şifreli kamera
rtsp://USERNAME:PASSWORD@IP:PORT/PATH

# Örnekler
rtsp://192.168.1.100:554/stream1
rtsp://admin:12345@192.168.1.100:554/avstream/channel=1/stream=0.sdp
rtsp://camera:pass@10.0.0.50:8554/live
```

### Kamera Ayarları Bulma

Farklı kamera markalarının RTSP formatları:
- **Hikvision**: `rtsp://admin:pass@IP:554/Streaming/Channels/101`
- **Dahua**: `rtsp://admin:pass@IP:554/cam/realmonitor?channel=1&subtype=0`
- **TP-Link**: `rtsp://admin:pass@IP:554/stream1`
- **Generic**: `rtsp://IP:554/avstream/channel=1/stream=0.sdp`

---

## 📁 Proje Yapısı

```
plaka/
│
├── main.py                 # Ana uygulama dosyası
├── requirements.txt        # Python bağımlılıkları
├── README.md              # Dokümantasyon
│
├── utils/                 # Yardımcı modüller
│   ├── __init__.py
│   ├── plate_detector.py  # YOLO plaka tespit modülü
│   ├── ocr_reader.py      # EasyOCR okuma modülü
│   ├── csv_manager.py     # CSV kayıt yöneticisi
│   └── gui.py             # Tkinter GUI arayüzü
│
├── data/                  # CSV kayıt dosyaları
│   ├── genel.csv
│   ├── okul_adi.csv
│   └── ...
│
└── models/                # YOLO modelleri (otomatik indirilir)
    └── yolov8n.pt
```

---

## 💻 Sistem Gereksinimleri

### Minimum Gereksinimler

| Bileşen | Gereksinim |
|---------|------------|
| **İşlemci** | Intel i3 veya eşdeğeri |
| **RAM** | 4 GB |
| **Depolama** | 2 GB boş alan |
| **İşletim Sistemi** | Windows 10/11, Ubuntu 18.04+ |
| **Python** | 3.8 veya üzeri |
| **İnternet** | İlk kurulum için gerekli |

### Önerilen Sistem

| Bileşen | Öneri |
|---------|-------|
| **İşlemci** | Intel i5 veya üzeri |
| **RAM** | 8 GB |
| **GPU** | NVIDIA GTX serisi (opsiyonel) |
| **İşletim Sistemi** | Windows 11, Ubuntu 20.04+ |

### GPU Desteği (Opsiyonel)

GPU ile çalıştırmak için:
```bash
# PyTorch GPU versiyonu
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118

# ocr_reader.py içinde gpu=True olarak değiştirin
```

---

## 📊 CSV Kayıt Formatı

Oluşturulan CSV dosyaları şu formattadır:

| Tarih | Saat | Plaka | Güven Skoru |
|-------|------|-------|-------------|
| 2024-01-15 | 14:30:25 | 34 ABC 1234 | 0.87 |
| 2024-01-15 | 14:35:10 | 06 XYZ 5678 | 0.92 |
| 2024-01-15 | 14:40:55 | 35 DEF 9012 | 0.79 |

**Dosya Konumu**: `data/okul_adi.csv`

---

## ⚙️ Yapılandırma

### OCR Hassasiyetini Ayarlama

`utils/ocr_reader.py` dosyasında:
```python
# Minimum güven eşiği (0.3 = %30)
if best_confidence < 0.3:  # Değeri artırın/azaltın
    return None
```

### Plaka Tespit Hassasiyeti

`utils/plate_detector.py` dosyasında:
```python
# Güven eşiği (0.25 = %25)
PlateDetector(confidence_threshold=0.25)  # Değeri ayarlayın
```

### Tekrar Okuma Süresi

`main.py` dosyasında:
```python
# 60 saniye içinde aynı plaka tekrar kaydedilmez
success = self.csv_manager.save_plate(
    plate_text, 
    duplicate_timeout=60  # Saniye cinsinden
)
```

---

## 🐛 Sorun Giderme

### Kamera Bağlantı Hatası

**Problem**: "Kamera bağlantısı kurulamadı"

**Çözümler**:
1. RTSP URL'ini kontrol edin
2. Kameranın erişilebilir olduğunu doğrulayın (ping atın)
3. Kullanıcı adı ve şifreyi kontrol edin
4. Firewall ayarlarını kontrol edin
5. VLC Media Player ile bağlantıyı test edin:
   ```
   Media > Open Network Stream > RTSP URL'ini girin
   ```

### OCR Okuma Hatası

**Problem**: Plakalar yanlış okunuyor

**Çözümler**:
1. Kamera çözünürlüğünü artırın
2. Kamera açısını ayarlayın (45 derece önerilir)
3. Aydınlatma koşullarını iyileştirin
4. OCR güven eşiğini ayarlayın
5. Kamera netleme ayarlarını kontrol edin

### Yavaş Çalışma

**Problem**: FPS düşük, uygulama yavaş

**Çözümler**:
1. Kamera çözünürlüğünü düşürün (720p önerilir)
2. Frame atlama ekleyin:
   ```python
   # main.py içinde
   if self.frame_count % 2 == 0:  # Her 2 frame'de bir işle
       self._process_frame(frame)
   ```
3. GPU kullanımını etkinleştirin
4. Arka plan programlarını kapatın

### Model İndirme Hatası

**Problem**: YOLO veya EasyOCR modelleri indirilemiyor

**Çözümler**:
1. İnternet bağlantısını kontrol edin
2. Proxy ayarlarını kontrol edin
3. Modelleri manuel olarak indirin:
   - [YOLOv8n](https://github.com/ultralytics/assets/releases/download/v0.0.0/yolov8n.pt)
   - `models/` klasörüne koyun

### Kütüphane Hatası

**Problem**: Import hatası veya kütüphane çakışması

**Çözümler**:
1. Sanal ortam kullanın
2. Kütüphaneleri tekrar yükleyin:
   ```bash
   pip uninstall -y -r requirements.txt
   pip install -r requirements.txt
   ```
3. Python versiyonunu kontrol edin (`python --version`)

---

## 🎨 Ekran Görüntüleri

### Ana Ekran
- Canlı video görüntüsü
- Kontrol paneli
- İstatistikler
- Son okunan plakalar listesi

### Kayıtlar Penceresi
- Tüm kayıtların detaylı listesi
- Tarih-saat filtreleme
- Güven skoru bilgisi

---

## 🔮 Gelecek Geliştirmeler

- [ ] PostgreSQL/MySQL veritabanı desteği
- [ ] Web tabanlı yönetim paneli
- [ ] Çoklu kamera desteği
- [ ] E-posta/SMS bildirimleri
- [ ] Kara liste/beyaz liste özelliği
- [ ] Raporlama ve analiz modülü
- [ ] Mobil uygulama entegrasyonu
- [ ] Bulut depolama desteği

---

## 📄 Lisans

Bu proje MIT lisansı altında lisanslanmıştır. Detaylar için `LICENSE` dosyasına bakın.

---

## 🤝 Katkıda Bulunma

Katkılarınızı bekliyoruz! Lütfen şu adımları izleyin:

1. Projeyi fork edin
2. Feature branch oluşturun (`git checkout -b feature/yenilik`)
3. Değişikliklerinizi commit edin (`git commit -m 'Yeni özellik eklendi'`)
4. Branch'inizi push edin (`git push origin feature/yenilik`)
5. Pull Request oluşturun

---

## 📞 İletişim ve Destek

- **Soru/Öneri**: Issue açın
- **E-posta**: destek@example.com
- **Dokümantasyon**: Bu README dosyası

---

## ⭐ Teşekkürler

Bu projeyi faydalı bulduysanız yıldız vermeyi unutmayın! ⭐

---

## 📚 Kaynaklar

- [YOLOv8 Dokümantasyonu](https://docs.ultralytics.com/)
- [EasyOCR GitHub](https://github.com/JaidedAI/EasyOCR)
- [OpenCV Dokümantasyonu](https://docs.opencv.org/)
- [Python Tkinter Tutorial](https://docs.python.org/3/library/tkinter.html)

---

**💡 İpucu**: İlk kullanımda modellerin indirilmesi zaman alabilir. Sabırlı olun!

**🔒 Güvenlik**: RTSP şifrelerinizi güvenli tutun ve paylaşmayın!

**📈 Performans**: En iyi sonuç için 720p çözünürlük ve iyi aydınlatma önerilir!


