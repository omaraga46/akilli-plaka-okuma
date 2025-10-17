#!/bin/bash

echo "╔════════════════════════════════════════════════════════════╗"
echo "║     AKILLI PLAKA OKUMA SİSTEMİ                            ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Sanal ortam var mı kontrol et
if [ ! -d "venv" ]; then
    echo "[HATA] Sanal ortam bulunamadı!"
    echo "Önce ./kurulum.sh dosyasını çalıştırın."
    exit 1
fi

# Sanal ortamı aktifleştir
echo "Uygulama başlatılıyor..."
source venv/bin/activate
echo ""

# Uygulamayı çalıştır
python main.py

# Hata kontrolü
if [ $? -ne 0 ]; then
    echo ""
    echo "[HATA] Uygulama bir hata ile sonlandı!"
    echo ""
fi


