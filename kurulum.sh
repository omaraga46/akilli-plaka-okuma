#!/bin/bash

echo "╔════════════════════════════════════════════════════════════╗"
echo "║     AKILLI PLAKA OKUMA SİSTEMİ - KURULUM                  ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Python kurulu mu kontrol et
if ! command -v python3 &> /dev/null; then
    echo "[HATA] Python3 bulunamadı!"
    echo "Ubuntu/Debian için: sudo apt install python3 python3-pip python3-venv"
    echo "Fedora için: sudo dnf install python3 python3-pip"
    exit 1
fi

echo "[1/4] Python versiyonu kontrol ediliyor..."
python3 --version
echo ""

# Sanal ortam oluştur
echo "[2/4] Sanal ortam oluşturuluyor..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✓ Sanal ortam oluşturuldu"
else
    echo "✓ Sanal ortam zaten mevcut"
fi
echo ""

# Sanal ortamı aktifleştir
echo "[3/4] Sanal ortam aktifleştiriliyor..."
source venv/bin/activate
echo "✓ Sanal ortam aktif"
echo ""

# Kütüphaneleri yükle
echo "[4/4] Kütüphaneler yükleniyor (bu işlem birkaç dakika sürebilir)..."
echo ""
pip install --upgrade pip
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "[HATA] Kütüphane yüklemesi başarısız!"
    echo "Lütfen internet bağlantınızı kontrol edin."
    exit 1
fi

echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║     KURULUM TAMAMLANDI!                                    ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""
echo "Uygulamayı başlatmak için: ./calistir.sh"
echo ""


