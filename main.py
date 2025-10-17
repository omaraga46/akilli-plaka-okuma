"""
Akıllı Plaka Okuma Sistemi - Ana Uygulama
==========================================

Bu uygulama IP kameralardan RTSP akışı alarak araç plakalarını otomatik okur.
YOLO ile plaka tespiti, EasyOCR ile metin okuma yapar.
Okunan plakalar tarih-saat ile CSV dosyasına kaydedilir.

Kullanım:
    python main.py

Gereksinimler:
    - Python 3.8+
    - requirements.txt içindeki kütüphaneler

Özellikler:
    - RTSP kamera desteği
    - Gerçek zamanlı plaka okuma
    - CSV kayıt sistemi
    - Kullanıcı dostu GUI
    - Düşük donanım optimizasyonu
"""

import cv2
import time
import threading
from datetime import datetime
import sys
import os

# Kendi modüllerimizi içe aktar
from utils.plate_detector import PlateDetector
from utils.ocr_reader import OCRReader
from utils.csv_manager import CSVManager
from utils.gui import PlateReaderGUI


class PlateReaderApp:
    """
    Ana uygulama sınıfı
    
    Tüm modülleri birleştirir ve koordine eder:
    - Video akışı yönetimi
    - Plaka tespiti
    - OCR okuma
    - CSV kaydetme
    - GUI güncellemeleri
    """
    
    def __init__(self):
        """
        Uygulama başlatıcı
        """
        print("=" * 60)
        print("🚗 AKILLI PLAKA OKUMA SİSTEMİ")
        print("=" * 60)
        print()
        
        # Değişkenler
        self.is_running = False
        self.video_thread = None
        self.cap = None
        self.rtsp_url = ""
        self.school_name = "genel"
        
        # Modüller
        self.detector = None
        self.ocr_reader = None
        self.csv_manager = None
        self.gui = None
        
        # FPS hesaplama
        self.fps = 0
        self.frame_count = 0
        self.start_time = time.time()
        
        # Son okunan plaka (tekrar engelleme için)
        self.last_read_plate = None
        self.last_read_time = None
        
        print("⏳ Modüller başlatılıyor...")
        self._initialize_modules()
        print()
        print("✓ Uygulama başarıyla başlatıldı!")
        print("✓ GUI penceresi açılıyor...")
        print()
    
    def _initialize_modules(self):
        """
        Tüm modülleri başlat
        """
        # 1. Plaka tespit modülü
        print("\n[1/3] Plaka Tespit Modülü")
        self.detector = PlateDetector(confidence_threshold=0.3)
        
        # 2. OCR okuyucu modülü
        print("\n[2/3] OCR Okuyucu Modülü")
        self.ocr_reader = OCRReader(languages=['tr', 'en'], gpu=False)
        
        # 3. GUI
        print("\n[3/3] Kullanıcı Arayüzü")
        self.gui = PlateReaderGUI()
        self.gui.set_callback(self._handle_gui_event)
        
        print("\n✓ Tüm modüller hazır!")
    
    def _handle_gui_event(self, action, data):
        """
        GUI olaylarını işle
        
        Args:
            action (str): Olay tipi (start, stop, view_records)
            data (dict): Olay verileri
        """
        if action == 'start':
            self._start_reading(data['rtsp_url'], data['school_name'])
        
        elif action == 'stop':
            self._stop_reading()
        
        elif action == 'view_records':
            self._show_records_window()
    
    def _start_reading(self, rtsp_url, school_name):
        """
        Plaka okuma işlemini başlat
        
        Args:
            rtsp_url (str): RTSP kamera URL'i
            school_name (str): Okul/kurum adı
        """
        if self.is_running:
            return
        
        self.rtsp_url = rtsp_url
        self.school_name = school_name
        
        # CSV yöneticisini başlat
        self.csv_manager = CSVManager(school_name=school_name)
        
        # İstatistikleri güncelle
        self._update_statistics()
        
        # Video thread'ini başlat
        self.is_running = True
        self.video_thread = threading.Thread(target=self._video_loop, daemon=True)
        self.video_thread.start()
        
        print(f"\n▶ Okuma başlatıldı: {rtsp_url}")
        print(f"📁 Kayıt dosyası: data/{school_name}.csv")
    
    def _stop_reading(self):
        """
        Plaka okuma işlemini durdur
        """
        if not self.is_running:
            return
        
        print("\n⏸ Okuma durduruluyor...")
        self.is_running = False
        
        # Video thread'inin bitmesini bekle
        if self.video_thread:
            self.video_thread.join(timeout=2)
        
        # Kamera bağlantısını kapat
        if self.cap:
            self.cap.release()
            self.cap = None
        
        print("✓ Okuma durduruldu")
    
    def _video_loop(self):
        """
        Ana video işleme döngüsü (thread içinde çalışır)
        """
        try:
            # Kamera bağlantısını aç
            print(f"📹 Kameraya bağlanılıyor: {self.rtsp_url}")
            self.cap = cv2.VideoCapture(self.rtsp_url)
            
            if not self.cap.isOpened():
                print("✗ Kamera bağlantısı kurulamadı!")
                self.gui.update_status("Bağlantı Hatası", "red")
                self.is_running = False
                return
            
            print("✓ Kamera bağlantısı başarılı!")
            self.gui.update_status("Çalışıyor", "green")
            
            # FPS hesaplama için
            frame_time = time.time()
            
            while self.is_running:
                ret, frame = self.cap.read()
                
                if not ret:
                    print("⚠ Frame alınamadı, yeniden bağlanılıyor...")
                    time.sleep(1)
                    continue
                
                # Plaka tespiti ve okuma
                self._process_frame(frame)
                
                # GUI'yi güncelle
                self.gui.update_video(frame)
                
                # FPS hesapla
                self._calculate_fps()
                
                # CPU kullanımını azaltmak için kısa bekleme
                time.sleep(0.01)
            
        except Exception as e:
            print(f"✗ Video döngüsü hatası: {e}")
            self.gui.update_status("Hata", "red")
        
        finally:
            if self.cap:
                self.cap.release()
    
    def _process_frame(self, frame):
        """
        Frame'i işle: plaka tespit et ve oku
        
        Args:
            frame: OpenCV görüntüsü
        """
        # Plaka tespiti
        plates = self.detector.detect_plates(frame)
        
        if not plates:
            return
        
        # Tespit edilen plakaları çiz
        self.detector.draw_detections(frame, plates)
        
        # Her tespit edilen plaka için OCR yap
        for plate_coords in plates:
            # Plaka bölgesini kes
            plate_img = self.detector.extract_plate_region(frame, plate_coords)
            
            if plate_img is None or plate_img.size == 0:
                continue
            
            # OCR ile plaka metnini oku
            plate_text = self.ocr_reader.read_plate(plate_img)
            
            if plate_text:
                # Tekrar okumayı engelle (son 5 saniye içinde aynı plaka)
                current_time = time.time()
                if (self.last_read_plate == plate_text and 
                    self.last_read_time and 
                    current_time - self.last_read_time < 5):
                    continue
                
                # Plakayı kaydet
                confidence = plate_coords[4] if len(plate_coords) > 4 else 1.0
                success = self.csv_manager.save_plate(
                    plate_text, 
                    confidence=confidence,
                    prevent_duplicate=True,
                    duplicate_timeout=60
                )
                
                if success:
                    # GUI'yi güncelle
                    formatted_plate = self.ocr_reader.format_plate_display(plate_text)
                    self.gui.update_last_plate(formatted_plate)
                    
                    # Son plakaları güncelle
                    self._update_last_plates()
                    
                    # İstatistikleri güncelle
                    self._update_statistics()
                    
                    # Son okunan plakayı kaydet
                    self.last_read_plate = plate_text
                    self.last_read_time = current_time
                    
                    print(f"✓ Plaka okundu ve kaydedildi: {formatted_plate}")
    
    def _calculate_fps(self):
        """
        FPS (Frame Per Second) hesapla
        """
        self.frame_count += 1
        
        # Her 30 frame'de bir FPS'i güncelle
        if self.frame_count % 30 == 0:
            end_time = time.time()
            elapsed = end_time - self.start_time
            
            if elapsed > 0:
                self.fps = 30 / elapsed
                self.gui.update_fps(self.fps)
            
            self.start_time = end_time
            self.frame_count = 0
    
    def _update_last_plates(self):
        """
        Son okunan plakalar listesini güncelle
        """
        if not self.csv_manager:
            return
        
        plates = self.csv_manager.get_last_plates(count=10)
        
        # Formatla
        formatted_plates = []
        for plate, date, time_str in plates:
            formatted = self.ocr_reader.format_plate_display(plate)
            formatted_plates.append((formatted, date, time_str))
        
        self.gui.update_plates_list(formatted_plates)
    
    def _update_statistics(self):
        """
        İstatistikleri güncelle
        """
        if not self.csv_manager:
            return
        
        stats = self.csv_manager.get_statistics()
        self.gui.update_statistics(stats)
    
    def _show_records_window(self):
        """
        Kayıtlar penceresini göster
        """
        if not self.csv_manager:
            return
        
        # Yeni pencere oluştur
        records_window = tk.Toplevel(self.gui.root)
        records_window.title("Tüm Kayıtlar")
        records_window.geometry("800x600")
        records_window.configure(bg='#2C3E50')
        
        # Başlık
        title_label = tk.Label(
            records_window,
            text=f"📋 {self.school_name.upper()} - TÜM KAYITLAR",
            font=('Segoe UI', 16, 'bold'),
            bg='#34495E',
            fg='#ECF0F1',
            pady=15
        )
        title_label.pack(fill=tk.X)
        
        # Treeview
        import tkinter as tk
        from tkinter import ttk
        
        tree_frame = tk.Frame(records_window, bg='#2C3E50')
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        columns = ('Sıra', 'Tarih', 'Saat', 'Plaka', 'Güven')
        tree = ttk.Treeview(tree_frame, columns=columns, show='headings')
        
        tree.heading('Sıra', text='#')
        tree.heading('Tarih', text='Tarih')
        tree.heading('Saat', text='Saat')
        tree.heading('Plaka', text='Plaka')
        tree.heading('Güven', text='Güven Skoru')
        
        tree.column('Sıra', width=50, anchor=tk.CENTER)
        tree.column('Tarih', width=120, anchor=tk.CENTER)
        tree.column('Saat', width=100, anchor=tk.CENTER)
        tree.column('Plaka', width=150, anchor=tk.CENTER)
        tree.column('Güven', width=100, anchor=tk.CENTER)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscroll=scrollbar.set)
        
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Verileri yükle
        df = self.csv_manager.get_records()
        
        for idx, row in df.iterrows():
            plate_formatted = self.ocr_reader.format_plate_display(row['Plaka'])
            tree.insert('', tk.END, values=(
                idx + 1,
                row['Tarih'],
                row['Saat'],
                plate_formatted,
                row['Güven Skoru']
            ))
        
        # Kapat butonu
        close_button = tk.Button(
            records_window,
            text="Kapat",
            font=('Segoe UI', 11, 'bold'),
            bg='#E74C3C',
            fg='white',
            command=records_window.destroy,
            cursor='hand2'
        )
        close_button.pack(pady=10)
    
    def run(self):
        """
        Uygulamayı çalıştır
        """
        try:
            self.gui.run()
        except KeyboardInterrupt:
            print("\n\n⚠ Uygulama kullanıcı tarafından sonlandırıldı")
        finally:
            self.cleanup()
    
    def cleanup(self):
        """
        Temizlik işlemleri
        """
        print("\n🧹 Temizlik yapılıyor...")
        
        self._stop_reading()
        
        if self.gui:
            try:
                self.gui.destroy()
            except:
                pass
        
        print("✓ Temizlik tamamlandı")
        print("👋 Görüşürüz!")


def main():
    """
    Ana fonksiyon
    """
    try:
        # Uygulamayı başlat
        app = PlateReaderApp()
        app.run()
    
    except Exception as e:
        print(f"\n✗ HATA: {e}")
        import traceback
        traceback.print_exc()
        input("\nDevam etmek için Enter'a basın...")
        sys.exit(1)


if __name__ == "__main__":
    main()


