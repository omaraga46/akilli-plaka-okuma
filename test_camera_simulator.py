"""
Test Kamera Simülatörü
---------------------
Gerçek bir IP kamerası olmadan uygulamayı test etmek için kullanılır.
Sahte plaka görüntüleri oluşturur ve RTSP benzeri bir akış simüle eder.
"""

import cv2
import numpy as np
from datetime import datetime
import random
import time


class CameraSimulator:
    """
    Test amaçlı kamera simülatörü
    
    Özellikler:
    - Sahte araç plakası görüntüleri oluşturur
    - Farklı plaka formatları
    - Rastgele arka plan
    - Gerçekçi görüntü efektleri
    """
    
    def __init__(self, width=640, height=480):
        """
        Simülatör başlatıcı
        
        Args:
            width (int): Görüntü genişliği
            height (int): Görüntü yüksekliği
        """
        self.width = width
        self.height = height
        self.frame_count = 0
        
        # Örnek plakalar
        self.sample_plates = [
            "34ABC1234",
            "06XYZ5678",
            "35DEF9012",
            "16GHI3456",
            "41JKL7890",
            "01MNO2468",
            "07PQR1357",
            "42STU9753",
            "26VWX8642",
            "27YZA1029"
        ]
        
        self.current_plate_index = 0
        self.frames_per_plate = 90  # Her plaka 90 frame (yaklaşık 3 saniye)
    
    def generate_frame(self):
        """
        Sahte bir video frame'i oluştur
        
        Returns:
            numpy.ndarray: OpenCV görüntüsü
        """
        # Arka plan oluştur (yol görünümü)
        frame = self._create_background()
        
        # Plaka değiştirme zamanı mı?
        if self.frame_count % self.frames_per_plate == 0:
            self.current_plate_index = (self.current_plate_index + 1) % len(self.sample_plates)
        
        # Plakayı ekle
        plate_text = self.sample_plates[self.current_plate_index]
        frame = self._add_plate_to_frame(frame, plate_text)
        
        # Bilgi metni ekle
        self._add_info_text(frame)
        
        self.frame_count += 1
        
        return frame
    
    def _create_background(self):
        """
        Arka plan görüntüsü oluştur
        
        Returns:
            numpy.ndarray: Arka plan görüntüsü
        """
        # Gri tonlarda yol görünümü
        bg = np.random.randint(40, 60, (self.height, self.width, 3), dtype=np.uint8)
        
        # Yol çizgileri ekle
        cv2.line(bg, (0, self.height // 2), (self.width, self.height // 2), 
                (255, 255, 255), 2)
        
        # Gürültü ekle (gerçekçilik için)
        noise = np.random.randint(-10, 10, (self.height, self.width, 3), dtype=np.int16)
        bg = np.clip(bg.astype(np.int16) + noise, 0, 255).astype(np.uint8)
        
        return bg
    
    def _add_plate_to_frame(self, frame, plate_text):
        """
        Frame'e plaka ekle
        
        Args:
            frame: Ana görüntü
            plate_text (str): Plaka metni
            
        Returns:
            numpy.ndarray: Plaka eklenmiş görüntü
        """
        # Plaka boyutları (Türk plakası oranı: 520x110 mm, yaklaşık 4.7:1)
        plate_width = 250
        plate_height = 60
        
        # Plaka konumu (merkez-alt)
        x = (self.width - plate_width) // 2
        y = self.height - plate_height - 100
        
        # Beyaz plaka arka planı
        plate_img = np.ones((plate_height, plate_width, 3), dtype=np.uint8) * 255
        
        # Mavi bant (sol taraf)
        cv2.rectangle(plate_img, (0, 0), (30, plate_height), (178, 34, 34), -1)  # TR bayrağı kırmızısı
        
        # TR yazısı ve AB yıldızları (basitleştirilmiş)
        cv2.putText(plate_img, "TR", (5, plate_height - 15),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)
        
        # Plaka metnini formatla: 34 ABC 1234
        if len(plate_text) >= 5:
            city_code = plate_text[:2]
            letters = ""
            numbers = ""
            for char in plate_text[2:]:
                if char.isalpha() and not numbers:
                    letters += char
                else:
                    numbers += char
            
            formatted = f"{city_code} {letters} {numbers}"
        else:
            formatted = plate_text
        
        # Plaka metnini yaz (siyah, kalın)
        font_scale = 1.2
        thickness = 3
        text_size = cv2.getTextSize(formatted, cv2.FONT_HERSHEY_SIMPLEX, 
                                    font_scale, thickness)[0]
        
        text_x = (plate_width - text_size[0]) // 2 + 15
        text_y = (plate_height + text_size[1]) // 2
        
        cv2.putText(plate_img, formatted, (text_x, text_y),
                   cv2.FONT_HERSHEY_SIMPLEX, font_scale, (0, 0, 0), thickness)
        
        # Plaka çerçevesi (siyah)
        cv2.rectangle(plate_img, (0, 0), (plate_width - 1, plate_height - 1), 
                     (0, 0, 0), 2)
        
        # Plakanın etrafına araç gövdesi ekle
        vehicle_margin = 30
        vehicle_x1 = x - vehicle_margin
        vehicle_y1 = y - vehicle_margin
        vehicle_x2 = x + plate_width + vehicle_margin
        vehicle_y2 = y + plate_height + vehicle_margin
        
        # Araç rengi (rastgele)
        colors = [(100, 100, 100), (50, 50, 150), (50, 150, 50), (150, 50, 50)]
        vehicle_color = random.choice(colors)
        
        cv2.rectangle(frame, (vehicle_x1, vehicle_y1), (vehicle_x2, vehicle_y2),
                     vehicle_color, -1)
        
        # Plakayı frame'e yerleştir
        frame[y:y + plate_height, x:x + plate_width] = plate_img
        
        # Hafif bulanıklık ekle (gerçekçilik için)
        frame = cv2.GaussianBlur(frame, (3, 3), 0)
        
        return frame
    
    def _add_info_text(self, frame):
        """
        Bilgi metni ekle (TEST MODU)
        
        Args:
            frame: Görüntü
        """
        # Test modu yazısı
        cv2.putText(frame, "TEST MODU - SIMULASYON", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        
        # Tarih-saat
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cv2.putText(frame, now, (10, self.height - 10),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        # Frame sayısı
        cv2.putText(frame, f"Frame: {self.frame_count}", (self.width - 150, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    
    def get_frame(self):
        """
        Bir frame al (video capture benzeri)
        
        Returns:
            tuple: (success, frame)
        """
        frame = self.generate_frame()
        return True, frame
    
    def release(self):
        """
        Simülatörü kapat (uyumluluk için)
        """
        pass
    
    def isOpened(self):
        """
        Simülatör açık mı? (her zaman True)
        
        Returns:
            bool: True
        """
        return True


def test_simulator():
    """
    Simülatörü test et
    """
    print("🎬 Test Kamera Simülatörü")
    print("-" * 40)
    print("Simüle edilmiş plaka görüntüleri oluşturuluyor...")
    print("Çıkmak için 'q' tuşuna basın")
    print()
    
    simulator = CameraSimulator()
    
    while True:
        ret, frame = simulator.get_frame()
        
        if not ret:
            break
        
        cv2.imshow("Test Kamera Simülatörü", frame)
        
        # 'q' tuşuna basılırsa çık
        if cv2.waitKey(30) & 0xFF == ord('q'):
            break
        
        # Gerçek kamera hızını simüle et (30 FPS)
        time.sleep(0.033)
    
    cv2.destroyAllWindows()
    print("\n✓ Test tamamlandı")


if __name__ == "__main__":
    test_simulator()


