# Obilet Otobüs Sefer Uygulaması

Bu proje, Obilet API üzerinden otobüs seferlerini çekmek için hazırlanmış basit bir Python uygulamasıdır.

Uygulama şunları yapar:
- Kalkış ve varış noktasına göre seferleri getirir.
- Sefer verilerini temizler.
- Toplam sefer, minimum fiyat, maksimum fiyat ve ortalama fiyat bilgisini çıkarır.
- Seferleri tabloda gösterir.
- Grafik üretir.
- Excel ve CSV raporu oluşturur.

## Kullanılan Dosyalar

- `app.py`: Streamlit arayüzünü çalıştırır.
- `main.py`: Terminalden çalışır ve `reports` klasörüne Excel ve CSV oluşturur.
- `automation.py`: Tüm işlem adımlarını sırayla çalıştırır.
- `data_collector.py`: API'den veriyi çeker.
- `data_cleaner.py`: Veriyi tablo haline getirir.
- `analyzer.py`: Özet bilgileri üretir.
- `visualizer.py`: Grafikleri oluşturur.
- `excel_report.py`: Excel dosyasını oluşturur.

## Oluşan Dosyalar

`main.py` çalıştığında şu dosyalar oluşur:

- `reports/bus_report.xlsx`
- `reports/bus_report.csv`

## Çalışma Mantığı

Programın çalışma sırası şöyledir:

1. `data_collector.py` veriyi API'den çeker.
2. `data_cleaner.py` veriyi temizler.
3. `analyzer.py` özet bilgileri çıkarır.
4. `visualizer.py` grafikleri oluşturur.
5. `excel_report.py` Excel dosyasını oluşturur.
6. `main.py` veya `app.py` sonucu kullanıcıya gösterir.



Mac için streamlit çalıştırma komutu(spyder):
!{sys.executable} -m streamlit run /Users/mikbalaygun/Desktop/obilet/app.py

Macte streamlit çalıştırma komutu(terminal):
python3 -m streamlit run app.py

csv ve excel dosyalarını oluşturmak için:
python3 main.py