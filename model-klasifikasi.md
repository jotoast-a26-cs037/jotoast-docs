# Model klasifikasi jenis konten (v1)

## Label
| Label | Isi |
|---|---|
| promosi_menu | Mengajak membeli menu yang sudah ada |
| promo_diskon | Diskon, paket hemat, gratis, voucher |
| produk_baru | Pengumuman menu atau varian baru |
| proses_dapur | Proses masak, plating, di balik layar |
| testimoni | Pendapat atau reaksi pelanggan |
| edukasi_tips | Tips dan fakta |
| event_momen | Hari raya, ucapan, acara, jadwal toko |

Aturan: satu teks satu label. Jika ada potongan harga, pilih promo_diskon. Jika menunya baru, pilih produk_baru.

## Data
Format CSV: `text,label,source`. Teks kembar dibuang sebelum evaluasi.
Data saat ini: 84 contoh **sintetis** (12 per kelas), bukan caption asli Jo Toast.

## Perbandingan 2 model (TF-IDF kata + huruf)
| Model | F1-macro (validasi silang 5-fold) |
|---|---|
| Logistic Regression | 0,45 |
| Naive Bayes | 0,42 |

**Target Project Plan 0,75 belum tercapai.** Angka ini hanya uji coba pipeline, bukan hasil akhir.
Langkah berikut: kumpulkan caption asli, beri label, latih ulang, ganti tabel di atas.

## Menjalankan
    pip install -r requirements.txt
    python scripts/train_classifier.py --data data/seed_train.csv
Hasil: `models/classifier.joblib` dan `models/metrics.json`.
