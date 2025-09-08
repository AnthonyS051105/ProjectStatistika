## 📊 **METODOLOGI PENELITIAN - TEORI ESTIMASI DAN UJI HIPOTESIS**

### **A. TEORI ESTIMASI PARAMETER**

#### **1. Metode Ordinary Least Squares (OLS)**

**Dasar Teori:**

- OLS adalah metode estimasi parameter yang meminimalkan jumlah kuadrat residual (Sum of Squared Residuals/SSR)
- Bertujuan mencari garis regresi terbaik yang paling dekat dengan semua titik data

**Formula Matematika:**

```
Model Regresi: Yi = β₀ + β₁Xi + εi

Fungsi yang diminimalkan:
S(β₀, β₁) = Σ(Yi - β₀ - β₁Xi)²

Estimator OLS:
β̂₁ = Σ(Xi - X̄)(Yi - Ȳ) / Σ(Xi - X̄)²
β̂₀ = Ȳ - β̂₁X̄

Dalam bentuk matriks:
β̂ = (X'X)⁻¹X'Y
```

**Asumsi OLS:**

1. **Linearitas**: Hubungan antara X dan Y bersifat linear
2. **Independensi**: Observasi saling independen
3. **Homoskedastisitas**: Varians error konstan (σ²)
4. **Normalitas**: Error term berdistribusi normal
5. **Tidak ada multikolinearitas**: (untuk regresi berganda)

#### **2. Teorema Gauss-Markov**

**Pernyataan:**
Dalam kondisi asumsi klasik terpenuhi, estimator OLS adalah **BLUE** (Best Linear Unbiased Estimator):

- **Best**: Memiliki varians minimum
- **Linear**: Kombinasi linear dari variabel dependen
- **Unbiased**: E[β̂] = β (tidak bias)
- **Estimator**: Fungsi dari sampel data

---

### **B. METODE UJI HIPOTESIS**

#### **1. Uji t (Individual Parameter Significance Test)**

**Tujuan:** Menguji signifikansi masing-masing koefisien regresi

**Hipotesis:**

```
H₀: βⱼ = 0 (parameter tidak signifikan)
H₁: βⱼ ≠ 0 (parameter signifikan)
```

**Statistik Uji:**

```
t = (β̂ⱼ - 0) / SE(β̂ⱼ)

Dimana:
SE(β̂ⱼ) = √[σ²(X'X)⁻¹ⱼⱼ]
σ² = SSR/(n-k)
```

**Distribusi:** t ~ t(n-k) dengan derajat bebas = n-k

- n = jumlah observasi
- k = jumlah parameter (termasuk intercept)

**Kriteria Keputusan:**

- Jika |t-hitung| > t-tabel(α/2, n-k) → Tolak H₀
- Jika p-value < α → Tolak H₀

#### **2. Uji F (Overall Model Significance Test)**

**Tujuan:** Menguji signifikansi model secara keseluruhan

**Hipotesis:**

```
H₀: β₁ = β₂ = ... = βₖ₋₁ = 0 (model tidak signifikan)
H₁: Minimal satu βⱼ ≠ 0 (model signifikan)
```

**Statistik Uji:**

```
F = MSR/MSE = [SSR/(k-1)] / [SSE/(n-k)]

Dimana:
SSR = Σ(Ŷᵢ - Ȳ)² (Sum of Squares Regression)
SSE = Σ(Yᵢ - Ŷᵢ)² (Sum of Squares Error)
TSS = SSR + SSE (Total Sum of Squares)
```

**Distribusi:** F ~ F(k-1, n-k)

**Kriteria Keputusan:**

- Jika F-hitung > F-tabel(α, k-1, n-k) → Tolak H₀
- Jika p-value < α → Tolak H₀

#### **3. Interval Kepercayaan (Confidence Interval)**

**Formula untuk Koefisien:**

```
CI₉₅% = β̂ⱼ ± t(α/2, n-k) × SE(β̂ⱼ)
```

**Interpretasi:**

- Dengan tingkat kepercayaan 95%, nilai parameter β sebenarnya berada dalam interval tersebut

---

### **C. GOODNESS OF FIT MEASURES**

#### **1. Koefisien Determinasi (R²)**

**Formula:**

```
R² = SSR/TSS = 1 - SSE/TSS
```

**Interpretasi:**

- Proporsi variasi Y yang dapat dijelaskan oleh model
- Nilai berkisar 0-1, semakin tinggi semakin baik

#### **2. Adjusted R²**

**Formula:**

```
R²ₐdⱼ = 1 - [(1-R²)(n-1)/(n-k)]
```

**Kegunaan:**

- Menyesuaikan R² dengan jumlah parameter
- Lebih tepat untuk membandingkan model dengan jumlah variabel berbeda

#### **3. Standard Error of Regression**

**Formula:**

```
s = √[SSE/(n-k)]
```

**Interpretasi:**

- Rata-rata deviasi observasi dari garis regresi
- Semakin kecil semakin baik

---

### **D. PEMERIKSAAN ASUMSI REGRESI**

#### **1. Uji Normalitas (Anderson-Darling Test)**

**Hipotesis:**

```
H₀: Residual berdistribusi normal
H₁: Residual tidak berdistribusi normal
```

**Statistik Uji:**

```
A² = -n - (1/n)Σ[(2i-1)ln(Φ(Z₍ᵢ₎)) + (2(n+1-i)-1)ln(1-Φ(Z₍ᵢ₎))]
```

#### **2. Uji Homoskedastisitas (Breusch-Pagan Test)**

**Hipotesis:**

```
H₀: Var(εᵢ) = σ² (homoskedastisitas)
H₁: Var(εᵢ) ≠ σ² (heteroskedastisitas)
```

**Prosedur:**

1. Regresikan εᵢ² terhadap Xᵢ
2. Hitung nR² dari regresi auxiliary
3. LM = nR² ~ χ²(k-1)

#### **3. Uji Independensi (Durbin-Watson Test)**

**Hipotesis:**

```
H₀: ρ = 0 (tidak ada autokorelasi)
H₁: ρ ≠ 0 (ada autokorelasi)
```

**Statistik Uji:**

```
DW = Σ(eᵢ - eᵢ₋₁)² / Σeᵢ²
```

**Interpretasi:**

- DW ≈ 2: Tidak ada autokorelasi
- DW < 2: Autokorelasi positif
- DW > 2: Autokorelasi negatif

---

### **E. APLIKASI DALAM PENELITIAN**

#### **Model yang Digunakan:**

**Model 1: Usia → Berat Badan**

```
Weight = β₀ + β₁Age + ε
```

**Model 2: Usia → Tinggi Badan**

```
Height = β₀ + β₁Age + ε
```

#### **Hipotesis Penelitian:**

```
H₀: β₁ = 0 (Usia tidak berpengaruh signifikan)
H₁: β₁ ≠ 0 (Usia berpengaruh signifikan)
```

#### **Tingkat Signifikansi:**

- α = 0.05 (95% confidence level)

#### **Software dan Library:**

- **Python**: Bahasa pemrograman utama
- **statsmodels**: Untuk analisis regresi dan uji statistik
- **scipy.stats**: Untuk uji distribusi dan asumsi
- **sklearn**: Untuk implementasi algoritma machine learning

---

### **F. KELEBIHAN DAN KETERBATASAN METODE**

#### **Kelebihan OLS:**

1. **Optimal**: Menghasilkan estimator BLUE
2. **Sederhana**: Mudah dipahami dan diimplementasikan
3. **Fleksibel**: Dapat diperluas untuk regresi berganda
4. **Interpretable**: Hasil mudah diinterpretasikan

#### **Keterbatasan:**

1. **Sensitif terhadap outlier**: Dapat mempengaruhi hasil secara signifikan
2. **Asumsi ketat**: Memerlukan pemenuhan berbagai asumsi statistik
3. **Linear saja**: Tidak dapat menangkap hubungan non-linear tanpa transformasi
4. **Homoskedastisitas**: Asumsi varians konstan mungkin tidak realistis

---

### **G. JUSTIFIKASI PEMILIHAN METODE**

1. **Sesuai dengan tujuan**: Mengukur hubungan kausal antara usia dengan berat/tinggi badan
2. **Data memenuhi asumsi**: Dataset BMI cocok untuk analisis regresi linear
3. **Interpretabilitas**: Hasil dapat dijelaskan secara praktis untuk keperluan medis/kesehatan
4. **Standar industri**: Metode yang umum digunakan dalam penelitian biostatistik

Metodologi ini memberikan kerangka kerja yang solid untuk menguji hipotesis penelitian Anda dengan tingkat validitas statistik yang tinggi.

```

```
