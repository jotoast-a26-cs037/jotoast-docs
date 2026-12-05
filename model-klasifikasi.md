# Model Klasifikasi Jenis Konten (v2)

Dokumen ini menjelaskan model di endpoint `POST /classify` pada repo `jotoast-ai-service`. Versi ini menggantikan v1 (7 jenis, 84 data buatan, F1-macro 0,45).

## Fungsi
Menebak jenis konten dari sebuah teks (nama produk, deskripsi, atau caption). Hasilnya `label` dan `confidence`. Kalau model gagal dimuat atau teks kosong, layanan mengembalikan label cadangan `menu_produk` dengan `confidence` 0.

## Jenis konten
Ada 4 jenis. Jenis ini disusun dari caption asli Instagram dan TikTok Jo Toast.

| Jenis | Isi | Contoh |
|---|---|---|
| `menu_produk` | menu, harga, produk baru | "Es teh Jotoast bukan kaleng-kaleng" |
| `promo` | diskon, gratis, bonus dengan syarat | "beli 2 es teh gratis 1" |
| `info_operasional` | lokasi, jam buka, libur, loker | "Jotoast buka lagi minggu 8 Februari" |
| `momen_ajakan` | ucapan hari raya, ajakan mampir, suasana | "Minal Aidzin Wal Faidzin" |

### Perubahan dari 7 jenis ke 4 jenis
Rencana awal memakai 7 jenis: `promosi_menu`, `promo_diskon`, `produk_baru`, `proses_dapur`, `testimoni`, `edukasi_tips`, `event_momen`. Tiga jenis (`proses_dapur`, `testimoni`, `edukasi_tips`) tidak punya satu pun contoh di caption asli. `promosi_menu` dan `produk_baru` digabung menjadi `menu_produk`, dan `event_momen` digabung dengan ajakan menjadi `momen_ajakan`. Alasan penggabungan: jumlah caption unik hanya 38, tidak cukup untuk 7 jenis.

## Data
| Sumber | Jumlah | Fungsi |
|---|---|---|
| Caption asli Instagram dan TikTok Jo Toast | 38 unik | melatih dan menguji |
| Data sintetis (ditulis dengan bantuan AI) | 60 | hanya melatih |

Jumlah per jenis pada data asli: `menu_produk` 12, `info_operasional` 11, `momen_ajakan` 9, `promo` 6.

Catatan pengolahan:
- TikTok memuat 39 caption, tetapi 38 di antaranya identik. Hanya satu yang dipakai.
- Satu caption Instagram yang hanya berisi hashtag dibuang. Hashtag pada caption lain dihapus.
- Label caption asli diberikan dengan bantuan AI. Status pengecekan oleh tim: **belum dikonfirmasi** (ubah baris ini setelah tim mengecek).
- Data sintetis ditulis setelah caption asli terlihat, jadi sebagian polanya meniru caption asli. Ini bisa membuat skor lebih tinggi dari kondisi nyata.
- Data sintetis yang teksnya sama dengan caption asli dibuang dari data latih.

## Metode
- Fitur: TF-IDF kata (1-2 gram) digabung TF-IDF huruf (3-5 gram).
- Dua model dibandingkan: Logistic Regression (C=10) dan Naive Bayes (alpha=0,3).
- Evaluasi: validasi silang stratified 5-fold, diulang 5 kali dengan pembagian acak berbeda. **Skor dihitung hanya pada caption asli.** Data sintetis selalu ikut melatih dan tidak pernah dipakai sebagai data uji.
- Model terpilih dilatih ulang dengan seluruh data (asli ditambah sintetis) dan disimpan ke `models/classifier.joblib`.

## Hasil
Target Project Plan: F1-macro 0,75.

| Model | F1-macro rata-rata | Terendah | Tertinggi |
|---|---|---|---|
| Logistic Regression + data sintetis (**dipilih**) | **0,80** | 0,77 | 0,84 |
| Naive Bayes + data sintetis | 0,77 | 0,75 | 0,78 |
| Logistic Regression, hanya data asli | 0,57 | 0,47 | 0,67 |
| Naive Bayes, hanya data asli | 0,68 | 0,54 | 0,76 |

Detail per jenis dari satu ulangan (F1-macro ulangan itu 0,84, lebih tinggi dari rata-rata 0,80):

| Jenis | Precision | Recall | F1 | Jumlah |
|---|---|---|---|---|
| `info_operasional` | 0,85 | 1,00 | 0,92 | 11 |
| `menu_produk` | 0,83 | 0,83 | 0,83 | 12 |
| `momen_ajakan` | 0,75 | 0,67 | 0,71 | 9 |
| `promo` | 1,00 | 0,83 | 0,91 | 6 |

Confusion matrix (baris = jenis sebenarnya, kolom = tebakan, urutan: info_operasional, menu_produk, momen_ajakan, promo):

```
[[11,  0, 0, 0],
 [ 0, 10, 2, 0],
 [ 1,  2, 6, 0],
 [ 1,  0, 0, 5]]
```

Kesalahan terbanyak terjadi antara `menu_produk` dan `momen_ajakan`.

## Keterbatasan
1. **Data asli hanya 38 caption.** Jenis `promo` hanya 6, sehingga skor berubah cukup jauh antar pembagian data (rentang 0,77-0,84 pada model terpilih).
2. **Data sintetis meniru sebagian pola caption asli**, sehingga skor 0,80 cenderung optimis. Tanpa data sintetis, skornya 0,57-0,68.
3. **Label belum diverifikasi penuh oleh tim.**
4. Satu caption Jo Toast bisa termasuk lebih dari satu jenis (misalnya ucapan Ramadhan yang memuat info libur). Model hanya memilih satu.
5. Jenis `proses_dapur`, `testimoni`, dan `edukasi_tips` tidak bisa dikenali karena tidak ada contoh aslinya.
6. Daftar menu pada data sintetis mengikuti daftar menu terbaru (33 pilihan). Jika menu berubah, data sintetis perlu diperbarui.

Kesimpulan: model sudah berjalan dan skor pada data uji terbatas berada di atas target 0,75, tetapi angka ini belum cukup kuat untuk dianggap pasti. Langkah berikutnya adalah menambah caption asli dan memverifikasi label.

## Cara melatih ulang
```
python scripts/train_real.py
```
Skrip membaca `data/caption_asli_berlabel.csv` dan `data/seed_train_v2_4kelas.csv`, lalu menulis `models/classifier.joblib` dan `models/metrics.json`. Berkas `classifier.joblib` tidak ada di GitHub, jadi perintah ini harus dijalankan lagi di server saat deploy. Jika terlewat, layanan mengembalikan label cadangan.