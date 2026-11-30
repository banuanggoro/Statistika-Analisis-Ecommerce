# Harga, Ulasan Produk, dan Gratis Ongkir terhadap Keputusan Pembelian Kebutuhan Kuliah di E-commerce

Tugas akhir mata kuliah Statistika (Project Based Learning), Fakultas Teknik, Universitas Sultan Ageng Tirtayasa, semester Gasal 2026/2027. Kelompok [isi], kelas D26.

## Pertanyaan penelitian

Mahasiswa membeli alat tulis, aksesori laptop, komponen elektronik, dan buku lewat e-commerce. Kami ingin tahu faktor apa yang berkaitan dengan keputusan mereka membeli. Tiga hal yang kami uji:

1. Seberapa murah dan sesuai budget harga barang menurut mahasiswa (X1).
2. Seberapa membantu rating dan ulasan pembeli lain (X2).
3. Seberapa besar gratis ongkir memengaruhi minat membeli (X3).

Ketiganya dibandingkan dengan keputusan pembelian kebutuhan kuliah yang dilaporkan mahasiswa (Y).

Hipotesis yang diuji pada taraf signifikansi 5%:

| Kode | Hipotesis | Uji |
|---|---|---|
| H1 | Harga berpengaruh terhadap keputusan pembelian | uji t |
| H2 | Ulasan produk berpengaruh terhadap keputusan pembelian | uji t |
| H3 | Gratis ongkir berpengaruh terhadap keputusan pembelian | uji t |
| H4 | Ketiganya berpengaruh secara bersama-sama | uji F |

## Data

Data dikumpulkan lewat kuesioner online (Google Form) pada 24 sampai 27 November 2026. Sebanyak 91 respons masuk. Satu responden menyatakan bukan mahasiswa Fakultas Teknik sehingga dikeluarkan, dan **90 responden dianalisis**. Tidak ada sel kosong.

Profil responden: 95,6% angkatan 2026 (angkatan 2025 sebanyak 3,3% dan 2024 sebanyak 1,1%). Dari sisi program studi, 44,4% Informatika, disusul Teknik Industri (11,1%), Teknik Kimia (10,0%), Teknik Sipil (8,9%), Teknik Elektro (7,8%), Statistika (7,8%), Teknik Mesin (5,6%), dan Teknik Metalurgi (4,4%). E-commerce yang paling sering dipakai adalah Shopee (64,4%), TikTok Shop (22,2%), Tokopedia (11,1%), dan Lazada (2,2%).

Kuesioner berisi 9 pernyataan berskala 1 (sangat tidak setuju) sampai 5 (sangat setuju). Skor variabel adalah rata-rata butirnya. Teks lengkap ada di `kuesioner.pdf`.

| Variabel | Butir | Pernyataan |
|---|---|---|
| X1 Harga | X1_1 | Harga kebutuhan kuliah di aplikasi ini lebih murah dibanding toko lain. |
| | X1_2 | Harga produk kebutuhan kuliah di aplikasi ini sesuai dengan budget saya. |
| X2 Ulasan produk | X2_1 | Rating dan ulasan pembeli lain membantu saya menilai kualitas produk. |
| | X2_2 | Foto dan video di ulasan membuat saya lebih yakin dengan produknya. |
| X3 Gratis ongkir | X3_1 | Saya lebih memilih toko yang menawarkan gratis ongkir. |
| | X3_2 | Gratis ongkir membuat saya lebih tertarik membeli kebutuhan kuliah. |
| Y Keputusan pembelian | Y_1 | Saya memutuskan membeli setelah mempertimbangkan penawaran yang ada. |
| | Y_2 | Saya yakin dengan keputusan membeli kebutuhan kuliah di aplikasi ini. |
| | Y_3 | Barang yang datang sesuai dengan harapan saya. |

## Metode

Analisis dilakukan dengan Python 3.12 (numpy 2.5, pandas 3.0, scipy 1.18, matplotlib 3.11). Urutannya:

1. Statistika deskriptif dan korelasi Pearson.
2. Uji validitas dengan korelasi Pearson butir terhadap skor total variabelnya, dilengkapi korelasi terkoreksi (butir terhadap butir lain pada variabel yang sama). Butir valid bila r hitung lebih besar dari r tabel.
3. Uji reliabilitas dengan Cronbach's alpha (batas 0,70). Untuk variabel dengan dua butir ditambahkan korelasi antar-butir dan Spearman-Brown.
4. Regresi linear berganda dengan metode kuadrat terkecil, diuji dengan uji F, uji t, R², dan R² yang disesuaikan.
5. Uji asumsi klasik: Shapiro-Wilk (normalitas residual), Breusch-Pagan (heteroskedastisitas), Breusch-Godfrey orde 1 dan Durbin-Watson (autokorelasi), RESET (spesifikasi model), dan VIF (multikolinearitas). Outlier dicari lewat residual terstudentisasi yang melebihi 3 dan jarak Cook.
6. Uji ketahanan: regresi diulang tanpa responden yang menjawab semua butir sama, dan dengan Y yang hanya dibentuk dari Y_1 dan Y_2.

Uji asumsi dihitung langsung dengan numpy dan scipy (tanpa statsmodels), mengikuti definisi fungsi `bptest`, `bgtest`, dan `resettest` di R. Keluarannya belum dibandingkan langsung dengan keluaran R.

## Hasil

**Kualitas kuesioner.** Semua 9 butir valid. Korelasi butir-total 0,65 sampai 0,91 dan korelasi terkoreksi 0,28 sampai 0,63, di atas r tabel 0,207 (n = 90, db = 88), semua p < 0,001. Reliabilitas: alpha X1 = 0,678, X2 = 0,771, X3 = 0,625, dan Y = 0,568. Variabel Y berada di bawah batas 0,70, sedangkan alpha seluruh 9 butir = 0,771.

**Skor variabel (skala 1 sampai 5).**

| Variabel | Rata-rata | SD |
|---|---:|---:|
| Harga (X1) | 3,77 | 0,65 |
| Ulasan produk (X2) | 4,21 | 0,73 |
| Gratis ongkir (X3) | 4,27 | 0,68 |
| Keputusan pembelian (Y) | 4,02 | 0,54 |

**Model regresi (n = 90).** Model signifikan secara simultan, F(3, 86) = 9,00; p < 0,001; R² = 0,239; R² adj. = 0,212.

| Variabel | B | SE | t | p | Beta |
|---|---:|---:|---:|---:|---:|
| Konstanta | 1,974 | 0,405 | 4,88 | < 0,001 | |
| Harga (X1) | 0,114 | 0,084 | 1,35 | 0,180 | 0,137 |
| Ulasan produk (X2) | 0,167 | 0,076 | 2,21 | 0,029 | 0,230 |
| Gratis ongkir (X3) | 0,214 | 0,085 | 2,51 | 0,014 | 0,272 |

Variabel dependen: skor keputusan pembelian. Dengan hasil ini H2, H3, dan H4 didukung data, sedangkan H1 tidak. Ulasan produk dan gratis ongkir berhubungan positif dengan keputusan pembelian, dan gratis ongkir memiliki koefisien terbesar. Pengaruh harga tidak signifikan.

**Asumsi klasik.** Normalitas residual terpenuhi (Shapiro-Wilk W = 0,975; p = 0,074, mendekati batas). Heteroskedastisitas tidak ditemukan (Breusch-Pagan p = 0,571). Autokorelasi tidak ditemukan (Breusch-Godfrey p = 0,973; Durbin-Watson = 1,968). Multikolinearitas tidak ada (VIF 1,17 sampai 1,32). Tidak ada outlier berdasarkan residual terstudentisasi. **Uji RESET tidak terpenuhi** (F(2, 84) = 4,141; p = 0,019), artinya bentuk model linear belum sepenuhnya pas.

**Uji ketahanan.** Hasilnya sensitif terhadap pilihan analisis:

| Skenario | R² | Harga | Ulasan | Gratis ongkir |
|---|---:|---:|---:|---:|
| Semua responden (utama, n = 90) | 0,239 | p = 0,180 | p = 0,029 | p = 0,014 |
| Tanpa 6 responden berjawaban seragam (n = 84) | 0,111 | p = 0,698 | p = 0,123 | p = 0,057 |
| Y dari Y_1 dan Y_2 saja (n = 90) | 0,294 | p = 0,015 | p = 0,012 | p = 0,033 |

Karena itu temuan ulasan dan gratis ongkir sebaiknya dibaca hati-hati. Analisis utama memakai semua 90 responden dan ketiga butir Y sesuai rancangan kuesioner, dan dua skenario lain dilaporkan apa adanya.

**Evaluasi model.** RMSE = 0,464 pada seluruh data. Data tidak dibagi menjadi data latih dan data uji karena sampel hanya 90, jadi angka ini bukan RMSE data uji.

## Keterbatasan

- Sampel tidak merata. Hampir semua responden angkatan 2026 dan hampir separuhnya dari Informatika, jadi hasil belum tentu berlaku untuk seluruh mahasiswa Teknik.
- Responden dijaring lewat penyebaran form, bukan pengambilan sampel acak.
- Semua variabel berupa persepsi yang dilaporkan sendiri, dan diisi oleh responden yang sama dalam satu kuesioner, sehingga sebagian hubungan bisa muncul karena cara menjawab.
- Data survei satu waktu, jadi yang ditemukan adalah hubungan, bukan sebab-akibat.
- Model hanya menjelaskan sekitar 24% variasi keputusan pembelian.
- Reliabilitas variabel Y rendah (alpha = 0,568), dan X1 serta X3 hanya tergolong cukup. Tiap variabel hanya diukur dengan dua atau tiga butir.
- Butir Y_3 ("barang yang datang sesuai dengan harapan") lebih menggambarkan pengalaman setelah membeli daripada keputusan membeli.
- Enam responden menjawab sama pada seluruh butir, dan tanpa mereka hasilnya tidak lagi signifikan.
- Skor rata-rata butir Likert diperlakukan sebagai data interval, praktik yang umum tetapi tetap sebuah asumsi.
- Uji autokorelasi memakai urutan waktu pengisian, yang tidak bermakna kuat pada data survei seperti ini.
- Uji RESET tidak terpenuhi, jadi spesifikasi model linear perlu dipertimbangkan ulang pada penelitian lanjutan.

## Isi repositori

```text
.
├── README.md
├── kuesioner.pdf                # kuesioner yang disebarkan
├── Jawaban_Responden_.csv       # data mentah dari Google Form (tanpa email)
├── analisis_ecommerce.py        # kode analisis
└── hasil/
    ├── data_bersih.csv          # data yang sudah dirapikan (skor 1-5)
    ├── hasil_analisis.txt       # keluaran lengkap analisis
    ├── gambar1_koefisien.png
    └── gambar2_aktual_vs_prediksi.png
```

Kolom `data_bersih.csv`: tiga kolom profil responden (prodi, angkatan, ecommerce) dan 9 kolom butir (X1_1 sampai Y_3).

## Cara menjalankan ulang

Dibutuhkan Python 3 dengan paket numpy, pandas, scipy, dan matplotlib:

```bash
pip install numpy pandas scipy matplotlib
```

Unduh repositori ini, buka terminal di foldernya, lalu jalankan:

```bash
python analisis_ecommerce.py Jawaban_Responden_.csv hasil
```

Argumen pertama adalah file data mentah dan argumen kedua adalah folder keluaran (folder `hasil` harus sudah ada). Skrip membaca file mentah Google Form, bukan `data_bersih.csv`. Keluarannya muncul di konsol dan di folder `hasil/`.

Angka yang harus sama dengan tabel di atas: n = 90, F(3, 86) = 9,00, R² = 0,239, dan RMSE = 0,464.

## Anggota kelompok

| Nama | NIM |
|---|---|
| Banu Anggoro | 3337260157 |
| Safian Anjun Musthafa rafif | 3337260094 |
| Jamiatul Khaer | 3337260151 |
| Rohmatul Adawiyah | 3337260040 |
| Widia Ningsih | 3337260026 |
| [isi] | [isi] |

Dosen pengampu: Ferdian Bangkit Wijaya, S.Stat., M.Si. dan Miftahus Sholihin, M.Si.
