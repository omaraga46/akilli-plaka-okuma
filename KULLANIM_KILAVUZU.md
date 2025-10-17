# 📖 Akıllı Plaka Okuma Sistemi - Detaylı Kullanım Kılavuzu

## İçindekiler
1. [Hızlı Başlangıç](#hızlı-başlangıç)
2. [Kurulum Adımları](#kurulum-adımları)
3. [Uygulama Kullanımı](#uygulama-kullanımı)
4. [RTSP Kamera Bağlantısı](#rtsp-kamera-bağlantısı)
5. [Sorun Giderme](#sorun-giderme)
6. [İpuçları ve Püf Noktaları](#ipuçları-ve-püf-noktaları)

---

## Hızlı Başlangıç

### Windows Kullanıcıları İçin

1. **Kurulum**
   ```
   Çift tıklayın: kurulum.bat
   ```
   - Bu işlem 5-10 dakika sürebilir
   - İnternet bağlantısı gereklidir

2. **Çalıştırma**
   ```
   Çift tıklayın: calistir.bat
   ```

### Linux/Mac Kullanıcıları İçin

1. **Kurulum**
   ```bash
   chmod +x kurulum.sh
   ./kurulum.sh
   ```

2. **Çalıştırma**
   ```bash
   chmod +x calistir.sh
   ./calistir.sh
   ```

---

## Kurulum Adımları

### 1. Python Kurulumu

**Windows:**
- [Python 3.8+](https://www.python.org/downloads/) indirin
- Kurulumda "Add Python to PATH" seçeneğini işaretleyin

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv python3-tk
```

**Linux (Fedora):**
```bash
sudo dnf install python3 python3-pip python3-tkinter
```

### 2. Proje Dosyalarını İndirme

```bash
# Git ile
git clone <repo-url>
cd plaka

# Veya ZIP dosyasını indirip açın
```

### 3. Otomatik Kurulum

**Windows:** `kurulum.bat` dosyasını çalıştırın

**Linux/Mac:** `./kurulum.sh` dosyasını çalıştırın

### 4. Manuel Kurulum (Gerekirse)

```bash
# Sanal ortam oluştur
python -m venv venv

# Sanal ortamı aktifleştir (Windows)
venv\Scripts\activate

# Sanal ortamı aktifleştir (Linux/Mac)
source venv/bin/activate

# Kütüphaneleri yükle
pip install -r requirements.txt
```

---

## Uygulama Kullanımı

### Ana Ekran Bileşenleri

```
┌─────────────────────────────────────────────────────────┐
│  🚗 AKILLI PLAKA OKUMA SİSTEMİ                          │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ┌────────────────┐  ┌─────────────────────────────┐  │
│  │                │  │  ⚙️ KONTROLLER              │  │
│  │  📹 CANLI     │  │                              │  │
│  │  GÖRÜNTÜ      │  │  RTSP URL: [____________]  │  │
│  │                │  │  Okul Adı: [____________]  │  │
│  │                │  │                              │  │
│  │                │  │  [▶ BAŞLAT]  [⏸ DURDUR]  │  │
│  │                │  │                              │  │
│  └────────────────┘  │  İstatistikler:             │  │
│  ● Durum: Hazır      │  Toplam Kayıt: 0           │  │
│  FPS: 0              │  Bugünkü: 0                 │  │
│                      │  Benzersiz: 0               │  │
│                      │                              │  │
│                      │  Son Plaka: [  -  ]        │  │
│                      │                              │  │
│                      │  [📋 KAYITLARI GÖR]        │  │
│                      └──────────────────────────────┘  │
├─────────────────────────────────────────────────────────┤
│  📝 SON OKUNAN PLAKALAR                                 │
│  ┌───────────────────────────────────────────────────┐ │
│  │ Plaka       │ Tarih        │ Saat      │          │ │
│  ├───────────────────────────────────────────────────┤ │
│  │ 34 ABC 1234 │ 2024-01-15  │ 14:30:25  │          │ │
│  │ 06 XYZ 5678 │ 2024-01-15  │ 14:25:10  │          │ │
│  └───────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────┘
```

### Adım 1: RTSP Bağlantı Ayarları

1. **RTSP URL Girin**
   - Kameranızın RTSP adresini "RTSP URL" alanına yazın
   - Formatlar:
     - Şifresiz: `rtsp://192.168.1.100:554/stream1`
     - Şifreli: `rtsp://admin:12345@192.168.1.100:554/stream1`

2. **Okul/Kurum Adı Girin**
   - Kayıtların saklanacağı dosya adı
   - Örnek: `ahmet_yesevi_okulu`
   - Sadece harf, rakam ve alt çizgi kullanın
   - Türkçe karakter kullanmayın

### Adım 2: Sistemi Başlatma

1. **BAŞLAT** butonuna tıklayın
2. Sistem kameraya bağlanacak (5-10 saniye sürebilir)
3. Canlı görüntü yüklenecek
4. Durum: "Çalışıyor" olacak

### Adım 3: Plaka Okuma

- Sistem otomatik olarak plakaları tespit eder ve okur
- Okunan plakalar **Son Okunan Plaka** bölümünde gösterilir
- Alt panelde son 10 kayıt görüntülenir
- Her plaka tarih-saat ile CSV dosyasına kaydedilir

### Adım 4: Kayıtları Görüntüleme

1. **KAYITLARI GÖR** butonuna tıklayın
2. Yeni bir pencere açılır
3. Tüm kayıtları görebilirsiniz
4. Sıra numarası, tarih, saat, plaka ve güven skoru görünür

### Adım 5: Sistemi Durdurma

1. **DURDUR** butonuna tıklayın
2. Kamera bağlantısı kesilir
3. Durum: "Durduruldu" olur
4. İstatistikler ve kayıtlar korunur

---

## RTSP Kamera Bağlantısı

### RTSP URL Bulma

#### Hikvision Kameralar
```
rtsp://kullanici:sifre@IP:554/Streaming/Channels/101
rtsp://admin:12345@192.168.1.64:554/Streaming/Channels/101
```

#### Dahua Kameralar
```
rtsp://kullanici:sifre@IP:554/cam/realmonitor?channel=1&subtype=0
rtsp://admin:admin@192.168.1.108:554/cam/realmonitor?channel=1&subtype=0
```

#### TP-Link Kameralar
```
rtsp://kullanici:sifre@IP:554/stream1
rtsp://admin:admin@192.168.1.100:554/stream1
```

#### Generic/Diğer Kameralar
```
rtsp://IP:554/avstream/channel=1/stream=0.sdp
rtsp://169.254.23.108:554/avstream/channel=1/stream=0.sdp
```

### Kamera Ayarlarını Öğrenme

1. **Kamera Web Arayüzü**
   - Tarayıcıda `http://KAMERA-IP` adresine gidin
   - Kullanıcı adı ve şifre ile giriş yapın
   - Ayarlar > Ağ > RTSP bölümünü bulun

2. **VLC ile Test Etme**
   - VLC Media Player açın
   - Medya > Ağ Akışını Aç
   - RTSP URL'ini girin
   - Oynat'a tıklayın
   - Görüntü gelirse URL doğrudur

3. **Kamera Üreticisi Dokümantasyonu**
   - Kamera markası + "RTSP URL" Google'da arayın
   - Kullanım kılavuzuna bakın

### Bağlantı Sorunları

**Problem:** Kameraya bağlanılamıyor

**Kontrol Listesi:**
- [ ] IP adresi doğru mu?
- [ ] Port numarası doğru mu? (genellikle 554)
- [ ] Kullanıcı adı ve şifre doğru mu?
- [ ] Kamera açık ve ağda mı?
- [ ] Firewall kamera bağlantısını engelliyor mu?
- [ ] RTSP servisi kamerada aktif mi?

**Test Komutları:**

```bash
# Kameraya ping at
ping KAMERA-IP

# Port kontrolü (Windows)
Test-NetConnection KAMERA-IP -Port 554

# Port kontrolü (Linux)
nc -zv KAMERA-IP 554
```

---

## Sorun Giderme

### 1. Python Hatası

**Hata:** `'python' is not recognized`

**Çözüm:**
- Python'u PATH'e ekleyin
- Veya `python3` yazın (Linux/Mac)

### 2. Kütüphane Hatası

**Hata:** `ModuleNotFoundError: No module named 'cv2'`

**Çözüm:**
```bash
pip install opencv-python
```

### 3. YOLO Model Hatası

**Hata:** Model indirilemedi

**Çözüm:**
```bash
# Manuel indirme
# https://github.com/ultralytics/assets/releases/download/v0.0.0/yolov8n.pt
# İndirilen dosyayı models/ klasörüne koyun
```

### 4. EasyOCR Hatası

**Hata:** EasyOCR başlatılamadı

**Çözüm:**
```bash
pip uninstall easyocr
pip install easyocr
```

### 5. Tkinter Hatası (Linux)

**Hata:** `ModuleNotFoundError: No module named '_tkinter'`

**Çözüm:**
```bash
# Ubuntu/Debian
sudo apt install python3-tk

# Fedora
sudo dnf install python3-tkinter
```

### 6. Yavaş Çalışma

**Çözüm:**
- Kamera çözünürlüğünü düşürün (720p)
- `config.py` içinde `FRAME_SKIP = 2` yapın
- Arka plan programlarını kapatın

### 7. Plakalar Yanlış Okunuyor

**Çözüm:**
- Kamera açısını ayarlayın (45 derece ideal)
- Aydınlatmayı iyileştirin
- Kamera netleme ayarlarını kontrol edin
- `config.py` içinde `OCR_CONFIDENCE_THRESHOLD = 0.5` yapın

---

## İpuçları ve Püf Noktaları

### 🎯 En İyi Performans İçin

1. **Kamera Yerleşimi**
   - Kamerayı plakaya 3-5 metre mesafeden yerleştirin
   - 30-45 derece açıyla konumlandırın
   - Doğrudan güneş ışığından kaçının

2. **Aydınlatma**
   - Gece için IR veya LED aydınlatma kullanın
   - Gün ışığında gölge oluşmamasına dikkat edin
   - Kamera otomatik netleme özelliğini aktif tutun

3. **Ağ Bağlantısı**
   - Kablolu bağlantı tercih edin
   - WiFi kullanıyorsanız sinyal gücünü kontrol edin
   - Güçlü bir router kullanın

4. **Kamera Ayarları**
   - Çözünürlük: 1280x720 (HD) önerilir
   - FPS: 15-20 yeterlidir
   - Bit rate: 2-4 Mbps ideal
   - H.264 codec kullanın

### 💡 Kullanım İpuçları

1. **Çoklu Okul Yönetimi**
   - Her okul için farklı bir ad kullanın
   - Örnek: `okul1_giris`, `okul2_cikis`
   - CSV dosyaları `data/` klasöründe ayrı ayrı saklanır

2. **Kayıt Yönetimi**
   - CSV dosyalarını Excel ile açabilirsiniz
   - Düzenli yedek alın
   - Eski kayıtları arşivleyin

3. **Performans Optimizasyonu**
   - Düşük donanımda `config.py` içinde:
     - `FRAME_SKIP = 2` (her 2 frame'de 1 işle)
     - `IMAGE_SCALE = 0.75` (görüntü boyutunu küçült)
     - `USE_GPU = False` (GPU yoksa)

4. **Test Modu**
   ```bash
   # Gerçek kamera olmadan test için
   python test_camera_simulator.py
   ```

### 🔧 Gelişmiş Ayarlar

**`config.py` dosyasını düzenleyerek:**

- Tespit hassasiyetini ayarlayın
- Tekrar okuma süresini değiştirin
- GUI renklerini özelleştirin
- OCR dillerini ekleyin/çıkarın

### 📊 Raporlama

**CSV verilerini analiz etmek için:**

```python
import pandas as pd

# Verileri oku
df = pd.read_csv('data/okul_adi.csv')

# Bugünkü kayıtlar
bugun = df[df['Tarih'] == '2024-01-15']
print(f"Bugün {len(bugun)} araç geçti")

# En çok gelen plakalar
en_cok = df['Plaka'].value_counts().head(10)
print(en_cok)
```

### 🎓 Eğitim ve Destek

- README.md dosyasını okuyun
- Örnek RTSP URL'lerini deneyin
- Test modu ile sistemi tanıyın
- Kamera üreticisi dokümantasyonunu inceleyin

---

## Sık Sorulan Sorular (SSS)

**S: Kaç kamera destekleniyor?**  
C: Şu anda bir kamera desteklenmektedir. Çoklu kamera için kod geliştirmesi gerekir.

**S: İnternet gerekli mi?**  
C: Sadece ilk kurulumda. Sonrasında çevrimdışı çalışır.

**S: GPU gerekli mi?**  
C: Hayır, CPU ile de çalışır. GPU opsiyoneldir.

**S: Hangi plaka formatları destekleniyor?**  
C: Türk plaka formatı: 34 ABC 1234 (2 rakam, 1-3 harf, 2-4 rakam)

**S: Kayıtlar nerede saklanıyor?**  
C: `data/okul_adi.csv` dosyasında (Excel ile açılabilir)

**S: Hatalı okunan plakaları düzeltebilir miyim?**  
C: Evet, CSV dosyasını Excel ile açıp düzeltebilirsiniz.

**S: Sistem gece çalışır mı?**  
C: Evet, ancak kameranızda IR (gece görüş) özelliği olmalı.

---

## Destek

Sorunlarınız için:
1. Bu kılavuzu kontrol edin
2. README.md dosyasını okuyun
3. Issue açın (GitHub varsa)
4. E-posta gönderin

---

**Son Güncelleme:** Ocak 2024  
**Versiyon:** 1.0


