# METODOLOGI DAN TEORI STATISTIK

## Topik Penelitian

**"Kaitan antara usia dengan berat dan tinggi badan"**

## Hipotesis Penelitian

### Hipotesis Statistik:

- **H₀ (Hipotesis Nol)**: Usia tidak berpengaruh signifikan terhadap berat dan tinggi badan (β = 0)
- **H₁ (Hipotesis Alternatif)**: Usia berpengaruh signifikan terhadap berat dan tinggi badan (β ≠ 0)

### Jenis Hipotesis:

**Hipotesis Regresi** - digunakan untuk menguji hubungan linier antara variabel independen (usia) dengan variabel dependen (berat dan tinggi badan).

## Teori Estimasi Parameter

### 1. Metode Ordinary Least Squares (OLS)

OLS adalah metode estimasi yang paling umum digunakan untuk regresi linear. Metode ini bekerja dengan cara:

**Prinsip Dasar:**

- Meminimalkan jumlah kuadrat residual (Sum of Squared Residuals)
- SSR = Σ(yi - ŷi)² → minimum

**Formula Estimasi:**

```
β̂ = (X'X)⁻¹X'Y

Dimana:
- β̂ = vektor koefisien estimasi
- X = matriks variabel independen
- Y = vektor variabel dependen
- X' = transpose matriks X
```

**Untuk Regresi Linear Sederhana:**

```
y = β₀ + β₁x + ε

β̂₁ = Σ(xi - x̄)(yi - ȳ) / Σ(xi - x̄)²
β̂₀ = ȳ - β̂₁x̄
```

### 2. Sifat-sifat Estimator OLS

Berdasarkan Teorema Gauss-Markov, estimator OLS memiliki sifat:

- **BLUE (Best Linear Unbiased Estimator)**
- **Unbiased**: E[β̂] = β
- **Konsisten**: β̂ → β ketika n → ∞
- **Efisien**: Varians minimum di antara estimator linear tak bias

## Metode Uji Hipotesis

### 1. Uji t (Signifikansi Individual)

**Tujuan:** Menguji signifikansi koefisien regresi secara individual

**Statistik Uji:**

```
t = β̂₁ / SE(β̂₁)

Dimana:
- SE(β̂₁) = Standard Error koefisien β₁
- df = n - k (n = jumlah observasi, k = jumlah parameter)
```

**Distribusi:** t ~ t(n-k) di bawah H₀

**Keputusan:**

- Jika |t| > t(α/2, n-k) atau p-value < α → Tolak H₀
- Jika |t| ≤ t(α/2, n-k) atau p-value ≥ α → Gagal tolak H₀

### 2. Uji F (Signifikansi Model)

**Tujuan:** Menguji signifikansi model secara keseluruhan

**Statistik Uji:**

```
F = MSR / MSE = [SSR/k] / [SSE/(n-k-1)]

Dimana:
- SSR = Sum of Squares Regression
- SSE = Sum of Squares Error
- MSR = Mean Square Regression
- MSE = Mean Square Error
```

**Distribusi:** F ~ F(k, n-k-1) di bawah H₀

### 3. Tingkat Signifikansi

**α = 0.05** (5%)

- Confidence Level = 95%
- Probabilitas kesalahan Tipe I = 5%

## Asumsi Regresi Linear Klasik

### 1. Linearitas

**Asumsi:** Hubungan antara variabel independen dan dependen bersifat linear
**Pemeriksaan:** Plot residual vs fitted values

### 2. Independensi

**Asumsi:** Observasi saling independen, tidak ada autokorelasi
**Pemeriksaan:** Uji Durbin-Watson

```
DW = Σ(et - et-1)² / Σet²

Kriteria:
- 1.5 < DW < 2.5: Tidak ada autokorelasi
- DW < 1.5 atau DW > 2.5: Ada indikasi autokorelasi
```

### 3. Homoskedastisitas

**Asumsi:** Varians residual konstan (Var(εi) = σ²)
**Pemeriksaan:** Uji Breusch-Pagan

```
H₀: Varians residual homogen
H₁: Varians residual heterogen
```

### 4. Normalitas Residual

**Asumsi:** Residual berdistribusi normal
**Pemeriksaan:** Uji Anderson-Darling, Q-Q Plot

```
H₀: Residual berdistribusi normal
H₁: Residual tidak berdistribusi normal
```

## Interpretasi Koefisien Determinasi (R²)

### R-squared

```
R² = SSR / SST = 1 - (SSE / SST)

Dimana:
- SST = Total Sum of Squares
- SSR = Regression Sum of Squares
- SSE = Error Sum of Squares
```

**Interpretasi:**

- R² = 0: Model tidak menjelaskan variasi dalam Y
- R² = 1: Model menjelaskan 100% variasi dalam Y
- 0 < R² < 1: Proporsi variasi Y yang dijelaskan oleh model

### Adjusted R-squared

```
R²adj = 1 - [(1-R²)(n-1)/(n-k-1)]
```

**Tujuan:** Menyesuaikan R² untuk jumlah variabel independen

## Model Regresi yang Digunakan

### Model 1: Usia → Berat Badan

```
Weight = β₀ + β₁ × Age + ε
```

### Model 2: Usia → Tinggi Badan

```
Height = β₀ + β₁ × Age + ε
```

## Software dan Library

### Python Libraries:

- **pandas**: Manipulasi data
- **numpy**: Komputasi numerik
- **scipy.stats**: Uji statistik
- **sklearn.linear_model**: Model regresi
- **statsmodels**: Analisis statistik lanjut
- **matplotlib/seaborn**: Visualisasi

### Algoritma OLS dalam Python:

```python
# Using scikit-learn
from sklearn.linear_model import LinearRegression
model = LinearRegression().fit(X, y)

# Using statsmodels (lebih lengkap untuk inferensi)
import statsmodels.api as sm
X_with_const = sm.add_constant(X)
model = sm.OLS(y, X_with_const).fit()
```

## Validitas dan Reliabilitas

### Validitas Internal:

- Pemeriksaan asumsi regresi
- Analisis residual
- Uji diagnostik

### Validitas Eksternal:

- Generalisasi hasil terbatas pada populasi yang serupa
- Interpretasi kausal memerlukan desain eksperimental

### Keterbatasan:

- Hubungan sebab-akibat tidak dapat disimpulkan dari data observasional
- Model linear mungkin tidak menangkap hubungan non-linear
- Variabel confounding tidak dikontrol

## Referensi Teori

1. **Gujarati, D.N. & Porter, D.C.** (2009). Basic Econometrics. McGraw-Hill.
2. **Wooldridge, J.M.** (2020). Introductory Econometrics: A Modern Approach. Cengage Learning.
3. **Greene, W.H.** (2018). Econometric Analysis. Pearson.
4. **Montgomery, D.C., et al.** (2021). Introduction to Linear Regression Analysis. Wiley.
