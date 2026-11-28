# -*- coding: utf-8 -*-
"""
Analisis PBL Statistika - Keputusan Pembelian Kebutuhan Kuliah di E-commerce
Mahasiswa Fakultas Teknik Untirta

Variabel:
  X1 = Harga               (2 item)
  X2 = Ulasan produk       (2 item)
  X3 = Gratis ongkir       (2 item)
  Y  = Keputusan pembelian (3 item)

Hanya memakai numpy, scipy, pandas, matplotlib.
Jalankan: python analisis_ecommerce.py
"""
import sys
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

INPUT = sys.argv[1] if len(sys.argv) > 1 else "Jawaban_Responden_.csv"
OUT_DIR = sys.argv[2] if len(sys.argv) > 2 else "."
ALPHA = 0.05

out_lines = []
def P(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    out_lines.append(s)

def pfmt(p):
    return "< 0,001" if p < 0.001 else f"{p:.3f}".replace(".", ",")

def f2(x, d=2):
    return f"{x:.{d}f}".replace(".", ",")

# ------------------------------------------------------------------
# 1. Muat dan rapikan data
# ------------------------------------------------------------------
raw = pd.read_csv(INPUT)
raw.columns = [c.strip() for c in raw.columns]
n_raw = len(raw)

col_filter = raw.columns[1]
raw = raw[raw[col_filter].str.strip() == "Ya"].copy()
n_ft = len(raw)

likert = {"Sangat Tidak Setuju": 1, "Tidak Setuju": 2, "Netral": 3,
          "Setuju": 4, "Sangat Setuju": 5}

item_cols = {
    "X1_1": "Harga kebutuhan kuliah di aplikasi ini lebih murah dibanding toko lain.",
    "X1_2": "Harga produk kebutuhan kuliah di aplikasi ini sesuai dengan budget saya.",
    "X2_1": "Rating dan ulasan pembeli lain membantu saya menilai kualitas produk.",
    "X2_2": "Foto dan video di ulasan membuat saya lebih yakin dengan produknya.",
    "X3_1": "Saya lebih memilih toko yang menawarkan gratis ongkir.",
    "X3_2": "Gratis ongkir membuat saya lebih tertarik membeli kebutuhan kuliah.",
    "Y_1": "Saya memutuskan membeli setelah mempertimbangkan penawaran yang ada.",
    "Y_2": "Saya yakin dengan keputusan membeli kebutuhan kuliah di aplikasi ini.",
    "Y_3": "Barang yang datang sesuai dengan harapan saya",
}
df = pd.DataFrame()
df["prodi"] = raw["Program Studi"].values
df["angkatan"] = raw["Angkatan"].astype(int).values
df["ecommerce"] = raw[raw.columns[4]].str.strip().replace({"Tiktok Shop": "TikTok Shop"}).values
for k, v in item_cols.items():
    df[k] = raw[v].map(likert).values
assert df.isna().sum().sum() == 0, "Ada data kosong / label tidak dikenali"
df.to_csv(f"{OUT_DIR}/data_bersih.csv", index=False)

n = len(df)
groups = {"X1": ["X1_1", "X1_2"], "X2": ["X2_1", "X2_2"],
          "X3": ["X3_1", "X3_2"], "Y": ["Y_1", "Y_2", "Y_3"]}
names = {"X1": "Harga", "X2": "Ulasan produk", "X3": "Gratis ongkir",
         "Y": "Keputusan pembelian"}

# ------------------------------------------------------------------
# 2. Deskriptif
# ------------------------------------------------------------------
P("=" * 70)
P("1. DESKRIPTIF")
P("=" * 70)
P(f"Responden masuk: {n_raw}; bukan mahasiswa Teknik (dikeluarkan): {n_raw - n_ft}; dianalisis: n = {n}")
for c in ["prodi", "angkatan", "ecommerce"]:
    P(f"\n{c}:")
    vc = df[c].value_counts()
    for k, v in vc.items():
        P(f"  {k}: {v} ({v / n * 100:.1f}%)")

for g, cols in groups.items():
    df[g] = df[cols].mean(axis=1)

def kategori(m):
    if m <= 1.80: return "sangat rendah"
    if m <= 2.60: return "rendah"
    if m <= 3.40: return "sedang"
    if m <= 4.20: return "tinggi"
    return "sangat tinggi"

P("\nSkor rata-rata variabel (skala 1-5):")
for g in ["X1", "X2", "X3", "Y"]:
    m, s = df[g].mean(), df[g].std(ddof=1)
    P(f"  {g} {names[g]}: M = {f2(m)}; SD = {f2(s)} ({kategori(m)})")

P("\nRata-rata per item:")
for k in item_cols:
    P(f"  {k}: M = {f2(df[k].mean())}; SD = {f2(df[k].std(ddof=1))}")

# ------------------------------------------------------------------
# 3. Validitas dan reliabilitas
# ------------------------------------------------------------------
P("\n" + "=" * 70)
P("2. UJI VALIDITAS DAN RELIABILITAS")
P("=" * 70)
df_dof = n - 2
t_crit = stats.t.ppf(1 - ALPHA / 2, df_dof)
r_tabel = t_crit / np.sqrt(df_dof + t_crit ** 2)
P(f"r tabel (n = {n}, db = {df_dof}, alfa = 0,05, dua sisi) = {f2(r_tabel, 3)}")
P("r hitung = korelasi Pearson item dengan skor total variabelnya.")
P("r terkoreksi = korelasi item dengan skor item lain pada variabel yang sama.\n")

valid_rows = []
for g, cols in groups.items():
    total = df[cols].sum(axis=1)
    for c in cols:
        r, p = stats.pearsonr(df[c], total)
        others = [x for x in cols if x != c]
        r_c, _ = stats.pearsonr(df[c], df[others].sum(axis=1))
        status = "valid" if r > r_tabel else "tidak valid"
        valid_rows.append((c, r, p, r_c, status))
        P(f"  {c}: r = {f2(r, 3)}; p {pfmt(p)}; r terkoreksi = {f2(r_c, 3)} -> {status}")

def cronbach(d):
    k = d.shape[1]
    var_items = d.var(axis=0, ddof=1).sum()
    var_total = d.sum(axis=1).var(ddof=1)
    return k / (k - 1) * (1 - var_items / var_total)

P("\nReliabilitas (Cronbach's Alpha):")
alphas = {}
for g, cols in groups.items():
    a = cronbach(df[cols])
    alphas[g] = a
    ket = "reliabel" if a >= 0.7 else ("cukup (>= 0,6)" if a >= 0.6 else "kurang reliabel")
    extra = ""
    if len(cols) == 2:
        r12 = df[cols[0]].corr(df[cols[1]])
        sb = 2 * r12 / (1 + r12)
        extra = f"; r antar-item = {f2(r12, 3)}; Spearman-Brown = {f2(sb, 3)}"
    P(f"  {g} {names[g]} ({len(cols)} item): alpha = {f2(a, 3)} -> {ket}{extra}")
all_items = [c for cols in groups.values() for c in cols]
P(f"  Seluruh 9 item: alpha = {f2(cronbach(df[all_items]), 3)}")

# ------------------------------------------------------------------
# 4. Kualitas data
# ------------------------------------------------------------------
P("\n" + "=" * 70)
P("3. KUALITAS DATA")
P("=" * 70)
dup = df[item_cols.keys()].duplicated(keep=False).sum()
P(f"Responden dengan pola jawaban identik: {dup} baris")
sl = (df[list(item_cols.keys())].nunique(axis=1) == 1).sum()
P(f"Responden yang menjawab semua item sama (straight-lining): {sl}")
P(f"Angkatan 2026 = {(df['angkatan'] == 2026).sum()} dari {n} responden ({(df['angkatan'] == 2026).mean() * 100:.1f}%) -> sampel condong ke satu angkatan")
P(f"Informatika = {(df['prodi'] == 'Informatika').sum()} dari {n} responden ({(df['prodi'] == 'Informatika').mean() * 100:.1f}%) -> sampel condong ke satu prodi")

# ------------------------------------------------------------------
# 5. Regresi linear berganda
# ------------------------------------------------------------------
P("\n" + "=" * 70)
P("4. REGRESI LINEAR BERGANDA")
P("=" * 70)
Xv = df[["X1", "X2", "X3"]].values
y = df["Y"].values
X = np.column_stack([np.ones(n), Xv])
k = Xv.shape[1]
dof = n - k - 1

beta = np.linalg.lstsq(X, y, rcond=None)[0]
fitted = X @ beta
resid = y - fitted
rss = (resid ** 2).sum()
tss = ((y - y.mean()) ** 2).sum()
r2 = 1 - rss / tss
r2adj = 1 - (1 - r2) * (n - 1) / dof
s2 = rss / dof
cov = s2 * np.linalg.inv(X.T @ X)
se = np.sqrt(np.diag(cov))
tval = beta / se
pval = 2 * stats.t.sf(np.abs(tval), dof)
Fval = (r2 / k) / ((1 - r2) / dof)
pF = stats.f.sf(Fval, k, dof)
tcrit = stats.t.ppf(1 - ALPHA / 2, dof)
ci = np.column_stack([beta - tcrit * se, beta + tcrit * se])
sd_y = y.std(ddof=1)
beta_std = np.array([beta[i + 1] * Xv[:, i].std(ddof=1) / sd_y for i in range(k)])
rmse = np.sqrt(rss / n)

labels = ["Konstanta", "Harga (X1)", "Ulasan produk (X2)", "Gratis ongkir (X3)"]
P(f"Uji F (simultan): F({k}, {dof}) = {f2(Fval)}; p {pfmt(pF)}")
P(f"R2 = {f2(r2, 3)}; R2 adj. = {f2(r2adj, 3)}; RMSE = {f2(rmse, 3)}\n")
P("Variabel               B      SE     t       p        95% CI            Beta")
for i, lab in enumerate(labels):
    b_std = "" if i == 0 else f2(beta_std[i - 1], 3)
    P(f"{lab:<20} {f2(beta[i], 3):>7} {f2(se[i], 3):>7} {f2(tval[i]):>7} {pfmt(pval[i]):>8}  [{f2(ci[i, 0], 3)}; {f2(ci[i, 1], 3)}]  {b_std}")
P("\nPersamaan: Y = " + " + ".join([f"{f2(beta[0], 3)}"] + [f"{f2(beta[i + 1], 3)}*X{i + 1}" for i in range(k)]))

# ------------------------------------------------------------------
# 6. Uji asumsi klasik
# ------------------------------------------------------------------
P("\n" + "=" * 70)
P("5. UJI ASUMSI KLASIK")
P("=" * 70)

def r2_of(yy, XX):
    b = np.linalg.lstsq(XX, yy, rcond=None)[0]
    e = yy - XX @ b
    return 1 - (e ** 2).sum() / ((yy - yy.mean()) ** 2).sum(), (e ** 2).sum()

# Normalitas
W, p_sw = stats.shapiro(resid)
P(f"Normalitas residual (Shapiro-Wilk): W = {f2(W, 3)}; p {pfmt(p_sw)} -> {'terpenuhi' if p_sw > ALPHA else 'TIDAK terpenuhi'}")

# Heteroskedastisitas (Breusch-Pagan, varian Koenker seperti bptest di R)
r2_bp, _ = r2_of(resid ** 2, X)
LM_bp = n * r2_bp
p_bp = stats.chi2.sf(LM_bp, k)
P(f"Heteroskedastisitas (Breusch-Pagan): BP({k}) = {f2(LM_bp, 3)}; p {pfmt(p_bp)} -> {'terpenuhi' if p_bp > ALPHA else 'TIDAK terpenuhi'}")

# Autokorelasi (Breusch-Godfrey orde 1, urutan = waktu pengisian)
lag = np.concatenate([[0.0], resid[:-1]])
Xbg = np.column_stack([X, lag])
r2_bg, _ = r2_of(resid, Xbg)
LM_bg = n * r2_bg
p_bg = stats.chi2.sf(LM_bg, 1)
dw = ((np.diff(resid)) ** 2).sum() / (resid ** 2).sum()
P(f"Autokorelasi (Breusch-Godfrey, orde 1): LM(1) = {f2(LM_bg, 3)}; p {pfmt(p_bg)} -> {'terpenuhi' if p_bg > ALPHA else 'TIDAK terpenuhi'}  (Durbin-Watson = {f2(dw, 3)})")

# RESET (pangkat 2 dan 3 dari nilai prediksi)
Xr = np.column_stack([X, fitted ** 2, fitted ** 3])
_, rss_u = r2_of(y, Xr)
F_reset = ((rss - rss_u) / 2) / (rss_u / (n - k - 1 - 2))
p_reset = stats.f.sf(F_reset, 2, n - k - 3)
P(f"Spesifikasi model (RESET): F(2, {n - k - 3}) = {f2(F_reset, 3)}; p {pfmt(p_reset)} -> {'terpenuhi' if p_reset > ALPHA else 'TIDAK terpenuhi'}")

# Multikolinearitas (VIF)
P("Multikolinearitas (VIF):")
vifs = []
for i in range(k):
    others = np.delete(Xv, i, axis=1)
    Xo = np.column_stack([np.ones(n), others])
    r2_i, _ = r2_of(Xv[:, i], Xo)
    v = 1 / (1 - r2_i)
    vifs.append(v)
    P(f"  X{i + 1}: VIF = {f2(v, 3)}")
P(f"  -> {'terpenuhi (semua VIF < 10)' if max(vifs) < 10 else 'TIDAK terpenuhi'}{' (waspada, > 5)' if 5 < max(vifs) < 10 else ''}")

# Outlier / pengaruh
h = np.einsum("ij,jk,ik->i", X, np.linalg.inv(X.T @ X), X)
stud = resid / np.sqrt(s2 * (1 - h))
cook = stud ** 2 / (k + 1) * h / (1 - h)
P(f"\nOutlier: |residual terstudentisasi| > 3 = {(np.abs(stud) > 3).sum()} data; Cook's D > 4/n = {(cook > 4 / n).sum()} data; maks Cook's D = {f2(cook.max(), 3)}")

# Korelasi
P("\nMatriks korelasi Pearson (skor variabel):")
P(df[["X1", "X2", "X3", "Y"]].corr().round(3).to_string())

# ------------------------------------------------------------------
# 7. Uji ketahanan (robustness)
# ------------------------------------------------------------------
P("\n" + "=" * 70)
P("6. UJI KETAHANAN HASIL")
P("=" * 70)
def fit_simple(d):
    Xd = np.column_stack([np.ones(len(d)), d[["X1", "X2", "X3"]].values])
    yd = d["Y"].values
    b = np.linalg.lstsq(Xd, yd, rcond=None)[0]
    e = yd - Xd @ b
    dof_d = len(d) - 4
    s2_d = (e ** 2).sum() / dof_d
    se_d = np.sqrt(np.diag(s2_d * np.linalg.inv(Xd.T @ Xd)))
    p_d = 2 * stats.t.sf(np.abs(b / se_d), dof_d)
    r2_d = 1 - (e ** 2).sum() / ((yd - yd.mean()) ** 2).sum()
    return b, p_d, r2_d

mask = ~(df[list(item_cols.keys())].nunique(axis=1) == 1)
b2, p2, r22 = fit_simple(df[mask])
P(f"Tanpa {int((~mask).sum())} responden straight-lining (n = {int(mask.sum())}): R2 = {f2(r22, 3)}")
for i, lab in enumerate(labels[1:], start=1):
    P(f"  {lab}: B = {f2(b2[i], 3)}; p {pfmt(p2[i])}")

# Regresi dengan Y dari 2 item pertama saja (tanpa Y_3)
d3 = df.copy()
d3["Y"] = d3[["Y_1", "Y_2"]].mean(axis=1)
b3, p3, r23 = fit_simple(d3)
P(f"Dengan Y hanya dari Y_1 dan Y_2 (tanpa Y_3): R2 = {f2(r23, 3)}")
for i, lab in enumerate(labels[1:], start=1):
    P(f"  {lab}: B = {f2(b3[i], 3)}; p {pfmt(p3[i])}")

# ------------------------------------------------------------------
# 8. Grafik untuk poster
# ------------------------------------------------------------------
NAVY, MAROON, GREY = "#0B2B6B", "#7B2D3A", "#555555"
plt.rcParams.update({"font.size": 12, "axes.spines.top": False, "axes.spines.right": False})

# Gambar 1: koefisien regresi + 95% CI
fig, ax = plt.subplots(figsize=(6, 4), dpi=300)
lab_short = ["Harga", "Ulasan produk", "Gratis ongkir"]
bx = beta[1:]
err = np.array([bx - ci[1:, 0], ci[1:, 1] - bx])
colors = [NAVY if pval[i + 1] < ALPHA else "#9AA5B8" for i in range(k)]
ax.barh(lab_short[::-1], bx[::-1], xerr=err[:, ::-1], color=colors[::-1],
        ecolor=GREY, capsize=4, height=0.55)
ax.axvline(0, color="black", lw=0.8)
ax.set_xlabel("Koefisien regresi (B), skala 1-5, dengan 95% CI")
for i, v in enumerate(bx[::-1]):
    ax.text(max(v, 0) + err[1, ::-1][i] + 0.02, i, f"B = {f2(v, 2)}", va="center", fontsize=11)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/gambar1_koefisien.png")
plt.close(fig)

# Gambar 2: aktual vs prediksi
fig, ax = plt.subplots(figsize=(5, 4.5), dpi=300)
rng = np.random.default_rng(1)
jit = lambda a: a + rng.normal(0, 0.012, len(a))
ax.scatter(jit(fitted), jit(y), s=28, color=NAVY, alpha=0.7)
lo, hi = min(fitted.min(), y.min()) - 0.1, max(fitted.max(), y.max()) + 0.1
ax.plot([lo, hi], [lo, hi], color=MAROON, lw=2)
ax.set_xlim(lo, hi); ax.set_ylim(lo, hi)
ax.set_xlabel("Prediksi model (skor 1-5)")
ax.set_ylabel("Aktual (skor 1-5)")
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/gambar2_aktual_vs_prediksi.png")
plt.close(fig)

with open(f"{OUT_DIR}/hasil_analisis.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(out_lines))
