# Aplikasi Pemesanan Makanan — Project Akhir Pemrograman Desktop

Repository ini berisi implementasi project akhir mata kuliah **Pemrograman Desktop** berupa sistem pemesanan makanan berbasis **Python**, **PyQt6**, dan **SQLite**.

---

## Teknologi yang Digunakan

* **Python 3**
* **PyQt6** (`QtWidgets`, `QtCore`, `QtGui`, `QtSql`)
* **SQLite** (`sqlite3`, `QSqlDatabase`, `QSqlTableModel`)

---

## Ringkasan Milestone

### Milestone 1 — Perancangan & Inisialisasi Database (`milestone1_pemesanan_makanan.py`)
Fokus pada perancangan skema basis data relasional di `pemesanan_makanan.sqlite` (dengan `PRAGMA foreign_keys = ON`) serta pengisian data awal (*seed data*):

* **`KATEGORI_PELANGGAN`**: menyimpan level keanggotaan (`REG`, `SLV`, `GLD`, `PLT`, `MHS`), minimum belanja, dan persentase diskon.
* **`PELANGGAN`**: menyimpan data pelanggan beserta relasi ke `KATEGORI_PELANGGAN`.
* **`KASIR`**: menyimpan data kasir beserta kredensial login (`username` unik).
* **`MENU`**: menyimpan daftar menu makanan/minuman/snack, kategori, harga, dan stok.
* **`TRANSAKSI`**: menyimpan header transaksi (pelanggan, kasir, tanggal, total harga, diskon, total bayar, metode pembayaran, dan status pesanan).
* **`DETAIL_TRANSAKSI`**: menyimpan rincian item per transaksi (menu, jumlah, harga satuan, diskon item, subtotal, dan catatan).

Referensi rancangan basis data juga tersedia pada file `ERD_pemesanan_makanan.png`.

### Milestone 2 — Antarmuka Desktop PyQt6 (`milestone2.py`)
Fokus pada integrasi database `pemesanan_makanan.sqlite` ke antarmuka GUI menggunakan **MDI (`QMdiArea`)**, **Model/View**, dan **Widget Mapper**:

* **Menu `Windows` (`First Window` / `Second Window`)**: berpindah antar subwindow di dalam `QMdiArea`.
* **Subwindow 1 (`Table View`)**: menampilkan isi tabel `MENU` menggunakan `QTableView` dan `QSqlTableModel` yang diurutkan berdasarkan kolom `ID`.
* **Subwindow 2 (`Mapper Control`)**: menampilkan dan mengedit data tabel `DETAIL_TRANSAKSI` per record menggunakan `QDataWidgetMapper`, dengan komponen `QSpinBox`, `QDoubleSpinBox` (berawalan `Rp ` untuk nilai desimal rupiah), `QLineEdit`, serta tombol navigasi **Previous**, **Next**, dan **Save Changes**.

---

## Cara Menjalankan

1. Pastikan **Python 3** dan **PyQt6** sudah terinstal:
   ```bash
   pip install PyQt6
   ```

2. Jalankan **Milestone 1** untuk membuat database dan mengecek data awal lewat terminal:
   ```bash
   python milestone1_pemesanan_makanan.py
   ```

3. Jalankan **Milestone 2** untuk membuka aplikasi GUI PyQt6:
   ```bash
   python milestone2.py
   ```
