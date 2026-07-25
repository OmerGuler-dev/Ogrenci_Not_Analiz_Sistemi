# Ogrenci_Not_Analiz_Sistemi

Bu proje, katıldığım Makine Öğrenmesi Bootcamp'i için hazırladığım temel bir veri analizi ödevidir. 

Projenin amacı, dışarıdan bir CSV dosyasını okuyarak veriler üzerinde temel istatistiksel hesaplamalar yapmak ve bunları görselleştirmektir. Kodların daha düzenli olması için Nesne Yönelimli Programlama (OOP) mantığı kullanılarak tüm işlemler tek bir sınıf (class) içinde toplanmıştır.

## Neler Yapıyor?
* `ogrenci_notlari.csv` dosyasındaki verileri okur ve hatalara karşı kontrol eder (boş dosya, yanlış veri tipi vb.).
* NumPy ile sınıfın ortalamasını, en yüksek/en düşük notlarını ve standart sapmasını hesaplar.
* Pandas ile verileri belirli şartlara göre (örneğin 80 üstü alanlar, bilgisayar mühendisleri) filtreler.
* Matplotlib ile öğrencilerin not dağılımını gösteren basit bir sütun grafiği çizer.

## Kullanılan Kütüphaneler
* Python 3
* NumPy
* Pandas
* Matplotlib