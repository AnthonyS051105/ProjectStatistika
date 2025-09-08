# LAPORAN HASIL PENELITIAN

## Informasi Penelitian

- **Topik**: Kaitan antara usia dengan berat dan tinggi badan
- **Dataset**: bmi.csv (741 observasi)
- **Metode**: Regresi Linear Sederhana dengan OLS
- **Software**: Python dengan library statsmodels
- **Tanggal Analisis**: 8 September 2025

## Statistik Deskriptif

| Variabel        | Count | Mean  | Std   | Min   | Q1    | Median | Q3    | Max    |
| --------------- | ----- | ----- | ----- | ----- | ----- | ------ | ----- | ------ |
| **Age** (tahun) | 741   | 31.62 | 11.66 | 15.00 | 22.00 | 29.00  | 40.00 | 61.00  |
| **Height** (m)  | 741   | 1.71  | 0.09  | 1.46  | 1.67  | 1.72   | 1.75  | 2.07   |
| **Weight** (kg) | 741   | 78.41 | 32.25 | 25.90 | 63.00 | 72.90  | 83.30 | 270.00 |

## Matriks Korelasi

|            | Age   | Height | Weight |
| ---------- | ----- | ------ | ------ |
| **Age**    | 1.000 | 0.023  | 0.110  |
| **Height** | 0.023 | 1.000  | 0.608  |
| **Weight** | 0.110 | 0.608  | 1.000  |

**Interpretasi Korelasi:**

- Age ↔ Weight: Korelasi positif lemah (r = 0.110)
- Age ↔ Height: Korelasi positif sangat lemah (r = 0.023)
- Height ↔ Weight: Korelasi positif kuat (r = 0.608)

## Hasil Analisis Regresi

### Model 1: Usia → Berat Badan

**Persamaan Regresi:**

```
Weight = 68.8218 + 0.3033 × Age
```

| Parameter          | Nilai   | Interpretasi                                      |
| ------------------ | ------- | ------------------------------------------------- |
| **Intercept (β₀)** | 68.8218 | Berat badan prediksi saat usia = 0                |
| **Slope (β₁)**     | 0.3033  | Setiap tambahan 1 tahun usia → berat naik 0.30 kg |
| **R²**             | 0.0120  | Model menjelaskan 1.20% variasi berat badan       |
| **Adjusted R²**    | 0.0107  | R² yang disesuaikan dengan jumlah variabel        |
| **Standard Error** | 32.0819 | Rata-rata deviasi prediksi dari nilai aktual      |

**Uji Hipotesis:**

- **H₀**: β₁ = 0 (Usia tidak berpengaruh terhadap berat badan)
- **H₁**: β₁ ≠ 0 (Usia berpengaruh terhadap berat badan)

| Statistik       | Nilai            |
| --------------- | ---------------- |
| **t-statistic** | 2.9978           |
| **p-value**     | 0.002811         |
| **95% CI**      | [0.1047, 0.5020] |
| **F-statistic** | 8.9866           |

**Keputusan**: Tolak H₀ (p-value = 0.002811 < α = 0.05)
**Kesimpulan**: **Usia berpengaruh signifikan terhadap berat badan** ✅

### Model 2: Usia → Tinggi Badan

**Persamaan Regresi:**

```
Height = 1.7040 + 0.000171 × Age
```

| Parameter          | Nilai    | Interpretasi                                          |
| ------------------ | -------- | ----------------------------------------------------- |
| **Intercept (β₀)** | 1.7040   | Tinggi badan prediksi saat usia = 0                   |
| **Slope (β₁)**     | 0.000171 | Setiap tambahan 1 tahun usia → tinggi naik 0.000171 m |
| **R²**             | 0.0005   | Model menjelaskan 0.05% variasi tinggi badan          |
| **Adjusted R²**    | -0.0008  | R² negatif menunjukkan model tidak fit                |
| **Standard Error** | 0.086010 | Rata-rata deviasi prediksi dari nilai aktual          |

**Uji Hipotesis:**

- **H₀**: β₁ = 0 (Usia tidak berpengaruh terhadap tinggi badan)
- **H₁**: β₁ ≠ 0 (Usia berpengaruh terhadap tinggi badan)

| Statistik       | Nilai                 |
| --------------- | --------------------- |
| **t-statistic** | 0.6289                |
| **p-value**     | 0.529606              |
| **95% CI**      | [-0.000362, 0.000703] |
| **F-statistic** | 0.3955                |

**Keputusan**: Gagal tolak H₀ (p-value = 0.529606 ≥ α = 0.05)
**Kesimpulan**: **Usia tidak berpengaruh signifikan terhadap tinggi badan** ❌

## Pemeriksaan Asumsi Regresi

### Model Usia → Berat Badan:

| Asumsi                | Uji              | Statistik | p-value | Status                      |
| --------------------- | ---------------- | --------- | ------- | --------------------------- |
| **Normalitas**        | Anderson-Darling | 40.0494   | 0.0000  | ❌ Tidak Normal             |
| **Homoskedastisitas** | Breusch-Pagan    | 0.6058    | 0.4364  | ✅ Homogen                  |
| **Independensi**      | Durbin-Watson    | 1.0682    | -       | ⚠️ Kemungkinan Autokorelasi |

### Model Usia → Tinggi Badan:

| Asumsi                | Uji              | Statistik | p-value | Status                      |
| --------------------- | ---------------- | --------- | ------- | --------------------------- |
| **Normalitas**        | Anderson-Darling | 13.3329   | 0.0000  | ❌ Tidak Normal             |
| **Homoskedastisitas** | Breusch-Pagan    | 1.2964    | 0.2549  | ✅ Homogen                  |
| **Independensi**      | Durbin-Watson    | 1.0923    | -       | ⚠️ Kemungkinan Autokorelasi |

## Kesimpulan Penelitian

### Hipotesis Penelitian:

- **H₀**: Usia tidak berpengaruh signifikan terhadap berat dan tinggi badan (β = 0)
- **H₁**: Usia berpengaruh signifikan terhadap berat dan tinggi badan (β ≠ 0)

### Hasil Pengujian:

**✅ H₁ DITERIMA SEBAGIAN**: Usia berpengaruh signifikan terhadap berat badan saja

### Interpretasi Praktis:

#### 1. Usia → Berat Badan (SIGNIFIKAN)

- **Hubungan**: Positif dan signifikan
- **Magnitude**: Setiap bertambah 1 tahun usia, berat badan cenderung naik 0.30 kg
- **Kekuatan**: Efek kecil (R² = 1.20%)
- **Implikasi**: Usia dapat dijadikan prediktor berat badan, meski dengan akurasi terbatas

#### 2. Usia → Tinggi Badan (TIDAK SIGNIFIKAN)

- **Hubungan**: Tidak signifikan secara statistik
- **Magnitude**: Efek hampir nol (0.000171 m per tahun)
- **Kekuatan**: Sangat lemah (R² = 0.05%)
- **Implikasi**: Usia bukan prediktor yang baik untuk tinggi badan pada rentang usia dewasa

### Penjelasan Biologis:

#### Mengapa Usia Berpengaruh pada Berat Badan?

1. **Metabolisme**: Penurunan laju metabolisme basal dengan bertambahnya usia
2. **Aktivitas Fisik**: Cenderung menurun seiring usia
3. **Komposisi Tubuh**: Peningkatan proporsi lemak tubuh
4. **Hormonal**: Perubahan hormon yang mempengaruhi berat badan

#### Mengapa Usia Tidak Berpengaruh pada Tinggi Badan?

1. **Rentang Usia**: Dataset mayoritas dewasa (15-61 tahun)
2. **Pertumbuhan Selesai**: Tinggi badan relatif konstan setelah masa pubertas
3. **Variabilitas Genetik**: Tinggi badan lebih ditentukan faktor genetik
4. **Shrinking Effect**: Penurunan tinggi karena usia baru terlihat pada usia lanjut (>65 tahun)

## Keterbatasan Penelitian

### 1. Model Statistik:

- **R² rendah**: Model hanya menjelaskan sebagian kecil variasi
- **Asumsi normalitas**: Tidak terpenuhi pada kedua model
- **Autokorelasi**: Kemungkinan adanya pola dalam residual

### 2. Desain Penelitian:

- **Cross-sectional**: Tidak dapat menunjukkan hubungan kausal
- **Confounding variables**: Variabel lain tidak dikontrol (genetik, lifestyle, dll.)
- **Non-linear relationships**: Model linear mungkin tidak optimal

### 3. Generalisasi:

- **Populasi terbatas**: Hasil berlaku untuk karakteristik sampel yang serupa
- **Range usia**: Kesimpulan valid untuk rentang 15-61 tahun

## Rekomendasi

### 1. Penelitian Lanjutan:

- **Longitudinal study**: Mengikuti individu dari waktu ke waktu
- **Multiple regression**: Menambah variabel kontrol (gender, genetik, lifestyle)
- **Non-linear models**: Uji model polinomial atau spline

### 2. Aplikasi Praktis:

- **Prediksi berat badan**: Usia dapat digunakan sebagai salah satu faktor
- **Health monitoring**: Pantau perubahan berat badan yang tidak sesuai dengan usia
- **Population studies**: Data berguna untuk studi epidemiologi

### 3. Metodologi:

- **Sample size**: Perbesar ukuran sampel untuk power yang lebih baik
- **Data quality**: Standarisasi pengukuran tinggi dan berat badan
- **Outlier handling**: Pertimbangkan treatment untuk data ekstrem

## File Output

1. **pengolahan.py**: Script analisis lengkap
2. **data_exploration.png**: Visualisasi eksplorasi data
3. **regression_results.png**: Plot hasil regresi
4. **regression_assumptions.png**: Diagnostik asumsi model
5. **metodologi_dan_teori.md**: Dokumentasi metodologi
6. **laporan_hasil.md**: Laporan ini

---

**Analisis dikompilasi pada**: 8 September 2025  
**Software**: Python 3.13.5 dengan statsmodels, pandas, scipy  
**Environment**: Conda
