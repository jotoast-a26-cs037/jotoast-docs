# Hasil Analisis Data Jo Toast

Kode: `analisis/analisis_jotoast.py`. Tabel pendukung: `analisis/q1_menu.csv`, `analisis/q3_tiktok_bersih.csv`.

## Sumber data
| Data | Isi | Periode |
|---|---|---|
| `detail_transaksi.csv` | Transaksi kasir, 3.457 transaksi | 1 Sep - 31 Okt 2026 (56 hari) |
| `menu.csv` | 52 menu dengan HPP dan harga jual | - |
| `Overview.csv` | Insight TikTok harian, 365 hari | 23 Nov 2025 - 22 Nov 2026 (asumsi tahun) |

## Pembersihan data
- 3 baris transaksi rusak (menu, qty, dan subtotal kosong) dibuang.
- Omzet dihitung dari subtotal per item, bukan dari kolom `total`, karena `total` diulang di tiap baris transaksi.
- Tanggal TikTok berformat nama bulan Indonesia tanpa tahun, lalu diubah ke tanggal sungguhan. Tahun diasumsikan (perlu konfirmasi pemilik).
- Komentar TikTok bernilai negatif (anomali) diubah menjadi 0.

Ringkasan: omzet Rp53,9 juta, laba kotor (omzet dikurangi HPP) Rp19,4 juta, rata-rata 62 transaksi per hari.

## Pertanyaan 1: Menu apa yang paling laku dan paling menguntungkan?
| Menu | Porsi | Laba | Margin |
|---|---|---|---|
| Chicken Pop (LH) | 1.027 | Rp3,59 juta | 35% |
| Chicken Pop Korek | 527 | Rp2,37 juta | 37,5% |
| Beef And Chesee | 550 | Rp2,09 juta | 38% |
| Mix (LH) | 173 | Rp1,18 juta | 45% |
| Saussage And Chesee | 249 | Rp1,12 juta | 37,5% |

- Chicken Pop Lada Hitam terlaris dan paling besar labanya (sekitar 18% dari total laba).
- Margin tertinggi: Mix Korek (46,5%) dan Mix (LH) (45%), tetapi porsinya masih kecil.
- Per kategori, laba Rice Bowl Rp10,9 juta, Toast Rp7,8 juta, Coffee Rp0,7 juta.

**Rekomendasi:** jadikan Chicken Pop Lada Hitam sebagai menu andalan konten, dan dorong menu Mix yang marginnya tinggi.

## Pertanyaan 2: Jam dan hari apa paling ramai dan paling sepi?
- Jam ramai: 18-20 (331, 378, 361 transaksi), ada puncak kecil jam 12 (318). Paling sepi jam 9 dan 22.
- Hari ramai: Rabu (627), Selasa (590), Kamis (583).
- Hari sepi: Sabtu (288) dan Jumat (435).

**Rekomendasi:** posting sekitar jam 16-17 (menuju puncak malam) dan jam 10-11 (menuju puncak siang). Uji promo khusus Jumat dan Sabtu.

## Pertanyaan 3: Kapan waktu posting TikTok terbaik?
- Total 114.782 views, 2.407 likes, 636 shares. Engagement rata-rata 2,5%.
- Views sangat naik-turun karena bergantung pada beberapa video viral. Bulan terbaik April 2026 (29.489 views) dan Agustus 2026 (23.306).
- Rata-rata views per hari: Sabtu 490, Minggu 378, Senin-Jumat sekitar 240-290.
- Lonjakan terbesar: 4 April 2026 (7.030 views) dan 21 Februari 2026 (5.350), keduanya hari Sabtu.
- Korelasi views TikTok dengan jumlah transaksi harian (56 hari yang tumpang tindih) adalah -0,13, dan dengan jeda sehari sekitar 0. Hubungan views dengan penjualan tidak terbukti di data ini.

**Rekomendasi:** posting di akhir pekan, lalu uji promo Sabtu yang diumumkan lewat TikTok, karena Sabtu paling sepi di kasir tetapi paling banyak ditonton.

## Batasan
- Rata-rata views Sabtu terdongkrak dua video viral, jadi ini pola yang perlu diuji, bukan kepastian.
- Data TikTok hanya angka harian, tanpa jenis atau isi video. Jenis konten terbaik tidak bisa dijawab, hanya waktu posting.
- Penyebab Sabtu sepi belum diketahui dan perlu ditanyakan ke pemilik.
- Tahun data TikTok adalah asumsi.
- Nama menu mengikuti data apa adanya ("Chesee" salah ketik di `menu.csv`).
