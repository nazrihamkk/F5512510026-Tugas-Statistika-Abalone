# Analisis Regresi Linear Berganda Umur Abalone

<pre>
Nama        : Nazril Ilham Kakame
NIM         : F5512510026
Kelas       : Teknik Informatika A
Mata Kuliah : Statistika dan Probabilitas
</pre>

---

## Deskripsi

Project ini membahas penerapan **Regresi Linear Berganda** untuk memprediksi umur abalone berdasarkan ukuran fisik, berat, dan jenis kelamin. Dataset yang digunakan adalah `abalone.csv`.

Umur abalone diperoleh dari jumlah cincin pada cangkang dengan rumus:

```text
Age = Rings + 1.5
```

Model regresi digunakan untuk melihat hubungan antara variabel-variabel pengukuran fisik abalone terhadap umur abalone.

---

## File Project

| File | Keterangan |
|---|---|
| `regresi_umur_abalone_f5512510026_nazril.py` | Program utama analisis regresi |
| `abalone.csv` | Dataset yang digunakan |
| `README.md` | Dokumentasi project |
| `requirements.txt` | Daftar library yang diperlukan |

---

## Dataset

Dataset terdiri dari beberapa kolom berikut:

| Kolom | Keterangan |
|---|---|
| `Sex` | Jenis abalone: M, F, atau I |
| `Length` | Panjang abalone |
| `Diameter` | Diameter abalone |
| `Height` | Tinggi abalone |
| `Whole weight` | Berat seluruh abalone |
| `Shucked weight` | Berat daging abalone |
| `Viscera weight` | Berat organ dalam abalone |
| `Shell weight` | Berat cangkang abalone |
| `Rings` | Jumlah cincin pada cangkang |

Kolom `Rings` digunakan untuk membentuk target `Age`.

---

## Variabel Penelitian

### Variabel Bebas

```text
Length
Diameter
Height
Whole weight
Shucked weight
Viscera weight
Shell weight
Sex_I
Sex_M
```

Kolom `Sex` diubah menjadi variabel numerik menggunakan one-hot encoding sederhana:

```text
Sex_I = 1 jika Sex bernilai I, selain itu 0
Sex_M = 1 jika Sex bernilai M, selain itu 0
```

Kategori `F` digunakan sebagai kategori pembanding.

### Variabel Target

```text
Age
```

dengan rumus:

```text
Age = Rings + 1.5
```

---

## Metode

Metode yang digunakan adalah **Regresi Linear Berganda**.

Bentuk umum persamaan regresi:

```text
Age = b0 + b1X1 + b2X2 + b3X3 + ... + bnXn
```

Keterangan:

| Simbol | Keterangan |
|---|---|
| `Age` | Umur abalone yang diprediksi |
| `b0` | Konstanta regresi |
| `b1 ... bn` | Koefisien regresi |
| `X1 ... Xn` | Variabel bebas |

Perhitungan koefisien regresi dilakukan dengan metode **least squares**.

---

## Library

Project ini menggunakan library:

```text
numpy
matplotlib
```

---

## Cara Menjalankan Program

### 1. Buka Folder di VS Code

Buka folder project melalui menu:

```text
File > Open Folder
```

Pilih folder yang berisi file `regresi_umur_abalone_f5512510026_nazril.py` dan `abalone.csv`.

### 2. Install Library

Jalankan salah satu perintah berikut di terminal VS Code:

```bash
pip install -r requirements.txt
```

Jika perintah tersebut tidak berjalan, gunakan:

```bash
python -m pip install -r requirements.txt
```

atau:

```bash
py -m pip install -r requirements.txt
```

### 3. Jalankan Program

```bash
python regresi_umur_abalone_f5512510026_nazril.py
```

Jika perintah `python` tidak dikenali, gunakan:

```bash
py regresi_umur_abalone_f5512510026_nazril.py
```

---

## File Output

Setelah program dijalankan, beberapa file akan dibuat otomatis:

| File | Keterangan |
|---|---|
| `grafik_korelasi.png` | Heatmap korelasi antar variabel |
| `grafik_prediksi.png` | Grafik perbandingan nilai Age aktual dan Age prediksi |
| `hasil_prediksi.csv` | Tabel hasil prediksi dan error |
| `ringkasan_hasil.txt` | Ringkasan koefisien regresi dan evaluasi model |

---

## Evaluasi Model

Model dievaluasi menggunakan empat metrik:

| Metrik | Keterangan |
|---|---|
| MAE | Rata-rata nilai kesalahan absolut |
| MSE | Rata-rata kuadrat kesalahan |
| RMSE | Akar dari MSE |
| R2 Score | Ukuran kemampuan model menjelaskan variasi data |

Semakin kecil nilai MAE, MSE, dan RMSE, maka nilai kesalahan model semakin kecil. Semakin besar nilai R2 Score, maka kemampuan model menjelaskan variasi data semakin baik.

---

## Hasil Utama

Hasil evaluasi model:

```text
MAE      : 1.594751
MSE      : 4.897028
RMSE     : 2.212923
R2 Score : 0.547751
```

Nilai tersebut menunjukkan bahwa model Regresi Linear Berganda mampu memberikan prediksi umur abalone dengan tingkat kesalahan yang masih dapat dianalisis berdasarkan variabel fisik dan berat yang tersedia.

---

## Kesimpulan

Berdasarkan hasil analisis, Regresi Linear Berganda dapat digunakan untuk memprediksi umur abalone berdasarkan ukuran fisik, berat, dan jenis kelamin. Model menggunakan sembilan variabel bebas dan satu variabel target, yaitu `Age`. Hasil program menampilkan koefisien regresi, evaluasi model, grafik korelasi, grafik prediksi, serta tabel hasil prediksi.
