"""
Yapılandırma Dosyası
-------------------
Uygulama ayarlarını bu dosyadan yönetebilirsiniz.
"""

# ==================== KAMERA AYARLARI ====================

# Varsayılan RTSP URL (GUI'den değiştirilebilir)
DEFAULT_RTSP_URL = "rtsp://169.254.23.108:554/avstream/channel=1/stream=0.sdp"

# Varsayılan okul/kurum adı
DEFAULT_SCHOOL_NAME = "genel"

# Kamera bağlantı timeout süresi (saniye)
CAMERA_TIMEOUT = 10

# Yeniden bağlanma denemesi sayısı
RECONNECT_ATTEMPTS = 3


# ==================== PLAKA TESPİT AYARLARI ====================

# YOLO model dosyası (models/ klasöründe olmalı veya otomatik indirilir)
YOLO_MODEL_PATH = "yolov8n.pt"

# Plaka tespit güven eşiği (0-1 arası, düşük değer = daha fazla tespit)
DETECTION_CONFIDENCE = 0.25

# Tespit edilecek araç sınıfları (COCO dataset)
# 2=car, 3=motorcycle, 5=bus, 7=truck
VEHICLE_CLASSES = [2, 3, 5, 7]


# ==================== OCR AYARLARI ====================

# EasyOCR dil desteği
OCR_LANGUAGES = ['tr', 'en']

# GPU kullanımı (True = GPU, False = CPU)
# Not: GPU kullanımı için CUDA kurulu olmalı
USE_GPU = False

# OCR minimum güven eşiği (0-1 arası)
OCR_CONFIDENCE_THRESHOLD = 0.3


# ==================== KAYIT AYARLARI ====================

# CSV dosyalarının saklanacağı klasör
DATA_FOLDER = "data"

# Tekrarlı kayıt engelleme süresi (saniye)
# Aynı plaka bu süre içinde tekrar kaydedilmez
DUPLICATE_TIMEOUT = 60

# Tekrarlı kayıt engellemeyi etkinleştir/kapat
PREVENT_DUPLICATE = True


# ==================== GUI AYARLARI ====================

# Pencere boyutu
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 800

# Video canvas boyutu
VIDEO_WIDTH = 640
VIDEO_HEIGHT = 480

# Son kaydedilen plaka listesi boyutu
LAST_PLATES_COUNT = 10

# FPS hesaplama aralığı (frame sayısı)
FPS_UPDATE_INTERVAL = 30


# ==================== PERFORMANS AYARLARI ====================

# Frame işleme gecikmesi (saniye)
# Düşük değer = daha hızlı ama yüksek CPU kullanımı
# Yüksek değer = daha yavaş ama düşük CPU kullanımı
FRAME_DELAY = 0.01

# Frame atlama (her X frame'de bir işle, 1=hepsini işle)
# Örnek: FRAME_SKIP=2 ise her 2 frame'de 1 işlenir (2x hızlı)
FRAME_SKIP = 1

# Görüntü ölçeklendirme faktörü (0.5 = yarı boyut, 1.0 = orijinal)
# Düşük değer = daha hızlı ama düşük kalite
IMAGE_SCALE = 1.0


# ==================== TÜRK PLAKA FORMATI ====================

# Geçerli Türk plaka regex formatı
TURKISH_PLATE_PATTERN = r'^[0-9]{2}[A-Z]{1,3}[0-9]{2,4}$'

# Plaka görüntüleme formatı
# True = "34 ABC 1234", False = "34ABC1234"
FORMAT_PLATE_DISPLAY = True


# ==================== LOGLAMA AYARLARI ====================

# Konsol çıktılarını göster
VERBOSE = True

# Log dosyası oluştur
ENABLE_LOG_FILE = False

# Log dosyası yolu
LOG_FILE = "app.log"


# ==================== GELİŞMİŞ AYARLAR ====================

# Görüntü ön işleme etkinleştir
ENABLE_IMAGE_PREPROCESSING = True

# Keskinleştirme etkinleştir
ENABLE_SHARPENING = True

# Kontrast iyileştirme etkinleştir (CLAHE)
ENABLE_CLAHE = True

# Gürültü azaltma etkinleştir
ENABLE_DENOISING = True

# Plaka bölgesi büyütme faktörü (OCR için)
PLATE_SCALE_FACTOR = 2


# ==================== TEST MODU ====================

# Test modu (video dosyasından okuma)
TEST_MODE = False

# Test video dosyası
TEST_VIDEO_PATH = "test_video.mp4"


# ==================== RENK AYARLARI (GUI) ====================

# Renk paletleri (HEX format)
COLOR_PRIMARY = "#2C3E50"      # Ana arka plan
COLOR_SECONDARY = "#34495E"    # İkincil arka plan
COLOR_ACCENT = "#3498DB"       # Vurgu rengi
COLOR_SUCCESS = "#27AE60"      # Başarı rengi
COLOR_DANGER = "#E74C3C"       # Hata rengi
COLOR_WARNING = "#F39C12"      # Uyarı rengi
COLOR_TEXT = "#ECF0F1"         # Metin rengi


# ==================== BİLDİRİM AYARLARI ====================

# Plaka okunduğunda ses çal
ENABLE_SOUND = False

# Ses dosyası yolu
SOUND_FILE = "notification.wav"

# Her plaka okunduğunda bildirim göster
SHOW_NOTIFICATION = True


