# Implementasi Fuzzy Inference System dengan scikit-fuzzy

Repository ini berisi implementasi Sistem Inferensi Fuzzy (Fuzzy Inference System / FIS) menggunakan metode Mamdani dengan bahasa pemrograman Python dan library `scikit-fuzzy`. Repository ini dibuat sebagai bagian dari kegiatan praktikum mata kuliah **Kecerdasan Buatan**, dengan tujuan untuk memahami penerapan konsep logika fuzzy dalam pengambilan keputusan berbasis komputer.

## Tugas 1: Prediksi Stok Makanan di Pet Shop

Pada file `udin-petshop.py` ini, sistem digunakan untuk menentukan jumlah stok makanan hewan berdasarkan kondisi penjualan dan keuntungan. Proses pengambilan keputusan didasarkan beberapa variabel yaitu barang terjual, permintaan, harga per item, dan profit.

### Parameter Input

| Parameter | Skala | Kategori Fuzzy |
|---|---|---|
| Barang Terjual | 0 - 100 | Rendah, Sedang, Tinggi |
| Permintaan | 0 - 300 | Rendah, Sedang, Tinggi |
| Harga per Item | 0 - 100000 | Murah, Sedang, Mahal |
| Profit | 0 - 4000000 | Rendah, Sedang, Tinggi |

### Parameter Output

| Parameter | Skala | Kategori Fuzzy |
|---|---|---|
| Stok Makanan | 0 - 1000 | Sedang, Banyak |

### Basis Aturan Fuzzy

Terdapat 6 aturan logika IF-THEN yang diimplementasikan pada sistem ini, antara lain:
- IF barang terjual banyak **AND** permintaan tinggi **AND** harga per item murah **AND** profit tinggi **THEN** stok makanan banyak
- IF barang terjual banyak **AND** permintaan tinggi **AND** harga per item murah **AND** profit sedang **THEN** stok makanan sedang
- IF barang terjual banyak **AND** permintaan sedang **AND** harga per item murah **AND** profit sedang **THEN** stok makanan sedang
- IF barang terjual sedang **AND** permintaan tinggi **AND** harga per item murah **AND** profit sedang **THEN** stok makanan sedang
- IF barang terjual sedang **AND** permintaan tinggi **AND** harga per item murah **AND** profit tinggi **THEN** stok makanan banyak
- IF barang terjual sedikit **AND** permintaan sedikit **AND** harga per item sedang **AND** profit sedang **THEN** stok makanan sedang


### Simulasi Input-Output

```python
barang_terjual  = 80
permintaan      = 255
harga_per_item  = 25000  
profit          = 3500000  
```

![Grafik Fuzzy Udin Petshop](img/uji_udin-petshop.png)

Berdasarkan hasil pengujian sistem inferensi fuzzy, diperoleh nilai stok makanan sebesar 834.62. Nilai ini berada pada kategori banyak, yang menunjukkan bahwa kondisi penjualan, permintaan, harga, dan profit mengindikasikan kebutuhan stok yang tinggi.

## Tugas 2: Penilaian Indeks Kepuasan Pelayanan Masyarakat

### Deskripsi

Pada file `pelayanan-masyarakat.py` ini, sistem digunakan untuk mengukur tingkat kepuasan masyarakat terhadap layanan publik yang diberikan. Evaluasi ini memanfaatkan empat indikator kualitas pelayanan sebagai input untuk menghitung indeks total kepuasan akhir sebagai output.

### Parameter Input

| Parameter | Skala | Kategori Fuzzy |
|---|---|---|
| Kejelasan Informasi | 0 - 100 | Tidak Memuaskan, Cukup Memuaskan, Memuaskan |
| Kejelasan Persyaratan | 0 - 100 | Tidak Memuaskan, Cukup Memuaskan, Memuaskan |
| Kemampuan Petugas | 0 - 100 | Tidak Memuaskan, Cukup Memuaskan, Memuaskan |
| Ketersediaan Sarpras | 0 - 100 | Tidak Memuaskan, Cukup Memuaskan, Memuaskan |

### Parameter Output

| Parameter | Skala | Kategori Fuzzy |
|---|---|---|
| Kepuasan Pelayanan | 0 - 400 | Tidak Memuaskan, Kurang Memuaskan, Cukup Memuaskan, Memuaskan, Sangat Memuaskan |

### Fungsi Keanggotaan

Semua variabel (input dan output) menggunakan fungsi kurva trapesium (`trapmf`), kecuali untuk kategori "Cukup Memuaskan" di tiap input yang menggunakan fungsi segitiga (`trimf`). Penerapan kurva trapesium dipilih agar ruang lingkup pada batas ambang penilaian menjadi lebih leluasa.

### Basis Aturan Fuzzy

Terdapat **81 buah aturan IF-THEN** di dalam sistem, yang meliputi semua kombinasi kemungkinan dari 3 kategori himpunan pada 4 indikator input (3⁴ = 81). Susunan aturan ini dibangun dengan logika gradasi kepuasan seiring dengan naiknya setiap poin indikator. Aturan dapat diakses melalui file `81_fuzzy_rules.xlsx` pada folder `data`.

### Simulasi Input-Output

```python
kejelasan_informasi      = 80
kejelasan_persyaratan    = 60
kemampuan_petugas        = 50
ketersediaan_sarpras     = 90
```

![Grafik Fuzzy Pelayanan Masyarakat](img/uji_pelaayanan-masyarakat.png)

Berdasarkan hasil evaluasi menggunakan sistem fuzzy, diperoleh nilai tingkat kepuasan pelayanan sebesar 214,82. Nilai ini termasuk dalam kategori cukup memuaskan dengan kecenderungan menuju memuaskan.
