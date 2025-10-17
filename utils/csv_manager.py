"""
CSV Kayıt Yöneticisi Modülü
---------------------------
Bu modül, okunan plaka verilerini CSV dosyasına kaydeder.
Her okul/kurum için ayrı dosya oluşturur ve yönetir.
"""

import pandas as pd
import os
from datetime import datetime


class CSVManager:
    """
    CSV dosya yönetim sınıfı
    
    Özellikler:
    - Tarih-saat damgalı kayıt
    - Okul/kurum bazlı ayrı dosyalar
    - Otomatik dosya oluşturma
    - Tekrarlı kayıtları engelleme (opsiyonel)
    - Kayıtları okuma ve görüntüleme
    """
    
    def __init__(self, data_folder='data', school_name='genel'):
        """
        CSVManager başlatıcı
        
        Args:
            data_folder (str): Veri klasörü yolu
            school_name (str): Okul/kurum adı
        """
        self.data_folder = data_folder
        self.school_name = school_name
        self.csv_file = os.path.join(data_folder, f"{school_name}.csv")
        
        # Veri klasörünü oluştur
        if not os.path.exists(data_folder):
            os.makedirs(data_folder)
            print(f"✓ Veri klasörü oluşturuldu: {data_folder}")
        
        # CSV dosyasını başlat
        self._initialize_csv()
    
    def _initialize_csv(self):
        """
        CSV dosyasını başlat (yoksa oluştur)
        """
        if not os.path.exists(self.csv_file):
            # Yeni CSV dosyası oluştur
            df = pd.DataFrame(columns=['Tarih', 'Saat', 'Plaka', 'Güven Skoru'])
            df.to_csv(self.csv_file, index=False, encoding='utf-8-sig')
            print(f"✓ CSV dosyası oluşturuldu: {self.csv_file}")
        else:
            print(f"✓ Mevcut CSV dosyası kullanılıyor: {self.csv_file}")
    
    def save_plate(self, plate_text, confidence=1.0, prevent_duplicate=True, 
                   duplicate_timeout=60):
        """
        Plaka kaydını CSV'ye kaydet
        
        Args:
            plate_text (str): Plaka metni
            confidence (float): Güven skoru (0-1 arası)
            prevent_duplicate (bool): Tekrar kaydetmeyi engelle
            duplicate_timeout (int): Tekrar kayıt süresi (saniye)
            
        Returns:
            bool: Kayıt başarılı ise True
        """
        if not plate_text:
            return False
        
        # Şu anki tarih ve saat
        now = datetime.now()
        date_str = now.strftime('%Y-%m-%d')
        time_str = now.strftime('%H:%M:%S')
        
        # Tekrarlı kayıt kontrolü
        if prevent_duplicate:
            if self._is_duplicate(plate_text, duplicate_timeout):
                print(f"⚠ Tekrarlı kayıt engellendi: {plate_text}")
                return False
        
        try:
            # Mevcut veriyi oku
            df = pd.read_csv(self.csv_file, encoding='utf-8-sig')
            
            # Yeni kayıt ekle
            new_record = pd.DataFrame([{
                'Tarih': date_str,
                'Saat': time_str,
                'Plaka': plate_text,
                'Güven Skoru': f"{confidence:.2f}"
            }])
            
            df = pd.concat([df, new_record], ignore_index=True)
            
            # CSV'ye kaydet
            df.to_csv(self.csv_file, index=False, encoding='utf-8-sig')
            
            print(f"✓ Plaka kaydedildi: {plate_text} ({date_str} {time_str})")
            return True
            
        except Exception as e:
            print(f"✗ Kayıt hatası: {e}")
            return False
    
    def _is_duplicate(self, plate_text, timeout=60):
        """
        Son X saniye içinde aynı plaka kaydedilmiş mi kontrol et
        
        Args:
            plate_text (str): Plaka metni
            timeout (int): Süre (saniye)
            
        Returns:
            bool: Tekrarlı ise True
        """
        try:
            df = pd.read_csv(self.csv_file, encoding='utf-8-sig')
            
            if df.empty:
                return False
            
            # Son kaydı al
            last_records = df[df['Plaka'] == plate_text]
            
            if last_records.empty:
                return False
            
            # Son kaydın tarih-saatini al
            last_record = last_records.iloc[-1]
            last_datetime_str = f"{last_record['Tarih']} {last_record['Saat']}"
            last_datetime = datetime.strptime(last_datetime_str, '%Y-%m-%d %H:%M:%S')
            
            # Şu anki zamanla karşılaştır
            now = datetime.now()
            time_diff = (now - last_datetime).total_seconds()
            
            return time_diff < timeout
            
        except Exception as e:
            print(f"✗ Tekrar kontrol hatası: {e}")
            return False
    
    def get_records(self, limit=None, date_filter=None):
        """
        Kayıtları oku
        
        Args:
            limit (int): Döndürülecek maksimum kayıt sayısı (None = hepsi)
            date_filter (str): Tarih filtresi (YYYY-MM-DD formatında)
            
        Returns:
            pandas.DataFrame: Kayıtlar
        """
        try:
            df = pd.read_csv(self.csv_file, encoding='utf-8-sig')
            
            # Tarih filtresi
            if date_filter:
                df = df[df['Tarih'] == date_filter]
            
            # Limit uygula
            if limit and limit > 0:
                df = df.tail(limit)
            
            return df
            
        except Exception as e:
            print(f"✗ Kayıt okuma hatası: {e}")
            return pd.DataFrame(columns=['Tarih', 'Saat', 'Plaka', 'Güven Skoru'])
    
    def get_last_plates(self, count=10):
        """
        Son kaydedilen plakaları al
        
        Args:
            count (int): Plaka sayısı
            
        Returns:
            list: [(plaka, tarih, saat), ...]
        """
        try:
            df = self.get_records(limit=count)
            
            if df.empty:
                return []
            
            # Liste formatına çevir
            plates = []
            for _, row in df.iterrows():
                plates.append((row['Plaka'], row['Tarih'], row['Saat']))
            
            # Ters çevir (en son kaydedilen başta)
            return list(reversed(plates))
            
        except Exception as e:
            print(f"✗ Son plakalar okuma hatası: {e}")
            return []
    
    def get_statistics(self):
        """
        İstatistikleri al
        
        Returns:
            dict: İstatistik bilgileri
        """
        try:
            df = pd.read_csv(self.csv_file, encoding='utf-8-sig')
            
            if df.empty:
                return {
                    'toplam_kayit': 0,
                    'bugunku_kayit': 0,
                    'benzersiz_plaka': 0
                }
            
            today = datetime.now().strftime('%Y-%m-%d')
            today_records = df[df['Tarih'] == today]
            
            return {
                'toplam_kayit': len(df),
                'bugunku_kayit': len(today_records),
                'benzersiz_plaka': df['Plaka'].nunique()
            }
            
        except Exception as e:
            print(f"✗ İstatistik hatası: {e}")
            return {
                'toplam_kayit': 0,
                'bugunku_kayit': 0,
                'benzersiz_plaka': 0
            }
    
    def update_record(self, index, new_plate):
        """
        Kaydı güncelle (elle düzeltme için)
        
        Args:
            index (int): Kayıt indeksi
            new_plate (str): Yeni plaka metni
            
        Returns:
            bool: Başarılı ise True
        """
        try:
            df = pd.read_csv(self.csv_file, encoding='utf-8-sig')
            
            if index >= len(df):
                return False
            
            df.at[index, 'Plaka'] = new_plate
            df.to_csv(self.csv_file, index=False, encoding='utf-8-sig')
            
            print(f"✓ Kayıt güncellendi: {new_plate}")
            return True
            
        except Exception as e:
            print(f"✗ Güncelleme hatası: {e}")
            return False


