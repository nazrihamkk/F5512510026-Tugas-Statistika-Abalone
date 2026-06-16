"""
regresi_umur_abalone_f5512510026_nazril.py

Nama        : Nazril Ilham Kakame
NIM         : F5512510026
Kelas       : Teknik Informatika A
Mata Kuliah : Statistika dan Probabilitas

Judul:
Analisis Regresi Linear Berganda untuk Memprediksi Umur Abalone
"""

import csv
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt


DATA_FILE = "abalone.csv"
GRAFIK_KORELASI = "grafik_korelasi.png"
GRAFIK_PREDIKSI = "grafik_prediksi.png"
HASIL_PREDIKSI = "hasil_prediksi.csv"
RINGKASAN_HASIL = "ringkasan_hasil.txt"


def baca_dataset(nama_file):
    path = Path(nama_file)

    if not path.exists():
        raise FileNotFoundError(
            "File abalone.csv tidak ditemukan. Pastikan file dataset berada "
            "dalam folder yang sama dengan program."
        )

    with open(path, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        data = list(reader)

    if len(data) == 0:
        raise ValueError("Dataset kosong atau format CSV tidak sesuai.")

    return data


def validasi_dataset(data):
    kolom_wajib = [
        "Sex",
        "Length",
        "Diameter",
        "Height",
        "Whole weight",
        "Shucked weight",
        "Viscera weight",
        "Shell weight",
        "Rings",
    ]

    kolom_dataset = list(data[0].keys())
    kolom_hilang = []

    for kolom in kolom_wajib:
        if kolom not in kolom_dataset:
            kolom_hilang.append(kolom)

    if len(kolom_hilang) > 0:
        raise ValueError("Kolom yang tidak ditemukan: {}".format(kolom_hilang))


def siapkan_data_regresi(data):
    fitur_numerik = [
        "Length",
        "Diameter",
        "Height",
        "Whole weight",
        "Shucked weight",
        "Viscera weight",
        "Shell weight",
    ]

    nama_fitur = fitur_numerik + ["Sex_I", "Sex_M"]
    X = []
    y = []

    for row in data:
        baris = []

        for kolom in fitur_numerik:
            baris.append(float(row[kolom]))

        sex = row["Sex"].strip().upper()
        sex_i = 1.0 if sex == "I" else 0.0
        sex_m = 1.0 if sex == "M" else 0.0

        baris.append(sex_i)
        baris.append(sex_m)

        rings = float(row["Rings"])
        age = rings + 1.5

        X.append(baris)
        y.append(age)

    return np.array(X, dtype=float), np.array(y, dtype=float), nama_fitur


def bagi_data(X, y, rasio_testing=0.2, seed=42):
    np.random.seed(seed)
    jumlah_data = X.shape[0]
    indeks = np.arange(jumlah_data)
    np.random.shuffle(indeks)

    jumlah_testing = int(jumlah_data * rasio_testing)
    indeks_testing = indeks[:jumlah_testing]
    indeks_training = indeks[jumlah_testing:]

    X_train = X[indeks_training]
    X_test = X[indeks_testing]
    y_train = y[indeks_training]
    y_test = y[indeks_testing]

    return X_train, X_test, y_train, y_test


def tambah_konstanta(X):
    konstanta = np.ones((X.shape[0], 1))
    return np.hstack((konstanta, X))


def latih_model(X_train, y_train):
    X_train_const = tambah_konstanta(X_train)
    koefisien, residuals, rank, singular_values = np.linalg.lstsq(
        X_train_const, y_train, rcond=None
    )
    return koefisien


def hitung_prediksi(X, koefisien):
    X_const = tambah_konstanta(X)
    return X_const @ koefisien


def evaluasi_model(y_asli, y_prediksi):
    error = y_asli - y_prediksi
    mae = np.mean(np.abs(error))
    mse = np.mean(error ** 2)
    rmse = np.sqrt(mse)

    ss_res = np.sum(error ** 2)
    ss_tot = np.sum((y_asli - np.mean(y_asli)) ** 2)
    r2_score = 1 - (ss_res / ss_tot)

    return mae, mse, rmse, r2_score


def simpan_grafik_prediksi(y_test, y_prediksi):
    plt.figure(figsize=(8, 6))
    plt.scatter(y_test, y_prediksi, alpha=0.65, edgecolor="black")

    nilai_min = min(np.min(y_test), np.min(y_prediksi))
    nilai_max = max(np.max(y_test), np.max(y_prediksi))
    plt.plot([nilai_min, nilai_max], [nilai_min, nilai_max], color="red")

    plt.title("Perbandingan Age Aktual dan Age Prediksi")
    plt.xlabel("Age Aktual")
    plt.ylabel("Age Prediksi")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(GRAFIK_PREDIKSI, dpi=200)
    plt.close()


def simpan_grafik_korelasi(X, y, nama_fitur):
    data_korelasi = np.column_stack((X, y))
    nama_kolom = nama_fitur + ["Age"]
    matriks_korelasi = np.corrcoef(data_korelasi, rowvar=False)

    plt.figure(figsize=(11, 9))
    plt.imshow(matriks_korelasi, cmap="Blues", vmin=-1, vmax=1)
    plt.colorbar(label="Nilai Korelasi")
    plt.xticks(range(len(nama_kolom)), nama_kolom, rotation=45, ha="right")
    plt.yticks(range(len(nama_kolom)), nama_kolom)

    for i in range(len(nama_kolom)):
        for j in range(len(nama_kolom)):
            plt.text(
                j,
                i,
                "{:.2f}".format(matriks_korelasi[i, j]),
                ha="center",
                va="center",
                fontsize=8,
            )

    plt.title("Heatmap Korelasi Variabel Abalone")
    plt.tight_layout()
    plt.savefig(GRAFIK_KORELASI, dpi=200)
    plt.close()


def simpan_hasil_prediksi(y_test, y_prediksi):
    with open(HASIL_PREDIKSI, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Age Aktual", "Age Prediksi", "Error"])

        for aktual, prediksi in zip(y_test, y_prediksi):
            writer.writerow([aktual, prediksi, aktual - prediksi])


def simpan_ringkasan(jumlah_data, jumlah_train, jumlah_test, nama_fitur,
                     koefisien, mae, mse, rmse, r2_score):
    with open(RINGKASAN_HASIL, mode="w", encoding="utf-8") as file:
        file.write("RINGKASAN HASIL REGRESI LINEAR BERGANDA\n")
        file.write("=======================================\n\n")
        file.write("Nama        : Nazril Ilham Kakame\n")
        file.write("NIM         : F5512510026\n")
        file.write("Kelas       : Teknik Informatika A\n")
        file.write("Mata Kuliah : Statistika dan Probabilitas\n\n")
        file.write("Jumlah data     : {}\n".format(jumlah_data))
        file.write("Data training   : {}\n".format(jumlah_train))
        file.write("Data testing    : {}\n\n".format(jumlah_test))

        file.write("Koefisien Regresi:\n")
        file.write("Konstanta : {:.6f}\n".format(koefisien[0]))
        for nama, nilai in zip(nama_fitur, koefisien[1:]):
            file.write("{} : {:.6f}\n".format(nama, nilai))

        file.write("\nEvaluasi Model:\n")
        file.write("MAE      : {:.6f}\n".format(mae))
        file.write("MSE      : {:.6f}\n".format(mse))
        file.write("RMSE     : {:.6f}\n".format(rmse))
        file.write("R2 Score : {:.6f}\n".format(r2_score))


print("=== REGRESI LINEAR BERGANDA UMUR ABALONE ===")

try:
    data = baca_dataset(DATA_FILE)
    validasi_dataset(data)

    X, y, nama_fitur = siapkan_data_regresi(data)
    X_train, X_test, y_train, y_test = bagi_data(X, y)

    koefisien = latih_model(X_train, y_train)
    y_prediksi = hitung_prediksi(X_test, koefisien)

    mae, mse, rmse, r2_score = evaluasi_model(y_test, y_prediksi)

    print("\nDataset berhasil dibaca.")
    print("Jumlah data     :", len(data))
    print("Data training   :", len(X_train))
    print("Data testing    :", len(X_test))

    print("\nVariabel bebas:")
    for fitur in nama_fitur:
        print("-", fitur)

    print("\nVariabel target: Age = Rings + 1.5")

    print("\n=== KOEFISIEN REGRESI ===")
    print("Konstanta : {:.6f}".format(koefisien[0]))
    for nama, nilai in zip(nama_fitur, koefisien[1:]):
        print("{} : {:.6f}".format(nama, nilai))

    print("\n=== EVALUASI MODEL ===")
    print("MAE      : {:.6f}".format(mae))
    print("MSE      : {:.6f}".format(mse))
    print("RMSE     : {:.6f}".format(rmse))
    print("R2 Score : {:.6f}".format(r2_score))

    print("\n=== 10 HASIL PREDIKSI PERTAMA ===")
    for i in range(10):
        print(
            "Data {:2d} | Aktual = {:8.4f} | Prediksi = {:8.4f} | Error = {:8.4f}".format(
                i + 1, y_test[i], y_prediksi[i], y_test[i] - y_prediksi[i]
            )
        )

    simpan_grafik_prediksi(y_test, y_prediksi)
    simpan_grafik_korelasi(X, y, nama_fitur)
    simpan_hasil_prediksi(y_test, y_prediksi)
    simpan_ringkasan(
        len(data),
        len(X_train),
        len(X_test),
        nama_fitur,
        koefisien,
        mae,
        mse,
        rmse,
        r2_score,
    )

    print("\nFile output berhasil dibuat:")
    print("1.", GRAFIK_KORELASI)
    print("2.", GRAFIK_PREDIKSI)
    print("3.", HASIL_PREDIKSI)
    print("4.", RINGKASAN_HASIL)

except Exception as error:
    print("\nTerjadi kesalahan:")
    print(error)
    print("\nPeriksa kembali nama file dataset, lokasi file, dan library yang digunakan.")
