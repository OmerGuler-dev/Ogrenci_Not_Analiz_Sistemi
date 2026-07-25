"""
Ogrenci Not Analiz Projesi

Plan = 
    csv dosyasindan verileri okuyacağiz
    temel istatistiksel hesaplamalar
    filtreleme
    öğrenci notu görselleştirme
    oop ile yapiyi class üzerinde toplama
    hata yönetimi

Veri Seti : 
    -isim , yas , bolum , not
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

class Ogrenci_Not_Analiz_Sistemi():
    """
    Öğrenci not verilerini okuyan , analiz eden , filtreleyen ve görselleştiren bir sistem

    Attributes :
        dosya_yolu(str) : okunacak csv dosyasının yolu
        df(pd.dataframe) : okunan veri seti
    """

    def __init__(self,dosya_yolu):
        self.dosya_yolu = dosya_yolu
        self.df = None

    def veriyi_oku(self):

        """
        csv dosyasini okur ve df içine yükler
        """
        try:
            self.df = pd.read_csv(self.dosya_yolu)

            if self.df.empty:
                raise ValueError("Csv dosyası boştur")

            #gerekli sütunlar
        
            gerekli_sutunlar = {"isim","yas","bolum","not"}

            #dosyada gerekli sütunlar var mı kontrol 
            if not gerekli_sutunlar.issubset(self.df.columns):
                raise ValueError(f"csv dosyasinda gerekli sütunlar eksiktir , gerekli sütunlar = \n {gerekli_sutunlar}")

            self.df["not"] = pd.to_numeric(self.df["not"], errors = "raise")#notu nümerike çevirdik

            print("Veri başariyla okundu")
            print(self.df)
        except FileNotFoundError:
            print(f"hata : {self.dosya_yolu} bulunamadi")
        except pd.errors.EmptyDataError:
            print("csv dosyasi boş")
        except ValueError as error:
            print(f"hata : {error}")
        except Exception as e:
            print(f"Beklenmeyen hata : {e}")
            

    def numpy_ile_hesaplama(self):
        """
        hesaplanan değerler : ortalama , en yüksek not , en düşük not ve std
        """
        try:
            if self.df is None:
                raise ValueError("Önce veriyi yükleyin")

            #not sütununu numpy dizisine çevir
            notlar = self.df["not"].to_numpy() #self.df pandas serisi olduğundan bunu numpy a çevirmeliyiz

            #numpy ile temel istatistikleri hesapla
            print("-" * 50)
            print(f"Ortalama = {np.mean(notlar)}")
            print(f"en yüksek not = {np.max(notlar)}")
            print(f"en düşük not = {np.min(notlar)}")
            print(f"Standart sapma = {np.std(notlar)}")
            print("-" * 50)


        except ValueError as hata:
            print(f"hata = {hata}")
        except Exception as e:
            print(f"Beklenmeyen bir hata oluştu {e}")


    def pandas_ile_filtreleme(self):
        """
        Filtrelemeler : Notu 80 den büyük olanlar , bölümü Bilgisayar Mühendisliği olanlar , yaşi 22 den büyük olanlar
        """
        try:
            if self.df is None:
                raise ValueError("Önce veri okunmali")
            
            print("PANDAS İLE FİLTRELEME SONUÇLARI")
            print(" ")    
            yuksek_notlular = self.df[self.df["not"] > 80]
            print(f"Notu 80 den yüksek olanlar = \n{yuksek_notlular}")
            print("-" * 50)

            bilgisayar_muhendisleri = self.df[self.df["bolum"] ==  "Bilgisayar Mühendisliği"]
            print(f"Bilgisayar mühendisleri = \n{bilgisayar_muhendisleri}")
            print("-" * 50)
            buyukler = self.df[self.df["yas"] > 22]
            print(f"Yaşi 22 den büyük olanlar = \n{buyukler}")
        except ValueError as hata:
            print(f"hata = {hata}")
        except Exception as e:
            print(f"Beklenmedik hata {e}")


    def gorsellestirme(self):
        """
        Ogrenci notlarini sütun grafiğiyle gösterme
        """
        try:
            if self.df is None:
                raise ValueError("Veri Yüklü Değil")

            #grafik boyutu ayarlama
            plt.figure(figsize=(10,5))

            plt.bar(self.df["isim"] , self.df["not"])#isimleri x eksenine , notları y eksenine yazar
            plt.title("Öğrenci Not Grafiği")
            plt.xlabel("Öğrenci İsimleri")
            plt.ylabel("Notlar")

            plt.tight_layout()#daha güzel görünmesi için
            plt.show()
        except Exception as e:
            print(f"Hata {e}")


    def tum_analizi_calistir(self):
        self.veriyi_oku()
        if self.df is None:
            print("Analiz Durduruldu")
            return
        
        self.numpy_ile_hesaplama() 
        self.pandas_ile_filtreleme()
        self.gorsellestirme()

#program başlangıcı
if __name__ == "__main__":

    dosya_yolu = "ogrenci_notlari.csv"
    sistem = Ogrenci_Not_Analiz_Sistemi(dosya_yolu)
    sistem.tum_analizi_calistir()


