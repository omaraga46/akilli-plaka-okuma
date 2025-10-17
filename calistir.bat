@echo off
chcp 65001 >nul
echo ╔════════════════════════════════════════════════════════════╗
echo ║     AKILLI PLAKA OKUMA SİSTEMİ                            ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

REM Sanal ortam var mı kontrol et
if not exist venv (
    echo [HATA] Sanal ortam bulunamadı!
    echo Önce kurulum.bat dosyasını çalıştırın.
    echo.
    pause
    exit /b 1
)

REM Sanal ortamı aktifleştir
echo Uygulama başlatılıyor...
call venv\Scripts\activate.bat
echo.

REM Uygulamayı çalıştır
python main.py

REM Hata kontrolü
if errorlevel 1 (
    echo.
    echo [HATA] Uygulama bir hata ile sonlandı!
    echo.
    pause
)


