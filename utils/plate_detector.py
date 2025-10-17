"""
Plaka Tespit Modülü
-------------------
Bu modül, YOLO modeli kullanarak görüntülerdeki araç plakalarını tespit eder.
YOLOv8 nano modeli kullanılarak düşük donanımlı sistemlerde bile hızlı çalışır.
"""

import cv2
import numpy as np
from ultralytics import YOLO
import os


class PlateDetector:
    """
    Araç plakalarını tespit eden sınıf
    
    Özellikler:
    - YOLOv8 nano modeli kullanır (hızlı ve hafif)
    - Güven skoru ile filtreleme
    - Tespit edilen plakaların koordinatlarını döndürür
    """
    
    def __init__(self, model_path='yolov8n.pt', confidence_threshold=0.25):
        """
        PlateDetector başlatıcı
        
        Args:
            model_path (str): YOLO model dosyasının yolu
            confidence_threshold (float): Minimum güven skoru (0-1 arası)
        """
        self.confidence_threshold = confidence_threshold
        
        # YOLO modelini yükle
        try:
            if os.path.exists(model_path):
                print(f"✓ Model yükleniyor: {model_path}")
                self.model = YOLO(model_path)
            else:
                print(f"⚠ Model bulunamadı. YOLOv8n indiriliyor...")
                self.model = YOLO('yolov8n.pt')  # Otomatik indirilir
                
            print("✓ YOLO modeli başarıyla yüklendi")
            
        except Exception as e:
            print(f"✗ Model yükleme hatası: {e}")
            self.model = None
    
    def detect_plates(self, frame):
        """
        Görüntüdeki plakaları tespit et
        
        Args:
            frame: OpenCV görüntü matrisi (numpy array)
            
        Returns:
            list: Tespit edilen plaka bölgeleri [(x1, y1, x2, y2, confidence), ...]
        """
        if self.model is None:
            return []
        
        plates = []
        
        try:
            # YOLO ile nesne tespiti yap
            # Sınıf 2 = araba, ama burada tüm araçları kontrol ediyoruz
            results = self.model(frame, verbose=False, conf=self.confidence_threshold)
            
            for result in results:
                boxes = result.boxes
                
                for box in boxes:
                    # Sadece araç sınıflarını filtrele (araba, kamyon, otobüs vb.)
                    # COCO dataset: 2=car, 3=motorcycle, 5=bus, 7=truck
                    class_id = int(box.cls[0])
                    
                    if class_id in [2, 3, 5, 7]:  # Araç sınıfları
                        # Koordinatları al
                        x1, y1, x2, y2 = map(int, box.xyxy[0])
                        confidence = float(box.conf[0])
                        
                        # Plaka bölgesini tahmin et (aracın alt kısmı)
                        # Türk plakaları genellikle aracın önünde/arkasında orta-alt bölgededir
                        height = y2 - y1
                        plate_y1 = y1 + int(height * 0.6)  # Alt %40'lık kısım
                        plate_y2 = y2
                        
                        # Genişliği biraz daralt (plakalar genelde ortada)
                        width = x2 - x1
                        margin = int(width * 0.2)
                        plate_x1 = x1 + margin
                        plate_x2 = x2 - margin
                        
                        plates.append((plate_x1, plate_y1, plate_x2, plate_y2, confidence))
            
        except Exception as e:
            print(f"✗ Tespit hatası: {e}")
        
        return plates
    
    def draw_detections(self, frame, plates):
        """
        Tespit edilen plakaları görüntü üzerine çiz
        
        Args:
            frame: OpenCV görüntü matrisi
            plates: Tespit edilen plaka listesi
            
        Returns:
            frame: Çizilmiş görüntü
        """
        for (x1, y1, x2, y2, conf) in plates:
            # Yeşil dikdörtgen çiz
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            
            # Güven skorunu yaz
            label = f"Plaka: {conf:.2f}"
            cv2.putText(frame, label, (x1, y1 - 10),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        
        return frame
    
    def extract_plate_region(self, frame, plate_coords):
        """
        Plaka bölgesini görüntüden kes
        
        Args:
            frame: OpenCV görüntü matrisi
            plate_coords: (x1, y1, x2, y2, confidence)
            
        Returns:
            numpy.ndarray: Kesilmiş plaka görüntüsü
        """
        x1, y1, x2, y2, _ = plate_coords
        
        # Koordinatları görüntü sınırları içinde tut
        height, width = frame.shape[:2]
        x1 = max(0, x1)
        y1 = max(0, y1)
        x2 = min(width, x2)
        y2 = min(height, y2)
        
        # Bölgeyi kes
        plate_img = frame[y1:y2, x1:x2]
        
        return plate_img


