"""
Tkinter GUI Modülü
------------------
Bu modül, masaüstü kullanıcı arayüzünü oluşturur.
Canlı video görüntüleme, kontrol butonları ve kayıt listeleme.
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from PIL import Image, ImageTk
import cv2
import threading


class PlateReaderGUI:
    """
    Plaka Okuma Sistemi GUI Sınıfı
    
    Özellikler:
    - Canlı video gösterimi
    - Başlat/Durdur kontrolleri
    - RTSP bağlantı ayarları
    - Son okunan plakalar listesi
    - İstatistikler
    - Kayıt görüntüleme
    """
    
    def __init__(self, window_title="Akıllı Plaka Okuma Sistemi"):
        """
        GUI başlatıcı
        
        Args:
            window_title (str): Pencere başlığı
        """
        self.root = tk.Tk()
        self.root.title(window_title)
        self.root.geometry("1200x800")
        self.root.configure(bg='#2C3E50')
        
        # Değişkenler
        self.is_running = False
        self.video_callback = None
        self.last_plates = []
        
        # GUI bileşenlerini oluştur
        self._create_widgets()
        
        # İkon ayarla (opsiyonel)
        try:
            self.root.iconbitmap('icon.ico')
        except:
            pass
    
    def _create_widgets(self):
        """
        Tüm GUI bileşenlerini oluştur
        """
        # Ana container
        main_container = tk.Frame(self.root, bg='#2C3E50')
        main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Üst panel (Başlık)
        self._create_header(main_container)
        
        # Orta panel (Video ve kontroller)
        middle_frame = tk.Frame(main_container, bg='#2C3E50')
        middle_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Sol panel (Video gösterimi)
        self._create_video_panel(middle_frame)
        
        # Sağ panel (Kontroller ve bilgiler)
        self._create_control_panel(middle_frame)
        
        # Alt panel (Son okunan plakalar)
        self._create_plates_panel(main_container)
    
    def _create_header(self, parent):
        """
        Başlık panelini oluştur
        """
        header_frame = tk.Frame(parent, bg='#34495E', height=80)
        header_frame.pack(fill=tk.X, pady=(0, 10))
        header_frame.pack_propagate(False)
        
        # Başlık
        title_label = tk.Label(
            header_frame,
            text="🚗 AKILLI PLAKA OKUMA SİSTEMİ",
            font=('Segoe UI', 24, 'bold'),
            bg='#34495E',
            fg='#ECF0F1'
        )
        title_label.pack(pady=20)
    
    def _create_video_panel(self, parent):
        """
        Video gösterim panelini oluştur
        """
        video_frame = tk.Frame(parent, bg='#34495E', width=800)
        video_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Video başlığı
        video_title = tk.Label(
            video_frame,
            text="📹 CANLI GÖRÜNTÜ",
            font=('Segoe UI', 14, 'bold'),
            bg='#34495E',
            fg='#ECF0F1'
        )
        video_title.pack(pady=10)
        
        # Video canvas (görüntü burada gösterilecek)
        self.video_canvas = tk.Canvas(
            video_frame,
            bg='#1C2833',
            width=640,
            height=480,
            highlightthickness=2,
            highlightbackground='#3498DB'
        )
        self.video_canvas.pack(padx=10, pady=10)
        
        # "Bağlantı bekleniyor" mesajı
        self.video_canvas.create_text(
            320, 240,
            text="Kamera bağlantısı bekleniyor...",
            font=('Segoe UI', 14),
            fill='#7F8C8D',
            tags='placeholder'
        )
        
        # Durum çubuğu
        status_frame = tk.Frame(video_frame, bg='#34495E')
        status_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        self.status_label = tk.Label(
            status_frame,
            text="● Durum: Hazır",
            font=('Segoe UI', 10),
            bg='#34495E',
            fg='#2ECC71'
        )
        self.status_label.pack(side=tk.LEFT)
        
        self.fps_label = tk.Label(
            status_frame,
            text="FPS: 0",
            font=('Segoe UI', 10),
            bg='#34495E',
            fg='#ECF0F1'
        )
        self.fps_label.pack(side=tk.RIGHT)
    
    def _create_control_panel(self, parent):
        """
        Kontrol panelini oluştur
        """
        control_frame = tk.Frame(parent, bg='#34495E', width=350)
        control_frame.pack(side=tk.RIGHT, fill=tk.BOTH)
        control_frame.pack_propagate(False)
        
        # Başlık
        control_title = tk.Label(
            control_frame,
            text="⚙️ KONTROLLER",
            font=('Segoe UI', 14, 'bold'),
            bg='#34495E',
            fg='#ECF0F1'
        )
        control_title.pack(pady=10)
        
        # RTSP Bağlantı Ayarları
        rtsp_frame = tk.LabelFrame(
            control_frame,
            text="RTSP Bağlantı",
            font=('Segoe UI', 10, 'bold'),
            bg='#34495E',
            fg='#ECF0F1',
            padx=10,
            pady=10
        )
        rtsp_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(
            rtsp_frame,
            text="RTSP URL:",
            font=('Segoe UI', 9),
            bg='#34495E',
            fg='#ECF0F1'
        ).pack(anchor=tk.W)
        
        self.rtsp_entry = tk.Entry(
            rtsp_frame,
            font=('Segoe UI', 9),
            width=40
        )
        self.rtsp_entry.pack(fill=tk.X, pady=5)
        self.rtsp_entry.insert(0, "rtsp://169.254.23.108:554/avstream/channel=1/stream=0.sdp")
        
        # Okul adı
        tk.Label(
            rtsp_frame,
            text="Okul/Kurum Adı:",
            font=('Segoe UI', 9),
            bg='#34495E',
            fg='#ECF0F1'
        ).pack(anchor=tk.W, pady=(10, 0))
        
        self.school_entry = tk.Entry(
            rtsp_frame,
            font=('Segoe UI', 9),
            width=40
        )
        self.school_entry.pack(fill=tk.X, pady=5)
        self.school_entry.insert(0, "genel")
        
        # Başlat/Durdur Butonları
        button_frame = tk.Frame(control_frame, bg='#34495E')
        button_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.start_button = tk.Button(
            button_frame,
            text="▶ BAŞLAT",
            font=('Segoe UI', 12, 'bold'),
            bg='#27AE60',
            fg='white',
            activebackground='#229954',
            cursor='hand2',
            command=self._on_start_clicked,
            relief=tk.RAISED,
            bd=3
        )
        self.start_button.pack(fill=tk.X, pady=5)
        
        self.stop_button = tk.Button(
            button_frame,
            text="⏸ DURDUR",
            font=('Segoe UI', 12, 'bold'),
            bg='#E74C3C',
            fg='white',
            activebackground='#C0392B',
            cursor='hand2',
            command=self._on_stop_clicked,
            relief=tk.RAISED,
            bd=3,
            state=tk.DISABLED
        )
        self.stop_button.pack(fill=tk.X, pady=5)
        
        # İstatistikler
        stats_frame = tk.LabelFrame(
            control_frame,
            text="İstatistikler",
            font=('Segoe UI', 10, 'bold'),
            bg='#34495E',
            fg='#ECF0F1',
            padx=10,
            pady=10
        )
        stats_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.stats_text = tk.Label(
            stats_frame,
            text="Toplam Kayıt: 0\nBugünkü Kayıt: 0\nBenzersiz Plaka: 0",
            font=('Segoe UI', 9),
            bg='#34495E',
            fg='#ECF0F1',
            justify=tk.LEFT
        )
        self.stats_text.pack(anchor=tk.W)
        
        # Son okunan plaka
        last_plate_frame = tk.LabelFrame(
            control_frame,
            text="Son Okunan Plaka",
            font=('Segoe UI', 10, 'bold'),
            bg='#34495E',
            fg='#ECF0F1',
            padx=10,
            pady=10
        )
        last_plate_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.last_plate_label = tk.Label(
            last_plate_frame,
            text="-",
            font=('Segoe UI', 20, 'bold'),
            bg='#34495E',
            fg='#F39C12'
        )
        self.last_plate_label.pack()
        
        # Kayıtları Gör butonu
        self.view_records_button = tk.Button(
            control_frame,
            text="📋 KAYITLARI GÖR",
            font=('Segoe UI', 11, 'bold'),
            bg='#3498DB',
            fg='white',
            activebackground='#2874A6',
            cursor='hand2',
            command=self._on_view_records_clicked,
            relief=tk.RAISED,
            bd=3
        )
        self.view_records_button.pack(fill=tk.X, padx=10, pady=10)
    
    def _create_plates_panel(self, parent):
        """
        Son okunan plakalar panelini oluştur
        """
        plates_frame = tk.LabelFrame(
            parent,
            text="📝 SON OKUNAN PLAKALAR",
            font=('Segoe UI', 12, 'bold'),
            bg='#34495E',
            fg='#ECF0F1',
            padx=10,
            pady=10
        )
        plates_frame.pack(fill=tk.BOTH, expand=True)
        
        # Treeview (tablo görünümü)
        columns = ('Plaka', 'Tarih', 'Saat')
        self.plates_tree = ttk.Treeview(
            plates_frame,
            columns=columns,
            show='headings',
            height=8
        )
        
        # Sütun başlıkları
        self.plates_tree.heading('Plaka', text='Plaka')
        self.plates_tree.heading('Tarih', text='Tarih')
        self.plates_tree.heading('Saat', text='Saat')
        
        # Sütun genişlikleri
        self.plates_tree.column('Plaka', width=200, anchor=tk.CENTER)
        self.plates_tree.column('Tarih', width=150, anchor=tk.CENTER)
        self.plates_tree.column('Saat', width=150, anchor=tk.CENTER)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(plates_frame, orient=tk.VERTICAL, command=self.plates_tree.yview)
        self.plates_tree.configure(yscroll=scrollbar.set)
        
        self.plates_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def _on_start_clicked(self):
        """
        Başlat butonu tıklandığında
        """
        rtsp_url = self.rtsp_entry.get().strip()
        school_name = self.school_entry.get().strip()
        
        if not rtsp_url:
            messagebox.showerror("Hata", "Lütfen RTSP URL giriniz!")
            return
        
        if not school_name:
            school_name = "genel"
        
        # Callback fonksiyonunu çağır
        if self.video_callback:
            self.is_running = True
            self.video_callback('start', {'rtsp_url': rtsp_url, 'school_name': school_name})
            
            # Buton durumlarını güncelle
            self.start_button.config(state=tk.DISABLED)
            self.stop_button.config(state=tk.NORMAL)
            self.rtsp_entry.config(state=tk.DISABLED)
            self.school_entry.config(state=tk.DISABLED)
            
            self.update_status("Çalışıyor", "green")
    
    def _on_stop_clicked(self):
        """
        Durdur butonu tıklandığında
        """
        if self.video_callback:
            self.is_running = False
            self.video_callback('stop', {})
            
            # Buton durumlarını güncelle
            self.start_button.config(state=tk.NORMAL)
            self.stop_button.config(state=tk.DISABLED)
            self.rtsp_entry.config(state=tk.NORMAL)
            self.school_entry.config(state=tk.NORMAL)
            
            self.update_status("Durduruldu", "red")
    
    def _on_view_records_clicked(self):
        """
        Kayıtları Gör butonu tıklandığında
        """
        if self.video_callback:
            self.video_callback('view_records', {})
    
    def set_callback(self, callback):
        """
        Callback fonksiyonunu ayarla
        
        Args:
            callback: Çağrılacak fonksiyon (action, data)
        """
        self.video_callback = callback
    
    def update_video(self, frame):
        """
        Video frame'ini güncelle
        
        Args:
            frame: OpenCV görüntüsü (BGR)
        """
        if frame is None:
            return
        
        try:
            # BGR'den RGB'ye çevir
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            # Boyutlandır (canvas'a sığdır)
            height, width = frame_rgb.shape[:2]
            max_width = 640
            max_height = 480
            
            scale = min(max_width / width, max_height / height)
            new_width = int(width * scale)
            new_height = int(height * scale)
            
            resized = cv2.resize(frame_rgb, (new_width, new_height))
            
            # PIL Image'e çevir
            img = Image.fromarray(resized)
            imgtk = ImageTk.PhotoImage(image=img)
            
            # Canvas'ı güncelle
            self.video_canvas.delete('all')
            self.video_canvas.create_image(
                max_width // 2,
                max_height // 2,
                image=imgtk,
                anchor=tk.CENTER
            )
            self.video_canvas.image = imgtk  # Referansı sakla
            
        except Exception as e:
            print(f"✗ Video güncelleme hatası: {e}")
    
    def update_status(self, status, color="green"):
        """
        Durum etiketini güncelle
        
        Args:
            status (str): Durum metni
            color (str): Renk (green, red, yellow)
        """
        color_map = {
            'green': '#2ECC71',
            'red': '#E74C3C',
            'yellow': '#F39C12'
        }
        
        self.status_label.config(
            text=f"● Durum: {status}",
            fg=color_map.get(color, '#ECF0F1')
        )
    
    def update_fps(self, fps):
        """
        FPS değerini güncelle
        
        Args:
            fps (float): FPS değeri
        """
        self.fps_label.config(text=f"FPS: {fps:.1f}")
    
    def update_last_plate(self, plate_text):
        """
        Son okunan plaka etiketini güncelle
        
        Args:
            plate_text (str): Plaka metni
        """
        self.last_plate_label.config(text=plate_text)
    
    def update_plates_list(self, plates):
        """
        Plakalar listesini güncelle
        
        Args:
            plates (list): [(plaka, tarih, saat), ...]
        """
        # Mevcut kayıtları temizle
        for item in self.plates_tree.get_children():
            self.plates_tree.delete(item)
        
        # Yeni kayıtları ekle
        for plate, date, time in plates:
            self.plates_tree.insert('', 0, values=(plate, date, time))
    
    def update_statistics(self, stats):
        """
        İstatistikleri güncelle
        
        Args:
            stats (dict): İstatistik bilgileri
        """
        text = f"Toplam Kayıt: {stats.get('toplam_kayit', 0)}\n"
        text += f"Bugünkü Kayıt: {stats.get('bugunku_kayit', 0)}\n"
        text += f"Benzersiz Plaka: {stats.get('benzersiz_plaka', 0)}"
        
        self.stats_text.config(text=text)
    
    def run(self):
        """
        GUI'yi başlat
        """
        self.root.mainloop()
    
    def destroy(self):
        """
        Pencereyi kapat
        """
        self.root.destroy()


