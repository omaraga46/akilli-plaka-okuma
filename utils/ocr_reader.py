"""
OCR Okuyucu Modülü
------------------
Bu modül, EasyOCR kullanarak plaka görüntülerinden metin okur.
Türkçe karakterleri destekler ve plaka formatını doğrular.
"""

import easyocr
import re
import cv2
import numpy as np


class OCRReader:
    """
    Plaka metni okuma sınıfı
    
    Özellikler:
    - EasyOCR ile Türkçe karakter desteği
    - Görüntü ön işleme (gri tonlama, keskinleştirme)
    - Türk plaka formatı doğrulama
    - Hatalı karakterleri düzeltme
    """
    
    def __init__(self, languages=['tr', 'en'], gpu=False):
        """
        OCRReader başlatıcı
        
        Args:
            languages (list): Desteklenen diller
            gpu (bool): GPU kullanımı (False = CPU, düşük donanım için)
        """
        print("⏳ EasyOCR başlatılıyor (ilk seferde modeller indirilecek)...")
        
        try:
            self.reader = easyocr.Reader(languages, gpu=gpu, verbose=False)
            print("✓ EasyOCR başarıyla başlatıldı")
        except Exception as e:
            print(f"✗ EasyOCR başlatma hatası: {e}")
            self.reader = None
    
    def preprocess_plate(self, plate_img):
        """
        Plaka görüntüsünü OCR için ön işle
        
        Args:
            plate_img: Plaka görüntüsü (numpy array)
            
        Returns:
            numpy.ndarray: İşlenmiş görüntü
        """
        if plate_img is None or plate_img.size == 0:
            return None
        
        # Gri tonlamaya çevir
        if len(plate_img.shape) == 3:
            gray = cv2.cvtColor(plate_img, cv2.COLOR_BGR2GRAY)
        else:
            gray = plate_img
        
        # Boyutu büyüt (OCR daha iyi çalışır)
        scale_factor = 2
        height, width = gray.shape
        resized = cv2.resize(gray, (width * scale_factor, height * scale_factor),
                            interpolation=cv2.INTER_CUBIC)
        
        # Kontrast artırma (CLAHE)
        clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
        enhanced = clahe.apply(resized)
        
        # Gürültü azaltma
        denoised = cv2.bilateralFilter(enhanced, 9, 75, 75)
        
        # Keskinleştirme
        kernel = np.array([[-1, -1, -1],
                          [-1,  9, -1],
                          [-1, -1, -1]])
        sharpened = cv2.filter2D(denoised, -1, kernel)
        
        # Eşikleme (adaptive threshold)
        thresh = cv2.adaptiveThreshold(sharpened, 255,
                                       cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                       cv2.THRESH_BINARY, 11, 2)
        
        return thresh
    
    def read_plate(self, plate_img):
        """
        Plaka görüntüsünden metin oku
        
        Args:
            plate_img: Plaka görüntüsü
            
        Returns:
            str: Okunan plaka metni (temizlenmiş) veya None
        """
        if self.reader is None:
            return None
        
        # Görüntüyü ön işle
        processed = self.preprocess_plate(plate_img)
        
        if processed is None:
            return None
        
        try:
            # OCR ile metin oku
            results = self.reader.readtext(processed, detail=1, paragraph=False)
            
            if not results:
                return None
            
            # En yüksek güven skoruna sahip metni al
            best_text = ""
            best_confidence = 0
            
            for (bbox, text, conf) in results:
                if conf > best_confidence:
                    best_confidence = conf
                    best_text = text
            
            # Minimum güven eşiği
            if best_confidence < 0.3:
                return None
            
            # Metni temizle ve formatla
            cleaned_text = self.clean_plate_text(best_text)
            
            # Türk plaka formatını doğrula
            if self.validate_turkish_plate(cleaned_text):
                return cleaned_text
            
            return None
            
        except Exception as e:
            print(f"✗ OCR okuma hatası: {e}")
            return None
    
    def clean_plate_text(self, text):
        """
        Plaka metnini temizle ve formatla
        
        Args:
            text (str): Ham plaka metni
            
        Returns:
            str: Temizlenmiş plaka metni
        """
        if not text:
            return ""
        
        # Büyük harfe çevir
        text = text.upper()
        
        # Boşlukları ve özel karakterleri temizle
        text = re.sub(r'[^A-Z0-9]', '', text)
        
        # Yaygın hataları düzelt
        replacements = {
            'O': '0',  # Harf O -> rakam 0
            'I': '1',  # Harf I -> rakam 1
            'S': '5',  # Harf S -> rakam 5 (bazı durumlarda)
            'B': '8',  # Harf B -> rakam 8 (bazı durumlarda)
        }
        
        # Türk plaka formatı: 34 ABC 1234 (iki rakam, 1-3 harf, 2-4 rakam)
        # İlk iki karakter rakam olmalı
        result = ""
        for i, char in enumerate(text):
            if i < 2:  # İlk iki karakter rakam
                if char.isalpha() and char in replacements:
                    result += replacements[char]
                else:
                    result += char
            elif i < 5:  # Sonraki 1-3 karakter harf
                if char.isdigit():
                    # Rakamları harfe çevirme (gerekirse)
                    result += char
                else:
                    result += char
            else:  # Sonraki karakterler rakam
                if char.isalpha() and char in replacements:
                    result += replacements[char]
                else:
                    result += char
        
        return result
    
    def validate_turkish_plate(self, plate_text):
        """
        Türk plaka formatını doğrula
        
        Geçerli formatlar:
        - 34 ABC 1234
        - 34 AB 1234
        - 34 A 1234
        - 06 AAA 06
        
        Args:
            plate_text (str): Plaka metni
            
        Returns:
            bool: Geçerli ise True
        """
        if not plate_text or len(plate_text) < 5:
            return False
        
        # Türk plaka formatı regex'i
        # 2 rakam + 1-3 harf + 2-4 rakam
        pattern = r'^[0-9]{2}[A-Z]{1,3}[0-9]{2,4}$'
        
        return bool(re.match(pattern, plate_text))
    
    def format_plate_display(self, plate_text):
        """
        Plakayı görüntüleme formatına çevir
        
        Args:
            plate_text (str): 34ABC1234
            
        Returns:
            str: 34 ABC 1234
        """
        if not plate_text or len(plate_text) < 5:
            return plate_text
        
        # İlk iki rakam
        city_code = plate_text[:2]
        
        # Harfleri bul
        letters = ""
        numbers = ""
        for char in plate_text[2:]:
            if char.isalpha() and not numbers:
                letters += char
            else:
                numbers += char
        
        # Formatla
        return f"{city_code} {letters} {numbers}"


