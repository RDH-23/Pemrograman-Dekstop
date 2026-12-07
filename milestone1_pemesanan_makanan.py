import sqlite3
connection = sqlite3.connect('pemesanan_makanan.sqlite')
cursor = connection.cursor()

cursor.execute("""PRAGMA foreign_keys = ON""")

# Hapus tabel lama 
cursor.execute("""DROP TABLE IF EXISTS DETAIL_TRANSAKSI""")
cursor.execute("""DROP TABLE IF EXISTS TRANSAKSI""")
cursor.execute("""DROP TABLE IF EXISTS MENU""")
cursor.execute("""DROP TABLE IF EXISTS KASIR""")
cursor.execute("""DROP TABLE IF EXISTS PELANGGAN""")
cursor.execute("""DROP TABLE IF EXISTS KATEGORI_PELANGGAN""")

# membuat tabel
cursor.execute("""CREATE TABLE KATEGORI_PELANGGAN (
    kode_kategori   VARCHAR(10)   PRIMARY KEY,
    nama_kategori   VARCHAR(50)   NOT NULL,
    min_belanja     DECIMAL(12,2) NOT NULL DEFAULT 0,
    persen_diskon   DECIMAL(5,2)  NOT NULL DEFAULT 0
)""")

cursor.execute("""CREATE TABLE PELANGGAN (
    id_pelanggan    INTEGER PRIMARY KEY AUTOINCREMENT,
    nama_pelanggan  VARCHAR(100) NOT NULL,
    kode_kategori   VARCHAR(10),
    FOREIGN KEY (kode_kategori) REFERENCES KATEGORI_PELANGGAN(kode_kategori)
)""")

cursor.execute("""CREATE TABLE KASIR (
    id_kasir    INTEGER PRIMARY KEY AUTOINCREMENT,
    nama_kasir  VARCHAR(100) NOT NULL,
    username    VARCHAR(50)  NOT NULL UNIQUE,
    password    VARCHAR(255) NOT NULL
)""")

cursor.execute("""CREATE TABLE MENU (
    id_menu     INTEGER PRIMARY KEY AUTOINCREMENT,
    nama_menu   VARCHAR(100)  NOT NULL,
    kategori    VARCHAR(50),
    harga       DECIMAL(12,2) NOT NULL,
    stok        INTEGER       NOT NULL DEFAULT 0
)""")

cursor.execute("""CREATE TABLE TRANSAKSI (
    id_transaksi        INTEGER PRIMARY KEY AUTOINCREMENT,
    id_pelanggan        INTEGER,
    id_kasir            INTEGER NOT NULL,
    kode_kategori       VARCHAR(10),
    tanggal_transaksi   DATETIME NOT NULL,
    total_harga         DECIMAL(12,2) NOT NULL DEFAULT 0,
    persen_diskon       DECIMAL(5,2)  NOT NULL DEFAULT 0,
    diskon_transaksi    DECIMAL(12,2) NOT NULL DEFAULT 0,
    keterangan_diskon   VARCHAR(255),
    total_bayar         DECIMAL(12,2) NOT NULL DEFAULT 0,
    metode_pembayaran   VARCHAR(30),
    status_pesanan      VARCHAR(30),
    FOREIGN KEY (id_pelanggan) REFERENCES PELANGGAN(id_pelanggan)
        ON DELETE SET NULL,
    FOREIGN KEY (id_kasir) REFERENCES KASIR(id_kasir),
    FOREIGN KEY (kode_kategori) REFERENCES KATEGORI_PELANGGAN(kode_kategori)
)""")

cursor.execute("""CREATE TABLE DETAIL_TRANSAKSI (
    id_detail       INTEGER PRIMARY KEY AUTOINCREMENT,
    id_transaksi    INTEGER NOT NULL,
    id_menu         INTEGER NOT NULL,
    jumlah          INTEGER NOT NULL,
    harga_satuan    DECIMAL(12,2) NOT NULL,
    diskon_item     DECIMAL(12,2) NOT NULL DEFAULT 0,
    subtotal        DECIMAL(12,2) NOT NULL,
    catatan         VARCHAR(255),
    FOREIGN KEY (id_transaksi) REFERENCES TRANSAKSI(id_transaksi)
        ON DELETE CASCADE,
    FOREIGN KEY (id_menu) REFERENCES MENU(id_menu)
)""")

# menambah record
cursor.execute("""INSERT INTO KATEGORI_PELANGGAN
    (kode_kategori, nama_kategori, min_belanja, persen_diskon) VALUES
    ('REG', 'Reguler',   0,      0),
    ('SLV', 'Silver',    50000,  5),
    ('GLD', 'Gold',      100000, 10),
    ('PLT', 'Platinum',  200000, 15),
    ('MHS', 'Mahasiswa', 30000,  7)
""")

cursor.execute("""INSERT INTO PELANGGAN (nama_pelanggan, kode_kategori) VALUES
    ('Budi Santoso', 'REG'),
    ('Siti Aminah',  'SLV'),
    ('Andi Pratama', 'GLD'),
    ('Dewi Lestari', 'PLT'),
    ('Restu Wijaya', 'MHS')
""")

cursor.execute("""INSERT INTO KASIR (nama_kasir, username, password) VALUES
    ('Rina Marlina',  'rina',  'rina123'),
    ('Joko Susilo',   'joko',  'joko123'),
    ('Maya Sari',     'maya',  'maya123'),
    ('Dimas Anggara', 'dimas', 'dimas123'),
    ('Lia Permata',   'lia',   'lia123')
""")

cursor.execute("""INSERT INTO MENU (nama_menu, kategori, harga, stok) VALUES
    ('Nasi Goreng Spesial', 'Makanan', 25000, 50),
    ('Mie Ayam Bakso',      'Makanan', 20000, 40),
    ('Ayam Geprek',         'Makanan', 22000, 30),
    ('Es Teh Manis',        'Minuman', 5000,  100),
    ('Jus Alpukat',         'Minuman', 15000, 25),
    ('Kentang Goreng',      'Snack',   12000, 35)
""")

cursor.execute("""INSERT INTO TRANSAKSI
    (id_pelanggan, id_kasir, kode_kategori, tanggal_transaksi, total_harga,
     persen_diskon, diskon_transaksi, keterangan_diskon, total_bayar,
     metode_pembayaran, status_pesanan) VALUES
    (1, 1, 'REG', '2026-11-28 12:10:00', 60000,  0,  0,     'Tidak ada diskon',                 60000,  'Tunai',    'Selesai'),
    (2, 2, 'SLV', '2026-11-28 13:25:00', 90000,  5,  4500,  'Diskon Silver',                    85500,  'QRIS',     'Selesai'),
    (3, 1, 'GLD', '2026-11-29 18:40:00', 100000, 10, 10000, 'Diskon Gold',                      90000,  'Transfer', 'Selesai'),
    (4, 3, 'PLT', '2026-11-29 19:15:00', 210000, 15, 31500, 'Diskon Platinum',                  178500, 'Debit',    'Selesai'),
    (5, 4, 'MHS', '2026-11-30 11:50:00', 32000,  7,  2240,  'Diskon Mahasiswa',                 29760,  'QRIS',     'Diproses')
""")

cursor.execute("""INSERT INTO DETAIL_TRANSAKSI
    (id_transaksi, id_menu, jumlah, harga_satuan, diskon_item, subtotal, catatan) VALUES
    (1, 1, 2, 25000, 0, 50000,  'Pedas'),
    (1, 4, 2, 5000,  0, 10000,  'Less sugar'),
    (2, 2, 3, 20000, 0, 60000,  NULL),
    (2, 5, 2, 15000, 0, 30000,  'Tanpa susu'),
    (3, 3, 4, 22000, 0, 88000,  'Level 3'),
    (3, 6, 1, 12000, 0, 12000,  NULL),
    (4, 1, 6, 25000, 0, 150000, NULL),
    (4, 4, 6, 5000,  0, 30000,  NULL),
    (4, 5, 2, 15000, 0, 30000,  NULL),
    (5, 2, 1, 20000, 0, 20000,  NULL),
    (5, 6, 1, 12000, 0, 12000,  NULL)
""")


cursor.execute("""SELECT * FROM KATEGORI_PELANGGAN""")
print(cursor.fetchall())

cursor.execute("""SELECT * FROM PELANGGAN""")
print(cursor.fetchall())

cursor.execute("""SELECT * FROM KASIR""")
print(cursor.fetchall())

cursor.execute("""SELECT * FROM MENU""")
print(cursor.fetchall())

cursor.execute("""SELECT * FROM TRANSAKSI""")
print(cursor.fetchall())

cursor.execute("""SELECT * FROM DETAIL_TRANSAKSI""")
print(cursor.fetchall())

# cursor.execute("""SELECT DETAIL_TRANSAKSI.id_detail,
#        DETAIL_TRANSAKSI.id_transaksi,
#        PELANGGAN.nama_pelanggan,
#        MENU.nama_menu,
#        DETAIL_TRANSAKSI.jumlah,
#        DETAIL_TRANSAKSI.harga_satuan,
#        DETAIL_TRANSAKSI.subtotal
# FROM DETAIL_TRANSAKSI
# JOIN MENU ON DETAIL_TRANSAKSI.id_menu = MENU.id_menu
# JOIN TRANSAKSI ON DETAIL_TRANSAKSI.id_transaksi = TRANSAKSI.id_transaksi
# LEFT JOIN PELANGGAN ON TRANSAKSI.id_pelanggan = PELANGGAN.id_pelanggan""")
# print(cursor.fetchall())


connection.commit()
connection.close()
