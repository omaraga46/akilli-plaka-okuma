@echo off
chcp 65001 >nul
echo ╔════════════════════════════════════════════════════════════╗
echo ║     AKILLI PLAKA OKUMA SİSTEMİ - KURULUM                  ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

REM Python kurulu mu kontrol et
python --version >nul 2>&1
if errorlevel 1 (
    echo [HATA] Python bulunamadı!
    echo Lütfen Python 3.8 veya üzeri sürümü yükleyin:
    echo https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

echo [1/4] Python versiyonu kontrol ediliyor...
python --version
echo.

REM Sanal ortam oluştur
echo [2/4] Sanal ortam oluşturuluyor...
if not exist venv (
    python -m venv venv
    echo ✓ Sanal ortam oluşturuldu
) else (
    echo ✓ Sanal ortam zaten mevcut
)
echo.

REM Sanal ortamı aktifleştir
echo [3/4] Sanal ortam aktifleştiriliyor...
call venv\Scripts\activate.bat
echo ✓ Sanal ortam aktif
echo.

REM Kütüphaneleri yükle
echo [4/4] Kütüphaneler yükleniyor (bu işlem birkaç dakika sürebilir)...
echo.
python -m pip install --upgrade pip
pip install -r requirements.txt
echo.

if errorlevel 1 (
    echo [HATA] Kütüphane yüklemesi başarısız!
    echo Lütfen internet bağlantınızı kontrol edin.
    pause
    exit /b 1
)

echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║     KURULUM TAMAMLANDI!                                    ║
echo ╚════════════════════════════════════════════════════════════╝
echo.
echo Uygulamayı başlatmak için: calistir.bat
echo.
pause


