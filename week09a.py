import sqlite3

# Membuat koneksi ke database SQLite
connection = sqlite3.connect('pos_kafe.sqlite')
cursor = connection.cursor()

# Mengaktifkan dukungan Foreign Key di SQLite
cursor.execute("PRAGMA foreign_keys = ON;")

# Menghapus tabel jika sudah ada (diurutkan dari tabel child ke parent agar tidak terkena error Foreign Key)
cursor.execute("DROP TABLE IF EXISTS DETAIL_TRANSAKSI;")
cursor.execute("DROP TABLE IF EXISTS TRANSAKSI;")
cursor.execute("DROP TABLE IF EXISTS MENU;")
cursor.execute("DROP TABLE IF EXISTS KASIR;")
cursor.execute("DROP TABLE IF EXISTS PELANGGAN;")

# 1. Membuat Tabel PELANGGAN
cursor.execute("""
CREATE TABLE PELANGGAN (
    id_pelanggan INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    nama_pelanggan TEXT NOT NULL,
    kategori_pelanggan TEXT
);
""")

# 2. Membuat Tabel KASIR
cursor.execute("""
CREATE TABLE KASIR (
    id_kasir INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    nama_kasir TEXT NOT NULL,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
);
""")

# 3. Membuat Tabel MENU
cursor.execute("""
CREATE TABLE MENU (
    id_menu INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    nama_menu TEXT NOT NULL,
    kategori TEXT,
    harga REAL NOT NULL,
    stok INTEGER NOT NULL
);
""")

# 4. Membuat Tabel TRANSAKSI
cursor.execute("""
CREATE TABLE TRANSAKSI (
    id_transaksi INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    id_pelanggan INTEGER,
    id_kasir INTEGER NOT NULL,
    tanggal_transaksi TEXT NOT NULL,
    total_harga REAL NOT NULL,
    diskon_transaksi REAL DEFAULT 0,
    total_bayar REAL NOT NULL,
    metode_pembayaran TEXT,
    status_pesanan TEXT,
    FOREIGN KEY (id_pelanggan) REFERENCES PELANGGAN(id_pelanggan),
    FOREIGN KEY (id_kasir) REFERENCES KASIR(id_kasir)
);
""")

# 5. Membuat Tabel DETAIL_TRANSAKSI
cursor.execute("""
CREATE TABLE DETAIL_TRANSAKSI (
    id_detail INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    id_transaksi INTEGER NOT NULL,
    id_menu INTEGER NOT NULL,
    jumlah INTEGER NOT NULL,
    harga_satuan REAL NOT NULL,
    diskon_item REAL DEFAULT 0,
    subtotal REAL NOT NULL,
    catatan TEXT,
    FOREIGN KEY (id_transaksi) REFERENCES TRANSAKSI(id_transaksi),
    FOREIGN KEY (id_menu) REFERENCES MENU(id_menu)
);
""")

# --- CONTOH INSERT DATA ---

# Insert data ke PELANGGAN
cursor.execute("INSERT INTO PELANGGAN (nama_pelanggan, kategori_pelanggan) VALUES ('Budi Santoso', 'Member');")

# Insert data ke KASIR
cursor.execute("INSERT INTO KASIR (nama_kasir, username, password) VALUES ('Siti Aminah', 'siti_kasir', 'rahasia123');")

# Insert data ke MENU
cursor.execute("INSERT INTO MENU (nama_menu, kategori, harga, stok) VALUES ('Kopi Susu Gula Aren', 'Minuman', 22000, 50);")
cursor.execute("INSERT INTO MENU (nama_menu, kategori, harga, stok) VALUES ('Croissant Cokelat', 'Makanan', 25000, 20);")

# Insert data ke TRANSAKSI (id_pelanggan = 1, id_kasir = 1)
cursor.execute("""
INSERT INTO TRANSAKSI (id_pelanggan, id_kasir, tanggal_transaksi, total_harga, diskon_transaksi, total_bayar, metode_pembayaran, status_pesanan)
VALUES (1, 1, '2026-11-23 15:45:00', 69000, 4000, 65000, 'QRIS', 'Selesai');
""")

# Insert data ke DETAIL_TRANSAKSI (id_transaksi = 1)
cursor.execute("""
INSERT INTO DETAIL_TRANSAKSI (id_transaksi, id_menu, jumlah, harga_satuan, diskon_item, subtotal, catatan)
VALUES (1, 1, 2, 22000, 0, 44000, 'Less sugar');
""")
cursor.execute("""
INSERT INTO DETAIL_TRANSAKSI (id_transaksi, id_menu, jumlah, harga_satuan, diskon_item, subtotal, catatan)
VALUES (1, 2, 1, 25000, 0, 25000, 'Dipanaskan');
""")

# Simpan perubahan (commit)
connection.commit()

# --- MENAMPILKAN HASIL ---
print("Data Pelanggan:", cursor.execute("SELECT * FROM PELANGGAN").fetchall())
print("Data Kasir:", cursor.execute("SELECT * FROM KASIR").fetchall())
print("Data Menu:", cursor.execute("SELECT * FROM MENU").fetchall())
print("Data Transaksi:", cursor.execute("SELECT * FROM TRANSAKSI").fetchall())
print("Data Detail Transaksi:", cursor.execute("SELECT * FROM DETAIL_TRANSAKSI").fetchall())

# Menutup koneksi
connection.close()
