# DOKUMENTASI LENGKAP METODOLOGI PENGOLAHAN DATA

## Analisis Regresi: Kaitan Antara Usia dengan Berat dan Tinggi Badan

---

**Informasi Penelitian:**

- **Judul**: Kaitan antara Usia dengan Berat dan Tinggi Badan
- **Dataset**: BMI Dataset (bmi.csv) - 741 observasi
- **Metode**: Regresi Linear Sederhana dengan Ordinary Least Squares (OLS)
- **Software**: Python 3.13.5 dengan environment Conda
- **Tanggal Analisis**: 8 September 2025
- **Author**: Anthony05

---

## 1. KERANGKA TEORITIS METODOLOGI

### 1.1 Paradigma Penelitian

**Paradigma Positivistik**

- Menggunakan pendekatan kuantitatif dengan analisis statistik
- Berfokus pada hubungan sebab-akibat yang dapat diukur secara objektif
- Menggunakan metode empiris untuk menguji hipotesis yang telah dirumuskan

### 1.2 Desain Penelitian

**Cross-Sectional Quantitative Study**

- **Jenis**: Penelitian observasional dengan desain potong lintang
- **Sifat**: Deskriptif-analitik untuk mengidentifikasi hubungan antar variabel
- **Pendekatan**: Inferensial menggunakan uji hipotesis statistik

### 1.3 Variabel Penelitian

**Variabel Independen (Prediktor):**

- Usia (Age) - dalam tahun
- Skala: Rasio (data numerik kontinyu)
- Range: 15-61 tahun

**Variabel Dependen (Outcome):**

1. Berat Badan (Weight) - dalam kilogram
2. Tinggi Badan (Height) - dalam meter

- Skala: Rasio (data numerik kontinyu)

---

## 2. METODOLOGI ESTIMASI PARAMETER

### 2.1 Teori Ordinary Least Squares (OLS)

#### 2.1.1 Landasan Matematika

**Model Regresi Linear Sederhana:**

```
Yi = β₀ + β₁Xi + εi

Dimana:
- Yi = variabel dependen (Weight/Height)
- Xi = variabel independen (Age)
- β₀ = intercept (konstanta)
- β₁ = slope (koefisien regresi)
- εi = error term (residual)
```

#### 2.1.2 Prinsip Estimasi OLS

**Objective Function:**

```
Minimize: S(β₀, β₁) = Σ(Yi - β₀ - β₁Xi)²
```

**Derivasi First Order Conditions:**

```
∂S/∂β₀ = -2Σ(Yi - β₀ - β₁Xi) = 0
∂S/∂β₁ = -2Σ(Yi - β₀ - β₁Xi)Xi = 0
```

**Solusi Analitik:**

```
β̂₁ = Σ(Xi - X̄)(Yi - Ȳ) / Σ(Xi - X̄)²
β̂₀ = Ȳ - β̂₁X̄

Atau dalam notasi matriks:
β̂ = (X'X)⁻¹X'Y
```

#### 2.1.3 Sifat-sifat Estimator OLS

**1. Unbiasedness (Tidak Bias):**

```
E[β̂₁] = β₁
E[β̂₀] = β₀
```

**2. Efficiency (Efisiensi):**

```
Var(β̂₁) = σ²/Σ(Xi - X̄)²
Var(β̂₀) = σ²[1/n + X̄²/Σ(Xi - X̄)²]
```

**3. Consistency (Konsistensi):**

```
plim(β̂) = β when n → ∞
```

### 2.2 Teorema Gauss-Markov

#### 2.2.1 Pernyataan Teorema

"Dalam kondisi asumsi klasik terpenuhi, estimator OLS adalah Best Linear Unbiased Estimator (BLUE)"

#### 2.2.2 Asumsi Klasik OLS

**Asumsi 1: Linearitas**

```
E[Yi|Xi] = β₀ + β₁Xi
```

- Hubungan antar variabel bersifat linear dalam parameter

**Asumsi 2: Strict Exogeneity**

```
E[εi|Xi] = 0
```

- Error term tidak berkorelasi dengan variabel independen

**Asumsi 3: No Perfect Collinearity**

```
rank(X) = k
```

- Tidak ada multikolinearitas sempurna (untuk regresi berganda)

**Asumsi 4: Homoskedastisitas**

```
Var(εi|Xi) = σ² untuk semua i
```

- Varians error konstan

**Asumsi 5: No Autocorrelation**

```
Cov(εi, εj|X) = 0 untuk i ≠ j
```

- Error term saling independen

**Asumsi 6: Normalitas (untuk inferensi)**

```
εi|Xi ~ N(0, σ²)
```

- Error term berdistribusi normal

---

## 3. METODOLOGI UJI HIPOTESIS

### 3.1 Framework Statistik untuk Uji Hipotesis

#### 3.1.1 Paradigma Neyman-Pearson

**Konsep Dasar:**

- **H₀ (Null Hypothesis)**: Hipotesis yang ingin diuji kebenarannya
- **H₁ (Alternative Hypothesis)**: Hipotesis tandingan
- **α (Type I Error)**: Probabilitas menolak H₀ yang benar
- **β (Type II Error)**: Probabilitas menerima H₀ yang salah
- **Power**: 1-β, kemampuan mendeteksi efek yang sebenarnya ada

#### 3.1.2 Hipotesis Penelitian

**Untuk setiap model regresi:**

```
H₀: β₁ = 0 (Usia tidak berpengaruh signifikan)
H₁: β₁ ≠ 0 (Usia berpengaruh signifikan)
```

**Level of Significance:**

```
α = 0.05 (5%)
Confidence Level = 95%
```

### 3.2 Uji t untuk Signifikansi Individual Parameter

#### 3.2.1 Konstruksi Statistik Uji

**Test Statistic:**

```
t = (β̂₁ - β₁⁰) / SE(β̂₁)

Dimana:
β₁⁰ = 0 (nilai hypothesized under H₀)
SE(β̂₁) = √[σ̂²/Σ(Xi - X̄)²]
σ̂² = SSR/(n-2) = Σê²/(n-2)
```

#### 3.2.2 Distribusi Sampling

**Under H₀:**

```
t ~ t(n-2)
```

- Distribusi t-Student dengan derajat bebas = n-2
- n = jumlah observasi = 741
- df = 741-2 = 739

#### 3.2.3 Critical Values dan Decision Rule

**Two-tailed test dengan α = 0.05:**

```
t_critical = ±1.963 (approximate for large sample)
```

**Decision Rules:**

```
If |t_calculated| > |t_critical| → Reject H₀
If p-value < α → Reject H₀
If p-value ≥ α → Fail to reject H₀
```

#### 3.2.4 Confidence Interval

**95% Confidence Interval untuk β₁:**

```
CI₉₅% = β̂₁ ± t₀.₀₂₅,ₙ₋₂ × SE(β̂₁)
```

### 3.3 Uji F untuk Signifikansi Model Keseluruhan

#### 3.3.1 Konstruksi Statistik Uji

**Decomposition of Variance:**

```
TSS = SSR + SSE
Σ(Yi - Ȳ)² = Σ(Ŷi - Ȳ)² + Σ(Yi - Ŷi)²
```

**F-Statistic:**

```
F = MSR/MSE = [SSR/(k-1)] / [SSE/(n-k)]

Dimana:
k = 2 (intercept + slope)
MSR = Mean Square Regression
MSE = Mean Square Error
```

#### 3.3.2 Distribusi Sampling

**Under H₀:**

```
F ~ F(1, n-2) = F(1, 739)
```

#### 3.3.3 Hubungan dengan Uji t

**Untuk regresi sederhana:**

```
F = t²
```

---

## 4. MEASURES OF GOODNESS OF FIT

### 4.1 Coefficient of Determination (R²)

#### 4.1.1 Definisi dan Formula

```
R² = SSR/TSS = 1 - SSE/TSS

Dimana:
SSR = Explained Sum of Squares
SSE = Residual Sum of Squares
TSS = Total Sum of Squares
```

#### 4.1.2 Interpretasi

- **Range**: 0 ≤ R² ≤ 1
- **R² = 0**: Model tidak menjelaskan variasi dalam Y
- **R² = 1**: Model menjelaskan 100% variasi dalam Y
- **Praktis**: Proporsi variasi Y yang dijelaskan oleh X

#### 4.1.3 Keterbatasan R²

- Selalu meningkat dengan penambahan variabel
- Tidak memperhitungkan derajat bebas
- Tidak menunjukkan kausalitas

### 4.2 Adjusted R²

#### 4.2.1 Formula

```
R²_adj = 1 - [(1-R²)(n-1)/(n-k)]
```

#### 4.2.2 Keunggulan

- Memperhitungkan jumlah parameter
- Dapat menurun jika variabel baru tidak signifikan
- Lebih tepat untuk model comparison

### 4.3 Standard Error of Regression

#### 4.3.1 Formula

```
s = √[SSE/(n-k)] = √[Σê²/(n-k)]
```

#### 4.3.2 Interpretasi

- Rata-rata deviasi observasi dari garis regresi
- Unit sama dengan variabel dependen
- Semakin kecil semakin baik

---

## 5. DIAGNOSTIK ASUMSI REGRESI

### 5.1 Uji Normalitas Residual

#### 5.1.1 Anderson-Darling Test

**Hipotesis:**

```
H₀: Residual berdistribusi normal
H₁: Residual tidak berdistribusi normal
```

**Prosedur:**

1. Standardisasi residual: `Z_i = (e_i - ē)/s_e`
2. Sorting: `Z_(1) ≤ Z_(2) ≤ ... ≤ Z_(n)`
3. Compute: `Φ(Z_(i))` untuk setiap observasi
4. Calculate A² statistic

**Test Statistic:**

```
A² = -n - (1/n)Σ[(2i-1)ln(Φ(Z_(i))) + (2(n+1-i)-1)ln(1-Φ(Z_(i)))]
```

**Decision Rule:**

```
If A² > critical_value → Reject H₀
If p-value < α → Reject H₀
```

#### 5.1.2 Q-Q Plot Analysis

**Visual Diagnostic:**

- Plot quantile residual vs quantile distribusi normal teoretis
- Linearitas plot menunjukkan normalitas
- Deviasi dari garis 45° menunjukkan non-normalitas

### 5.2 Uji Homoskedastisitas

#### 5.2.1 Breusch-Pagan Test

**Hipotesis:**

```
H₀: Var(εᵢ) = σ² (homoskedastisitas)
H₁: Var(εᵢ) ≠ σ² (heteroskedastisitas)
```

**Prosedur:**

1. Estimate main regression: `Y = Xβ + ε`
2. Obtain residuals: `ê = Y - Xβ̂`
3. Auxiliary regression: `ê² = Xγ + v`
4. Compute nR² from auxiliary regression

**Test Statistic:**

```
LM = nR² ~ χ²(k-1)
```

**Decision Rule:**

```
If LM > χ²_critical → Reject H₀
If p-value < α → Reject H₀
```

#### 5.2.2 Visual Diagnostics

**Scale-Location Plot:**

- Plot √|residuals| vs fitted values
- Horizontal band menunjukkan homoskedastisitas
- Trending pattern menunjukkan heteroskedastisitas

### 5.3 Uji Independensi (Autokorelasi)

#### 5.3.1 Durbin-Watson Test

**Hipotesis:**

```
H₀: ρ = 0 (tidak ada autokorelasi first-order)
H₁: ρ ≠ 0 (ada autokorelasi first-order)
```

**Test Statistic:**

```
DW = Σ(eₜ - eₜ₋₁)² / Σeₜ²
```

**Properties:**

```
0 ≤ DW ≤ 4
DW ≈ 2(1-ρ)
```

**Interpretation:**

- **DW ≈ 2**: No autocorrelation
- **DW < 2**: Positive autocorrelation
- **DW > 2**: Negative autocorrelation
- **Rule of thumb**: 1.5 < DW < 2.5 acceptable

#### 5.3.2 Critical Values

```
For n = 741, k = 1:
d_L ≈ 1.75, d_U ≈ 1.76 (approximate)

Decision Rules:
DW < d_L: Positive autocorrelation
DW > 4-d_L: Negative autocorrelation
d_U < DW < 4-d_U: No autocorrelation
Otherwise: Inconclusive
```

### 5.4 Uji Linearitas

#### 5.4.1 Residual Analysis

**Residuals vs Fitted Plot:**

- Plot residual vs predicted values
- Random scatter menunjukkan linearitas
- Systematic pattern menunjukkan non-linearitas

**RESET Test (Ramsey):**

```
H₀: Model linear adalah correct specification
H₁: Model linear adalah misspecified
```

---

## 6. IMPLEMENTASI TEKNIS DALAM PYTHON

### 6.1 Library dan Dependencies

#### 6.1.1 Core Libraries

```python
import pandas as pd           # Data manipulation
import numpy as np           # Numerical computing
import matplotlib.pyplot as plt  # Basic plotting
import seaborn as sns        # Statistical visualization
```

#### 6.1.2 Statistical Libraries

```python
from scipy import stats     # Statistical functions
from sklearn.linear_model import LinearRegression  # ML implementation
import statsmodels.api as sm  # Advanced statistical modeling
```

#### 6.1.3 Diagnostic Libraries

```python
from statsmodels.stats.diagnostic import het_breuschpagan
from statsmodels.stats.stattools import durbin_watson
from statsmodels.stats.diagnostic import normal_ad
```

### 6.2 Data Preprocessing Pipeline

#### 6.2.1 Data Loading dan Validation

```python
# Load dataset
data = pd.read_csv('bmi.csv')

# Data validation
assert data.shape[0] > 0, "Dataset is empty"
assert all(col in data.columns for col in ['Age', 'Height', 'Weight'])

# Missing value check
missing_summary = data.isnull().sum()
```

#### 6.2.2 Exploratory Data Analysis

```python
# Descriptive statistics
desc_stats = data[['Age', 'Height', 'Weight']].describe()

# Correlation matrix
corr_matrix = data[['Age', 'Height', 'Weight']].corr()

# Distribution analysis
for col in ['Age', 'Height', 'Weight']:
    plt.hist(data[col], bins=30, alpha=0.7)
    plt.title(f'Distribution of {col}')
    plt.show()
```

### 6.3 Model Estimation Implementation

#### 6.3.1 Data Preparation

```python
# Model 1: Age -> Weight
X_weight = data['Age'].values.reshape(-1, 1)
y_weight = data['Weight'].values

# Model 2: Age -> Height
X_height = data['Age'].values.reshape(-1, 1)
y_height = data['Height'].values
```

#### 6.3.2 OLS Estimation

```python
# Using scikit-learn (basic implementation)
model_sklearn = LinearRegression()
model_sklearn.fit(X, y)

# Using statsmodels (full statistical inference)
X_with_const = sm.add_constant(X)  # Add intercept
model_sm = sm.OLS(y, X_with_const).fit()

# Extract parameters
beta_0 = model_sm.params[0]  # Intercept
beta_1 = model_sm.params[1]  # Slope
se_beta_1 = model_sm.bse[1]  # Standard error
```

#### 6.3.3 Statistical Inference

```python
# t-test for individual significance
t_stat = model_sm.tvalues[1]
p_value = model_sm.pvalues[1]
conf_int = model_sm.conf_int().iloc[1]

# F-test for overall significance
f_stat = model_sm.fvalue
f_pvalue = model_sm.f_pvalue

# Goodness of fit
r_squared = model_sm.rsquared
adj_r_squared = model_sm.rsquared_adj
std_error = np.sqrt(model_sm.mse_resid)
```

### 6.4 Diagnostic Testing Implementation

#### 6.4.1 Assumption Testing

```python
# Get residuals and fitted values
residuals = model_sm.resid
fitted_values = model_sm.fittedvalues

# Normality test
ad_stat, ad_pvalue = normal_ad(residuals)

# Homoskedasticity test
bp_stat, bp_pvalue, _, _ = het_breuschpagan(residuals, model_sm.model.exog)

# Independence test
dw_stat = durbin_watson(residuals)
```

#### 6.4.2 Visualization for Diagnostics

```python
# Residuals vs Fitted
plt.scatter(fitted_values, residuals)
plt.axhline(y=0, color='red', linestyle='--')
plt.xlabel('Fitted Values')
plt.ylabel('Residuals')

# Q-Q Plot
stats.probplot(residuals, dist="norm", plot=plt)

# Scale-Location Plot
plt.scatter(fitted_values, np.sqrt(np.abs(residuals)))
```

---

## 7. INTERPRETASI DAN VALIDITAS HASIL

### 7.1 Interpretasi Koefisien Regresi

#### 7.1.1 Slope Coefficient (β₁)

**Model Weight:**

```
β̂₁ = 0.3033
Interpretasi: Setiap tambahan 1 tahun usia dikaitkan dengan
peningkatan berat badan sebesar 0.30 kg, ceteris paribus.
```

**Model Height:**

```
β̂₁ = 0.000171
Interpretasi: Setiap tambahan 1 tahun usia dikaitkan dengan
peningkatan tinggi badan sebesar 0.000171 m (0.17 mm), ceteris paribus.
```

#### 7.1.2 Intercept (β₀)

**Model Weight:**

```
β̂₀ = 68.82
Interpretasi: Berat badan prediksi untuk individu berusia 0 tahun
adalah 68.82 kg (extrapolation, tidak realistis).
```

**Model Height:**

```
β̂₀ = 1.704
Interpretasi: Tinggi badan prediksi untuk individu berusia 0 tahun
adalah 1.704 m (extrapolation, tidak realistis).
```

### 7.2 Signifikansi Statistik vs Praktis

#### 7.2.1 Statistical Significance

**Model Weight:**

- p-value = 0.002811 < 0.05 → Statistikally significant
- 95% CI = [0.1047, 0.5020] tidak mencakup 0

**Model Height:**

- p-value = 0.529606 > 0.05 → Not statistically significant
- 95% CI = [-0.000362, 0.000703] mencakup 0

#### 7.2.2 Practical Significance

**Model Weight:**

- R² = 0.0120 → Only 1.2% variance explained
- Effect size small but potentially meaningful

**Model Height:**

- R² = 0.0005 → Only 0.05% variance explained
- Effect size negligible and not meaningful

### 7.3 Validitas Internal dan Eksternal

#### 7.3.1 Internal Validity

**Threats:**

1. **Measurement Error**: Possible inaccuracies in height/weight measurement
2. **Confounding Variables**: Other factors affecting weight/height not controlled
3. **Selection Bias**: Non-random sampling may affect generalizability

**Strengths:**

1. **Large Sample Size**: n=741 provides adequate statistical power
2. **Complete Data**: No missing values in key variables
3. **Appropriate Method**: OLS suitable for continuous variables

#### 7.3.2 External Validity

**Generalizability:**

- Results applicable to populations with similar age range (15-61 years)
- May not generalize to other ethnic groups or geographical regions
- Cross-sectional design limits causal inference

### 7.4 Causal Inference Limitations

#### 7.4.1 Bradford Hill Criteria Assessment

1. **Temporal Relationship**: Cross-sectional design precludes establishment
2. **Strength of Association**: Weak association (low R²)
3. **Dose-Response**: Linear relationship assumed but not verified
4. **Biological Plausibility**: Reasonable for weight, questionable for height

#### 7.4.2 Alternative Explanations

**Confounding Variables:**

- Genetics
- Lifestyle factors (diet, exercise)
- Socioeconomic status
- Health conditions
- Hormonal factors

---

## 8. KETERBATASAN METODOLOGI

### 8.1 Asumsi yang Dilanggar

#### 8.1.1 Normalitas Residual

**Problem:**

- Anderson-Darling test menolak normalitas untuk kedua model
- Dapat mempengaruhi validitas confidence intervals dan p-values

**Implications:**

- t-tests dan F-tests masih valid untuk large samples (Central Limit Theorem)
- Bootstrap atau robust standard errors dapat dipertimbangkan

#### 8.1.2 Kemungkinan Autokorelasi

**Problem:**

- Durbin-Watson statistics menunjukkan kemungkinan autokorelasi
- DW < 1.5 untuk kedua model

**Implications:**

- Standard errors mungkin underestimated
- t-statistics mungkin overestimated
- Newey-West robust standard errors disarankan

### 8.2 Model Specification Issues

#### 8.2.1 Linearitas

**Potential Issues:**

- Hubungan mungkin non-linear
- Age effects mungkin threshold-based
- Polynomial terms mungkin diperlukan

#### 8.2.2 Omitted Variable Bias

**Missing Variables:**

- Gender (strong predictor untuk height/weight)
- Genetic factors
- Health status
- Lifestyle variables

**Bias Direction:**

```
E[β̂₁] = β₁ + β₂(Cov(X₁,X₂)/Var(X₁))
```

### 8.3 Sample Characteristics

#### 8.3.1 Age Distribution

- Skewed toward younger ages (median = 29)
- Limited representation of elderly (>60 years)
- May not capture age-related changes in later life

#### 8.3.2 Outliers

- Extreme weight values (max = 270 kg) may influence results
- Robust regression methods could be considered

---

## 9. REKOMENDASI METODOLOGI LANJUTAN

### 9.1 Model Extensions

#### 9.1.1 Multiple Regression

```python
# Extended model with additional controls
model_extended = sm.OLS(weight, sm.add_constant(
    data[['Age', 'Height', 'Gender', 'Activity_Level']]
)).fit()
```

#### 9.1.2 Non-linear Models

```python
# Polynomial regression
data['Age_squared'] = data['Age']**2
model_poly = sm.OLS(weight, sm.add_constant(
    data[['Age', 'Age_squared']]
)).fit()

# Spline regression
from scipy.interpolate import BSpline
```

#### 9.1.3 Robust Methods

```python
# Robust regression (less sensitive to outliers)
from statsmodels.robust import robust_linear_model
model_robust = robust_linear_model.RLM(y, X).fit()

# Robust standard errors
model_robust_se = model_sm.get_robustcov_results(cov_type='HC3')
```

### 9.2 Advanced Diagnostics

#### 9.2.1 Influence Diagnostics

```python
# Cook's distance
influence = model_sm.get_influence()
cooks_d = influence.cooks_distance[0]

# DFBETAS
dfbetas = influence.dfbetas

# Leverage values
leverage = influence.hat_matrix_diag
```

#### 9.2.2 Model Selection

```python
# Information criteria
aic = model_sm.aic
bic = model_sm.bic

# Cross-validation
from sklearn.model_selection import cross_val_score
cv_scores = cross_val_score(model_sklearn, X, y, cv=5)
```

### 9.3 Alternative Approaches

#### 9.3.1 Machine Learning Methods

```python
# Random Forest (non-parametric)
from sklearn.ensemble import RandomForestRegressor
rf_model = RandomForestRegressor(n_estimators=100)

# Support Vector Regression
from sklearn.svm import SVR
svr_model = SVR(kernel='rbf')
```

#### 9.3.2 Bayesian Methods

```python
# PyMC for Bayesian regression
import pymc as pm
with pm.Model() as model_bayes:
    beta_0 = pm.Normal('beta_0', mu=0, sigma=10)
    beta_1 = pm.Normal('beta_1', mu=0, sigma=10)
    sigma = pm.HalfNormal('sigma', sigma=10)

    mu = beta_0 + beta_1 * X
    y_obs = pm.Normal('y_obs', mu=mu, sigma=sigma, observed=y)
```

---

## 10. KESIMPULAN METODOLOGI

### 10.1 Kesesuaian Metode dengan Tujuan Penelitian

**Strengths:**

1. **Appropriate for Research Question**: Linear regression suitable untuk mengukur association
2. **Well-Established Method**: OLS adalah gold standard untuk linear relationships
3. **Comprehensive Diagnostics**: Full suite of assumption testing implemented
4. **Clear Interpretation**: Results dapat diterjemahkan untuk practical applications

**Limitations:**

1. **Causal Inference**: Cross-sectional design tidak mendukung causal claims
2. **Model Fit**: Low R² menunjukkan banyak unexplained variance
3. **Assumption Violations**: Some diagnostic tests menunjukkan violations
4. **Missing Variables**: Important confounders tidak dimasukkan dalam model

### 10.2 Validitas dan Reliabilitas

**Internal Validity:**

- **Moderate**: Large sample size dan appropriate statistical methods
- **Threatened by**: Omitted variables dan potential measurement error

**External Validity:**

- **Limited**: Results specific untuk population characteristics dalam sample
- **Generalization**: Requires replication in different populations

**Statistical Conclusion Validity:**

- **Good**: Appropriate statistical tests dan adequate power
- **Some concerns**: Assumption violations dan potential autocorrelation

### 10.3 Kontribusi Ilmiah

**Empirical Contribution:**

- Provides quantitative evidence tentang age-weight relationship
- Demonstrates lack of age-height relationship in adult population
- Consistent dengan biological understanding of human development

**Methodological Contribution:**

- Demonstrates comprehensive regression analysis workflow
- Provides template untuk similar biostatistical analyses
- Illustrates importance of diagnostic testing

---

## REFERENSI METODOLOGI

### Textbooks Utama:

1. **Gujarati, D.N. & Porter, D.C.** (2009). _Basic Econometrics_. 5th Edition. McGraw-Hill.
2. **Wooldridge, J.M.** (2020). _Introductory Econometrics: A Modern Approach_. 7th Edition. Cengage Learning.
3. **Greene, W.H.** (2018). _Econometric Analysis_. 8th Edition. Pearson.
4. **Montgomery, D.C., Peck, E.A., & Vining, G.G.** (2021). _Introduction to Linear Regression Analysis_. 6th Edition. Wiley.

### Statistical Software Documentation:

1. **Seabold, S. & Perktold, J.** (2010). Statsmodels: Econometric and statistical modeling with Python. _Proceedings of the 9th Python in Science Conference_.
2. **McKinney, W.** (2010). Data structures for statistical computing in Python. _Proceedings of the 9th Python in Science Conference_.
3. **Pedregosa, F., et al.** (2011). Scikit-learn: Machine learning in Python. _Journal of Machine Learning Research_, 12, 2825-2830.

### Statistical Theory References:

1. **Casella, G. & Berger, R.L.** (2002). _Statistical Inference_. 2nd Edition. Duxbury Press.
2. **Lehmann, E.L. & Romano, J.P.** (2005). _Testing Statistical Hypotheses_. 3rd Edition. Springer.
3. **White, H.** (1980). A heteroskedasticity-consistent covariance matrix estimator and a direct test for heteroskedasticity. _Econometrica_, 48(4), 817-838.

---

**Dokumentasi ini menyediakan panduan lengkap metodologi pengolahan data yang digunakan dalam penelitian analisis regresi hubungan usia dengan berat dan tinggi badan, dengan penekanan pada validitas statistik dan interpretabilitas hasil.**
