KardioProfil – Heart Disease Prediction System
Final Project Machine Learning (UAS)
Aplikasi berbasis Web untuk memprediksi risiko penyakit jantung (Heart Disease) secara real-time menggunakan algoritma Logistic Regression.

 Deskripsi Proyek (Laporan Teknis)
Proyek ini bertujuan untuk membantu pengguna dalam melakukan screening awal risiko penyakit jantung berdasarkan data klinis pasien. Sistem dibangun menggunakan pendekatan End-to-End Machine Learning, mulai dari pengolahan dataset, pelatihan model, hingga deployment aplikasi web berbasis API menggunakan FastAPI.
Pengguna dapat memasukkan data kesehatan melalui antarmuka web, kemudian sistem akan menampilkan hasil prediksi berupa Presence (terindikasi penyakit jantung) atau Absence (tidak terindikasi) serta skor risiko dalam bentuk persentase.

1. Dataset & Fitur
Sumber Data:
Dataset Heart Disease Prediction (Heart_Disease_Prediction.csv)
Fitur Input (X):
age, sex, cp_type, bp, cholesterol, fbs, ekg, max_hr, exercise_angina, st_depression, slope_st, vessels_fluro, thallium.
Target Output (y):
Heart Disease
•	Presence → Terindikasi penyakit jantung
•	Absence → Tidak terindikasi penyakit jantung

2. Metodologi (Preprocessing)
Tahapan preprocessing dilakukan pada file train.py, meliputi:
Load Dataset:
Membaca file Heart_Disease_Prediction.csv menggunakan library pandas.
Label Encoding:
Mengubah label target Heart Disease dari bentuk teks (Presence / Absence) menjadi bentuk numerik menggunakan LabelEncoder.
Pemisahan Fitur dan Target:
•	X → Seluruh kolom fitur
•	y → Kolom Heart Disease
Data Splitting:
Membagi dataset menjadi:
•	80% Data Latih (Training)
•	20% Data Uji (Testing)

3. Algoritma & Model
Algoritma:
Logistic Regression
Alasan Pemilihan:
Algoritma Logistic Regression cocok untuk permasalahan klasifikasi biner, memiliki performa yang stabil, mudah diimplementasikan, serta mampu menghasilkan probabilitas prediksi yang dapat digunakan sebagai indikator tingkat risiko.
Output Model:
•	Prediksi kelas: Presence atau Absence
•	Probabilitas risiko dalam bentuk persentase (%)
Model yang telah dilatih disimpan dalam format file:
•	heart_disease_model.pkl
•	label_encoder.pkl

Identitas Mahasiswa
Nama: Ahmad Fajri
NIM: 2441009
Mata Kuliah: Machine Learning

 Catatan Penting (Dataset & Model)
Repository ini TIDAK MENYERTAKAN file dataset CSV dan file model (.pkl) secara default.
Agar aplikasi dapat berjalan dengan baik, pengguna wajib melakukan proses training terlebih dahulu sesuai panduan instalasi di bawah ini.

 Struktur Project
Berikut adalah penjelasan komponen teknis dalam repository:
train.py | (Otak AI) Script untuk membaca dataset, preprocessing, melatih model, dan menyimpan file model .pkl.
main.py | (Backend) Server API menggunakan FastAPI untuk memuat model dan melayani permintaan prediksi.
index.html | (Frontend) Tampilan web interaktif untuk input data dan menampilkan hasil prediksi.
requirements.txt | Daftar library Python yang dibutuhkan.

 Cara Menjalankan (Installation Guide)
1. Persiapan Data (Wajib)
•	Download repository ini.
•	Pastikan file dataset bernama:
•	Heart_Disease_Prediction.csv
berada satu folder dengan file train.py.


2. Install Library
Buka terminal di folder project, lalu jalankan:
pip install -r requirements.txt

3. Training Model
python train.py
Setelah proses selesai, akan terbentuk file model .pkl.

4. Jalankan Server
uvicorn main:app --reload

5. Buka Aplikasi
Buka browser (Chrome / Edge) dan akses:
file:///D:/linear-regression-web-app-main/index.html
Kemudian buka file index.html untuk menggunakan tampilan aplikasi.

