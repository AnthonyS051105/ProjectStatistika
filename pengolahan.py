"""
Analisis Regresi: Kaitan Antara Usia dengan Berat dan Tinggi Badan
Dataset: BMI Dataset
Hipotesis:
H0: Usia tidak berpengaruh signifikan terhadap berat dan tinggi badan (β = 0)
H1: Usia berpengaruh signifikan terhadap berat dan tinggi badan (β ≠ 0)

Author: Anthony05
Date: September 8, 2025
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
import statsmodels.api as sm
from statsmodels.stats.diagnostic import het_breuschpagan
from statsmodels.stats.stattools import durbin_watson
from statsmodels.stats.diagnostic import normal_ad
import warnings
warnings.filterwarnings('ignore')

# Set style untuk visualisasi
plt.style.use('default')
sns.set_palette("husl")

class RegressionAnalysis:
    """
    Kelas untuk melakukan analisis regresi linear antara usia dengan berat dan tinggi badan.
    
    Teori yang Digunakan:
    1. ESTIMASI PARAMETER: Metode Ordinary Least Squares (OLS)
       - Mencari garis regresi yang meminimalkan jumlah kuadrat residual
       - Formula: β̂ = (X'X)^(-1)X'Y
    
    2. UJI HIPOTESIS: 
       - Uji t untuk signifikansi individual parameter
       - Uji F untuk signifikansi model secara keseluruhan
       - Tingkat signifikansi α = 0.05
    
    3. ASUMSI REGRESI LINEAR:
       - Linearitas
       - Independensi residual
       - Homoskedastisitas
       - Normalitas residual
    """
    
    def __init__(self, data_path):
        """
        Inisialisasi dengan membaca data dari file CSV.
        
        Args:
            data_path (str): Path ke file CSV
        """
        self.data = pd.read_csv(data_path)
        self.results = {}
        
    def explore_data(self):
        """
        Eksplorasi data awal untuk memahami karakteristik dataset.
        """
        print("="*80)
        print("EKSPLORASI DATA AWAL")
        print("="*80)
        
        print("\n1. Informasi Dataset:")
        print(f"   - Jumlah observasi: {len(self.data)}")
        print(f"   - Jumlah variabel: {len(self.data.columns)}")
        print(f"   - Kolom: {list(self.data.columns)}")
        
        print("\n2. Statistik Deskriptif:")
        desc_stats = self.data[['Age', 'Height', 'Weight']].describe()
        print(desc_stats.round(2))
        
        print("\n3. Informasi Missing Values:")
        missing_info = self.data.isnull().sum()
        print(missing_info)
        
        # Visualisasi distribusi data
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        fig.suptitle('Distribusi dan Hubungan Antar Variabel', fontsize=16, fontweight='bold')
        
        # Histogram Age
        axes[0,0].hist(self.data['Age'], bins=20, alpha=0.7, color='skyblue', edgecolor='black')
        axes[0,0].set_title('Distribusi Usia')
        axes[0,0].set_xlabel('Usia (tahun)')
        axes[0,0].set_ylabel('Frekuensi')
        
        # Scatter plot Age vs Weight
        axes[0,1].scatter(self.data['Age'], self.data['Weight'], alpha=0.6, color='coral')
        axes[0,1].set_title('Hubungan Usia vs Berat Badan')
        axes[0,1].set_xlabel('Usia (tahun)')
        axes[0,1].set_ylabel('Berat Badan (kg)')
        
        # Scatter plot Age vs Height
        axes[1,0].scatter(self.data['Age'], self.data['Height'], alpha=0.6, color='lightgreen')
        axes[1,0].set_title('Hubungan Usia vs Tinggi Badan')
        axes[1,0].set_xlabel('Usia (tahun)')
        axes[1,0].set_ylabel('Tinggi Badan (m)')
        
        # Correlation heatmap
        corr_matrix = self.data[['Age', 'Height', 'Weight']].corr()
        sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0, 
                   square=True, ax=axes[1,1])
        axes[1,1].set_title('Matriks Korelasi')
        
        plt.tight_layout()
        plt.savefig('data_exploration.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("\n   → Grafik eksplorasi data disimpan sebagai 'data_exploration.png'")
        
        print("\n4. Matriks Korelasi:")
        print(corr_matrix.round(3))
        
    def regression_age_weight(self):
        """
        Analisis regresi linear: Age vs Weight
        Model: Weight = β₀ + β₁*Age + ε
        """
        print("\n" + "="*80)
        print("ANALISIS REGRESI: USIA → BERAT BADAN")
        print("="*80)
        
        # Persiapan data
        X = self.data['Age'].values.reshape(-1, 1)
        y = self.data['Weight'].values
        
        # Model sklearn untuk perhitungan dasar
        model_sklearn = LinearRegression()
        model_sklearn.fit(X, y)
        y_pred = model_sklearn.predict(X)
        
        # Model statsmodels untuk analisis statistik lengkap
        X_sm = sm.add_constant(X)  # Menambahkan intercept
        model_sm = sm.OLS(y, X_sm).fit()
        
        # Simpan hasil
        self.results['weight'] = {
            'model_sklearn': model_sklearn,
            'model_sm': model_sm,
            'X': X,
            'y': y,
            'y_pred': y_pred
        }
        
        # Tampilkan hasil
        print("\n1. ESTIMASI PARAMETER (Metode OLS):")
        print(f"   - Intercept (β₀): {model_sklearn.intercept_:.4f}")
        print(f"   - Koefisien Age (β₁): {model_sklearn.coef_[0]:.4f}")
        print(f"   - Persamaan: Weight = {model_sklearn.intercept_:.4f} + {model_sklearn.coef_[0]:.4f} * Age")
        
        print("\n2. GOODNESS OF FIT:")
        print(f"   - R-squared: {model_sm.rsquared:.4f}")
        print(f"   - Adjusted R-squared: {model_sm.rsquared_adj:.4f}")
        print(f"   - Standard Error: {np.sqrt(model_sm.mse_resid):.4f}")
        
        print("\n3. UJI HIPOTESIS:")
        print("   H₀: β₁ = 0 (Usia tidak berpengaruh terhadap berat badan)")
        print("   H₁: β₁ ≠ 0 (Usia berpengaruh terhadap berat badan)")
        print(f"   - t-statistic: {model_sm.tvalues[1]:.4f}")
        print(f"   - p-value: {model_sm.pvalues[1]:.6f}")
        print(f"   - 95% Confidence Interval: [{model_sm.conf_int()[1,0]:.4f}, {model_sm.conf_int()[1,1]:.4f}]")
        
        # Keputusan hipotesis
        alpha = 0.05
        if model_sm.pvalues[1] < alpha:
            print(f"   - KEPUTUSAN: Tolak H₀ (p-value = {model_sm.pvalues[1]:.6f} < α = {alpha})")
            print("   - KESIMPULAN: Usia berpengaruh signifikan terhadap berat badan")
        else:
            print(f"   - KEPUTUSAN: Gagal tolak H₀ (p-value = {model_sm.pvalues[1]:.6f} ≥ α = {alpha})")
            print("   - KESIMPULAN: Usia tidak berpengaruh signifikan terhadap berat badan")
            
        print("\n4. UJI F (Signifikansi Model):")
        print(f"   - F-statistic: {model_sm.fvalue:.4f}")
        print(f"   - p-value: {model_sm.f_pvalue:.6f}")
        
    def regression_age_height(self):
        """
        Analisis regresi linear: Age vs Height
        Model: Height = β₀ + β₁*Age + ε
        """
        print("\n" + "="*80)
        print("ANALISIS REGRESI: USIA → TINGGI BADAN")
        print("="*80)
        
        # Persiapan data
        X = self.data['Age'].values.reshape(-1, 1)
        y = self.data['Height'].values
        
        # Model sklearn untuk perhitungan dasar
        model_sklearn = LinearRegression()
        model_sklearn.fit(X, y)
        y_pred = model_sklearn.predict(X)
        
        # Model statsmodels untuk analisis statistik lengkap
        X_sm = sm.add_constant(X)  # Menambahkan intercept
        model_sm = sm.OLS(y, X_sm).fit()
        
        # Simpan hasil
        self.results['height'] = {
            'model_sklearn': model_sklearn,
            'model_sm': model_sm,
            'X': X,
            'y': y,
            'y_pred': y_pred
        }
        
        # Tampilkan hasil
        print("\n1. ESTIMASI PARAMETER (Metode OLS):")
        print(f"   - Intercept (β₀): {model_sklearn.intercept_:.4f}")
        print(f"   - Koefisien Age (β₁): {model_sklearn.coef_[0]:.6f}")
        print(f"   - Persamaan: Height = {model_sklearn.intercept_:.4f} + {model_sklearn.coef_[0]:.6f} * Age")
        
        print("\n2. GOODNESS OF FIT:")
        print(f"   - R-squared: {model_sm.rsquared:.4f}")
        print(f"   - Adjusted R-squared: {model_sm.rsquared_adj:.4f}")
        print(f"   - Standard Error: {np.sqrt(model_sm.mse_resid):.6f}")
        
        print("\n3. UJI HIPOTESIS:")
        print("   H₀: β₁ = 0 (Usia tidak berpengaruh terhadap tinggi badan)")
        print("   H₁: β₁ ≠ 0 (Usia berpengaruh terhadap tinggi badan)")
        print(f"   - t-statistic: {model_sm.tvalues[1]:.4f}")
        print(f"   - p-value: {model_sm.pvalues[1]:.6f}")
        print(f"   - 95% Confidence Interval: [{model_sm.conf_int()[1,0]:.6f}, {model_sm.conf_int()[1,1]:.6f}]")
        
        # Keputusan hipotesis
        alpha = 0.05
        if model_sm.pvalues[1] < alpha:
            print(f"   - KEPUTUSAN: Tolak H₀ (p-value = {model_sm.pvalues[1]:.6f} < α = {alpha})")
            print("   - KESIMPULAN: Usia berpengaruh signifikan terhadap tinggi badan")
        else:
            print(f"   - KEPUTUSAN: Gagal tolak H₀ (p-value = {model_sm.pvalues[1]:.6f} ≥ α = {alpha})")
            print("   - KESIMPULAN: Usia tidak berpengaruh signifikan terhadap tinggi badan")
            
        print("\n4. UJI F (Signifikansi Model):")
        print(f"   - F-statistic: {model_sm.fvalue:.4f}")
        print(f"   - p-value: {model_sm.f_pvalue:.6f}")
        
    def check_assumptions(self):
        """
        Pemeriksaan asumsi regresi linear untuk kedua model.
        """
        print("\n" + "="*80)
        print("PEMERIKSAAN ASUMSI REGRESI LINEAR")
        print("="*80)
        
        # Buat subplot untuk visualisasi
        fig, axes = plt.subplots(3, 2, figsize=(15, 18))
        fig.suptitle('Pemeriksaan Asumsi Regresi Linear', fontsize=16, fontweight='bold')
        
        # Analisis untuk Weight
        if 'weight' in self.results:
            model_sm = self.results['weight']['model_sm']
            residuals = model_sm.resid
            fitted_values = model_sm.fittedvalues
            
            print("\nANALISIS ASUMSI - MODEL USIA → BERAT BADAN:")
            
            # 1. Linearitas (Residuals vs Fitted)
            axes[0,0].scatter(fitted_values, residuals, alpha=0.6, color='blue')
            axes[0,0].axhline(y=0, color='red', linestyle='--')
            axes[0,0].set_title('Residuals vs Fitted Values (Weight)')
            axes[0,0].set_xlabel('Fitted Values')
            axes[0,0].set_ylabel('Residuals')
            
            # 2. Normalitas Residual (Q-Q Plot)
            stats.probplot(residuals, dist="norm", plot=axes[1,0])
            axes[1,0].set_title('Q-Q Plot Residuals (Weight)')
            
            # 3. Homoskedastisitas
            axes[2,0].scatter(fitted_values, np.sqrt(np.abs(residuals)), alpha=0.6, color='green')
            axes[2,0].set_title('Scale-Location Plot (Weight)')
            axes[2,0].set_xlabel('Fitted Values')
            axes[2,0].set_ylabel('√|Residuals|')
            
            # Uji statistik untuk asumsi
            print("   1. UJI NORMALITAS RESIDUAL (Anderson-Darling):")
            try:
                ad_stat, ad_pvalue = normal_ad(residuals)
                print(f"      - Statistik: {ad_stat:.4f}")
                print(f"      - p-value: {ad_pvalue:.4f}")
                if ad_pvalue > 0.05:
                    print("      - Kesimpulan: Residual berdistribusi normal")
                else:
                    print("      - Kesimpulan: Residual tidak berdistribusi normal")
            except:
                print("      - Uji Anderson-Darling tidak dapat dilakukan")
            
            print("   2. UJI HOMOSKEDASTISITAS (Breusch-Pagan):")
            try:
                bp_stat, bp_pvalue, _, _ = het_breuschpagan(residuals, model_sm.model.exog)
                print(f"      - Statistik: {bp_stat:.4f}")
                print(f"      - p-value: {bp_pvalue:.4f}")
                if bp_pvalue > 0.05:
                    print("      - Kesimpulan: Homoskedastisitas terpenuhi")
                else:
                    print("      - Kesimpulan: Heteroskedastisitas terdeteksi")
            except:
                print("      - Uji Breusch-Pagan tidak dapat dilakukan")
                
            print("   3. UJI INDEPENDENSI (Durbin-Watson):")
            dw_stat = durbin_watson(residuals)
            print(f"      - Statistik Durbin-Watson: {dw_stat:.4f}")
            if 1.5 < dw_stat < 2.5:
                print("      - Kesimpulan: Tidak ada autokorelasi signifikan")
            else:
                print("      - Kesimpulan: Kemungkinan ada autokorelasi")
        
        # Analisis untuk Height
        if 'height' in self.results:
            model_sm = self.results['height']['model_sm']
            residuals = model_sm.resid
            fitted_values = model_sm.fittedvalues
            
            print("\nANALISIS ASUMSI - MODEL USIA → TINGGI BADAN:")
            
            # 1. Linearitas (Residuals vs Fitted)
            axes[0,1].scatter(fitted_values, residuals, alpha=0.6, color='blue')
            axes[0,1].axhline(y=0, color='red', linestyle='--')
            axes[0,1].set_title('Residuals vs Fitted Values (Height)')
            axes[0,1].set_xlabel('Fitted Values')
            axes[0,1].set_ylabel('Residuals')
            
            # 2. Normalitas Residual (Q-Q Plot)
            stats.probplot(residuals, dist="norm", plot=axes[1,1])
            axes[1,1].set_title('Q-Q Plot Residuals (Height)')
            
            # 3. Homoskedastisitas
            axes[2,1].scatter(fitted_values, np.sqrt(np.abs(residuals)), alpha=0.6, color='green')
            axes[2,1].set_title('Scale-Location Plot (Height)')
            axes[2,1].set_xlabel('Fitted Values')
            axes[2,1].set_ylabel('√|Residuals|')
            
            # Uji statistik untuk asumsi
            print("   1. UJI NORMALITAS RESIDUAL (Anderson-Darling):")
            try:
                ad_stat, ad_pvalue = normal_ad(residuals)
                print(f"      - Statistik: {ad_stat:.4f}")
                print(f"      - p-value: {ad_pvalue:.4f}")
                if ad_pvalue > 0.05:
                    print("      - Kesimpulan: Residual berdistribusi normal")
                else:
                    print("      - Kesimpulan: Residual tidak berdistribusi normal")
            except:
                print("      - Uji Anderson-Darling tidak dapat dilakukan")
            
            print("   2. UJI HOMOSKEDASTISITAS (Breusch-Pagan):")
            try:
                bp_stat, bp_pvalue, _, _ = het_breuschpagan(residuals, model_sm.model.exog)
                print(f"      - Statistik: {bp_stat:.4f}")
                print(f"      - p-value: {bp_pvalue:.4f}")
                if bp_pvalue > 0.05:
                    print("      - Kesimpulan: Homoskedastisitas terpenuhi")
                else:
                    print("      - Kesimpulan: Heteroskedastisitas terdeteksi")
            except:
                print("      - Uji Breusch-Pagan tidak dapat dilakukan")
                
            print("   3. UJI INDEPENDENSI (Durbin-Watson):")
            dw_stat = durbin_watson(residuals)
            print(f"      - Statistik Durbin-Watson: {dw_stat:.4f}")
            if 1.5 < dw_stat < 2.5:
                print("      - Kesimpulan: Tidak ada autokorelasi signifikan")
            else:
                print("      - Kesimpulan: Kemungkinan ada autokorelasi")
        
        plt.tight_layout()
        plt.savefig('regression_assumptions.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("\n   → Grafik pemeriksaan asumsi disimpan sebagai 'regression_assumptions.png'")
        
    def visualize_regression(self):
        """
        Visualisasi hasil regresi untuk kedua model.
        """
        fig, axes = plt.subplots(1, 2, figsize=(15, 6))
        fig.suptitle('Visualisasi Hasil Regresi Linear', fontsize=16, fontweight='bold')
        
        # Plot Weight
        if 'weight' in self.results:
            X = self.results['weight']['X'].flatten()
            y = self.results['weight']['y']
            y_pred = self.results['weight']['y_pred']
            model_sm = self.results['weight']['model_sm']
            
            axes[0].scatter(X, y, alpha=0.6, color='lightblue', label='Data Observasi')
            axes[0].plot(X, y_pred, color='red', linewidth=2, label='Garis Regresi')
            
            # Confidence interval
            prediction = model_sm.get_prediction()
            pred_summary = prediction.summary_frame(alpha=0.05)
            axes[0].fill_between(X, pred_summary['mean_ci_lower'], pred_summary['mean_ci_upper'], 
                               alpha=0.2, color='red', label='95% Confidence Interval')
            
            axes[0].set_xlabel('Usia (tahun)')
            axes[0].set_ylabel('Berat Badan (kg)')
            axes[0].set_title(f'Usia vs Berat Badan (R² = {model_sm.rsquared:.3f})')
            axes[0].legend()
            axes[0].grid(True, alpha=0.3)
        
        # Plot Height
        if 'height' in self.results:
            X = self.results['height']['X'].flatten()
            y = self.results['height']['y']
            y_pred = self.results['height']['y_pred']
            model_sm = self.results['height']['model_sm']
            
            axes[1].scatter(X, y, alpha=0.6, color='lightgreen', label='Data Observasi')
            axes[1].plot(X, y_pred, color='red', linewidth=2, label='Garis Regresi')
            
            # Confidence interval
            prediction = model_sm.get_prediction()
            pred_summary = prediction.summary_frame(alpha=0.05)
            axes[1].fill_between(X, pred_summary['mean_ci_lower'], pred_summary['mean_ci_upper'], 
                               alpha=0.2, color='red', label='95% Confidence Interval')
            
            axes[1].set_xlabel('Usia (tahun)')
            axes[1].set_ylabel('Tinggi Badan (m)')
            axes[1].set_title(f'Usia vs Tinggi Badan (R² = {model_sm.rsquared:.3f})')
            axes[1].legend()
            axes[1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('regression_results.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("\n   → Grafik hasil regresi disimpan sebagai 'regression_results.png'")
        
    def summary_and_conclusion(self):
        """
        Ringkasan dan kesimpulan dari seluruh analisis.
        """
        print("\n" + "="*80)
        print("RINGKASAN DAN KESIMPULAN PENELITIAN")
        print("="*80)
        
        print("\nTOPIK PENELITIAN:")
        print("Kaitan antara usia dengan berat dan tinggi badan")
        
        print("\nHIPOTESIS:")
        print("H₀: Usia tidak berpengaruh signifikan terhadap berat dan tinggi badan (β = 0)")
        print("H₁: Usia berpengaruh signifikan terhadap berat dan tinggi badan (β ≠ 0)")
        
        print("\nMETODE ANALISIS:")
        print("1. Regresi Linear Sederhana menggunakan Metode Ordinary Least Squares (OLS)")
        print("2. Uji t untuk signifikansi koefisien regresi")
        print("3. Tingkat signifikansi α = 0.05")
        
        print("\nHASIL ANALISIS:")
        
        # Hasil untuk Weight
        if 'weight' in self.results:
            model_sm = self.results['weight']['model_sm']
            print(f"\n1. MODEL USIA → BERAT BADAN:")
            print(f"   - Koefisien β₁: {model_sm.params[1]:.4f}")
            print(f"   - p-value: {model_sm.pvalues[1]:.6f}")
            print(f"   - R²: {model_sm.rsquared:.4f}")
            if model_sm.pvalues[1] < 0.05:
                print("   - Status: SIGNIFIKAN ✓")
            else:
                print("   - Status: TIDAK SIGNIFIKAN ✗")
        
        # Hasil untuk Height
        if 'height' in self.results:
            model_sm = self.results['height']['model_sm']
            print(f"\n2. MODEL USIA → TINGGI BADAN:")
            print(f"   - Koefisien β₁: {model_sm.params[1]:.6f}")
            print(f"   - p-value: {model_sm.pvalues[1]:.6f}")
            print(f"   - R²: {model_sm.rsquared:.4f}")
            if model_sm.pvalues[1] < 0.05:
                print("   - Status: SIGNIFIKAN ✓")
            else:
                print("   - Status: TIDAK SIGNIFIKAN ✗")
        
        print("\nKESIMPULAN AKHIR:")
        
        # Kesimpulan berdasarkan hasil
        weight_significant = False
        height_significant = False
        
        if 'weight' in self.results:
            weight_significant = self.results['weight']['model_sm'].pvalues[1] < 0.05
            
        if 'height' in self.results:
            height_significant = self.results['height']['model_sm'].pvalues[1] < 0.05
        
        if weight_significant and height_significant:
            print("✓ H₁ DITERIMA: Usia berpengaruh signifikan terhadap KEDUA variabel (berat dan tinggi badan)")
        elif weight_significant or height_significant:
            if weight_significant:
                print("✓ H₁ DITERIMA SEBAGIAN: Usia berpengaruh signifikan terhadap berat badan saja")
            else:
                print("✓ H₁ DITERIMA SEBAGIAN: Usia berpengaruh signifikan terhadap tinggi badan saja")
        else:
            print("✗ H₀ DITERIMA: Usia tidak berpengaruh signifikan terhadap berat maupun tinggi badan")
            
        print("\nIMPLIKASI PRAKTIS:")
        if weight_significant:
            print("- Usia dapat dijadikan prediktor untuk memperkirakan berat badan")
        if height_significant:
            print("- Usia dapat dijadikan prediktor untuk memperkirakan tinggi badan")
        if not (weight_significant or height_significant):
            print("- Variabel lain mungkin lebih berpengaruh terhadap berat dan tinggi badan")
            print("- Perlu penelitian lanjutan dengan variabel tambahan")
            
    def run_complete_analysis(self):
        """
        Menjalankan analisis lengkap secara berurutan.
        """
        print("Memulai Analisis Regresi Linear...")
        print("Dataset: bmi.csv")
        print("Waktu Analisis:", pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S'))
        
        self.explore_data()
        self.regression_age_weight()
        self.regression_age_height()
        self.visualize_regression()
        self.check_assumptions()
        self.summary_and_conclusion()
        
        print("\n" + "="*80)
        print("ANALISIS SELESAI")
        print("="*80)

# EKSEKUSI PROGRAM UTAMA
if __name__ == "__main__":
    # Inisialisasi analisis
    analysis = RegressionAnalysis('bmi.csv')
    
    # Jalankan analisis lengkap
    analysis.run_complete_analysis()