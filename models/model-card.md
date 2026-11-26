
# Model Card

## 1. Informasi Model

Nama Model: Random Forest Regressor

Jenis Permasalahan: Time Series Forecasting (Regresi)

Tujuan:
Memprediksi suhu (temperature) satu jam ke depan berdasarkan
data cuaca per jam di wilayah Balige.

Target Prediksi: target_temperature_next_1h

## 2. Dataset

Dataset yang digunakan adalah temperatur_balige.csv.

Data memiliki urutan waktu per jam. Pembagian data dilakukan
secara kronologis agar urutan waktu tetap terjaga dan tidak
terjadi kebocoran data dari masa depan ke masa lalu.

## 3. Metode dan Pemilihan Model

Model yang digunakan adalah Random Forest Regressor.

Proses pemilihan model dilakukan dengan membandingkan model
sebelum dan sesudah hyperparameter tuning.

Hasil perbandingan pada data validasi:

- Sebelum tuning:
  - MAE: 0.4244
  - RMSE: 0.6663
  - R²: 0.9279

- Setelah tuning:
  - MAE: 0.4294
  - RMSE: 0.6701
  - R²: 0.9271

Model sebelum tuning dipilih sebagai model akhir karena
memberikan hasil validasi yang sedikit lebih baik.

## 4. Konfigurasi Model Akhir

Model akhir menggunakan Random Forest Regressor dengan
konfigurasi:

- n_estimators: 200
- max_depth: 15
- min_samples_leaf: 2

Catatan: konfigurasi tersebut merupakan hasil terbaik dari
proses tuning yang dilakukan. Model akhir yang dipilih tetap
menggunakan model sebelum tuning berdasarkan hasil validasi.

## 5. Hasil Evaluasi Model

Evaluasi akhir dilakukan menggunakan data test sebanyak
1.313 baris.

Hasil evaluasi:

- MAE: 0.4227 °C
- RMSE: 0.6431 °C
- R²: 0.9028

Nilai MAE menunjukkan bahwa rata-rata selisih absolut antara
hasil prediksi dan suhu sebenarnya sekitar 0.4227 °C.

Nilai R² sebesar 0.9028 menunjukkan bahwa model dapat
menjelaskan sekitar 90.28% variasi target pada data test.

## 6. Analisis Kesalahan Prediksi

Berdasarkan hasil prediksi pada data test:

- Rata-rata error: -0.1367 °C
- Rata-rata absolute error: 0.4227 °C
- Error absolut terbesar: 3.4918 °C
- Jumlah prediksi underestimation: 557
- Jumlah prediksi overestimation: 756

Rata-rata error yang bernilai negatif menunjukkan bahwa
model memiliki kecenderungan sedikit melebihkan prediksi
suhu dibandingkan nilai sebenarnya.

## 7. Keterbatasan Model

Model dikembangkan berdasarkan data temperatur Balige
yang tersedia. Oleh karena itu, kemampuan model dalam
memprediksi suhu di wilayah lain belum dapat dipastikan.

Model juga dapat menghasilkan kesalahan prediksi yang
lebih besar pada kondisi perubahan suhu tertentu.

## 8. Kesimpulan

Berdasarkan evaluasi pada data test, Random Forest Regressor
menghasilkan MAE sebesar 0.4227 °C, RMSE sebesar 0.6431 °C,
dan R² sebesar 0.9028.

Hasil tersebut menunjukkan bahwa model memiliki kinerja
yang cukup baik untuk memprediksi suhu satu jam ke depan
pada dataset yang digunakan.
