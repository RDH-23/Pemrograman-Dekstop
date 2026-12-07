import os
import sys
import sqlite3

from PyQt6 import QtCore, QtGui, QtWidgets
from PyQt6.QtCore import Qt
from PyQt6.QtSql import QSqlDatabase, QSqlQueryModel, QSqlTableModel
from PyQt6.QtWidgets import (
    QMdiArea,
    QTableView,
    QDataWidgetMapper,
    QFormLayout,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QSpinBox,
    QDoubleSpinBox,
)


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QtWidgets.QWidget(parent=MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.mdiArea = QtWidgets.QMdiArea(parent=self.centralwidget)
        self.mdiArea.setObjectName("mdiArea")
        self.centralwidgetLayout = QtWidgets.QVBoxLayout(self.centralwidget)
        self.centralwidgetLayout.addWidget(self.mdiArea)
        self.subwindow = QtWidgets.QWidget()
        self.subwindow.setObjectName("subwindow")
        self.subwindow_2 = QtWidgets.QWidget()
        self.subwindow_2.setObjectName("subwindow_2")
        self.subwindow_3 = QtWidgets.QWidget()
        self.subwindow_3.setObjectName("subwindow_3")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(parent=MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 800, 22))
        self.menubar.setObjectName("menubar")
        self.menuWindows = QtWidgets.QMenu(parent=self.menubar)
        self.menuWindows.setObjectName("menuWindows")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(parent=MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)
        self.actionFirst_Window = QtGui.QAction(parent=MainWindow)
        self.actionFirst_Window.setObjectName("actionFirst_Window")
        self.actionSecond_Window = QtGui.QAction(parent=MainWindow)
        self.actionSecond_Window.setObjectName("actionSecond_Window")
        self.menuWindows.addAction(self.actionFirst_Window)
        self.menuWindows.addAction(self.actionSecond_Window)
        self.menubar.addAction(self.menuWindows.menuAction())

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.subwindow.setWindowTitle(_translate("MainWindow", "Subwindow"))
        self.subwindow_2.setWindowTitle(_translate("MainWindow", "Subwindow"))
        self.subwindow_3.setWindowTitle(_translate("MainWindow", "Subwindow"))
        self.menuWindows.setTitle(_translate("MainWindow", "Windows"))
        self.actionFirst_Window.setText(_translate("MainWindow", "First Window"))
        self.actionSecond_Window.setText(_translate("MainWindow", "Second Window"))


class MyForm(QtWidgets.QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.mdiArea.addSubWindow(self.ui.subwindow)
        self.ui.mdiArea.addSubWindow(self.ui.subwindow_2)
        self.ui.mdiArea.addSubWindow(self.ui.subwindow_3)
        self.ui.actionFirst_Window.triggered.connect(self.displayNext)
        self.ui.actionSecond_Window.triggered.connect(self.displayPrevious)
        self.setupSubWindows()

    def setupSubWindows(self):
        basedir = os.path.dirname(__file__)
        db_path = os.path.join(basedir, "pemesanan_makanan.sqlite")

        connection = sqlite3.connect(db_path)
        cursor = connection.cursor()

        cursor.execute("""DROP TABLE IF EXISTS DETAIL_TRANSAKSI""")
        cursor.execute("""DROP TABLE IF EXISTS TRANSAKSI""")
        cursor.execute("""DROP TABLE IF EXISTS MENU""")
        cursor.execute("""DROP TABLE IF EXISTS KASIR""")
        cursor.execute("""DROP TABLE IF EXISTS PELANGGAN""")
        cursor.execute("""DROP TABLE IF EXISTS KATEGORI_PELANGGAN""")

        cursor.execute("""CREATE TABLE KATEGORI_PELANGGAN (
            kode_kategori   VARCHAR(10)   PRIMARY KEY,
            nama_kategori   VARCHAR(50)   NOT NULL,
            min_belanja     DECIMAL(12,2) NOT NULL DEFAULT 0,
            persen_diskon   DECIMAL(5,2)  NOT NULL DEFAULT 0
        )""")

        cursor.execute("""CREATE TABLE PELANGGAN (
            id_pelanggan    INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_pelanggan  VARCHAR(100) NOT NULL,
            kode_kategori   VARCHAR(10)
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
            metode_pembayaran   VARCHAR(30),
            status_pesanan      VARCHAR(30)
        )""")

        cursor.execute("""CREATE TABLE DETAIL_TRANSAKSI (
            id_detail       INTEGER PRIMARY KEY AUTOINCREMENT,
            id_transaksi    INTEGER NOT NULL,
            id_menu         INTEGER NOT NULL,
            jumlah          INTEGER NOT NULL,
            harga_satuan    DECIMAL(12,2) NOT NULL,
            diskon_item     DECIMAL(12,2) NOT NULL DEFAULT 0,
            subtotal        DECIMAL(12,2) NOT NULL,
            catatan         VARCHAR(255)
        )""")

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
             persen_diskon, diskon_transaksi, keterangan_diskon,
             metode_pembayaran, status_pesanan) VALUES
            (1, 1, 'REG', '2026-11-28 12:10:00', 60000,  0,  0,     'Tidak ada diskon',  'Tunai',    'Selesai'),
            (2, 2, 'SLV', '2026-11-28 13:25:00', 90000,  5,  4500,  'Diskon Silver',  'QRIS',     'Selesai'),
            (3, 1, 'GLD', '2026-11-29 18:40:00', 100000, 10, 10000, 'Diskon Gold',  'Transfer', 'Selesai'),
            (4, 3, 'PLT', '2026-11-29 19:15:00', 210000, 15, 31500, 'Diskon Platinum', 'Debit',    'Selesai'),
            (5, 4, 'MHS', '2026-11-30 11:50:00', 32000,  7,  2240,  'Diskon Mahasiswa',  'QRIS',     'Diproses')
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

        connection.commit()
        connection.close()

        db = QSqlDatabase("QSQLITE")
        db.setDatabaseName(db_path)
        db.open()

        # Subwindow 1
        self.ui.subwindow.setWindowTitle("Table View - Detail Transaksi")
        self.table = QTableView()
        self.model_tabel = QSqlQueryModel()
        self.model_tabel.setQuery("""
            SELECT DETAIL_TRANSAKSI.id_transaksi,
                   MENU.nama_menu,
                   DETAIL_TRANSAKSI.jumlah,
                   DETAIL_TRANSAKSI.harga_satuan,
                   DETAIL_TRANSAKSI.diskon_item,
                   DETAIL_TRANSAKSI.subtotal,
                   DETAIL_TRANSAKSI.catatan
            FROM DETAIL_TRANSAKSI
            JOIN MENU ON DETAIL_TRANSAKSI.id_menu = MENU.id_menu
            JOIN TRANSAKSI ON DETAIL_TRANSAKSI.id_transaksi = TRANSAKSI.id_transaksi
            JOIN PELANGGAN ON TRANSAKSI.id_pelanggan = PELANGGAN.id_pelanggan
        """, db)
        self.model_tabel.setHeaderData(0, Qt.Orientation.Horizontal, "ID Transaksi")
        self.model_tabel.setHeaderData(1, Qt.Orientation.Horizontal, "Nama Menu")
        self.model_tabel.setHeaderData(2, Qt.Orientation.Horizontal, "Jumlah")
        self.model_tabel.setHeaderData(3, Qt.Orientation.Horizontal, "Harga Satuan")
        self.model_tabel.setHeaderData(4, Qt.Orientation.Horizontal, "Diskon Item")
        self.model_tabel.setHeaderData(5, Qt.Orientation.Horizontal, "Subtotal")
        self.model_tabel.setHeaderData(6, Qt.Orientation.Horizontal, "Catatan")
        self.table.setModel(self.model_tabel)
        layout_tabel = QVBoxLayout()
        layout_tabel.addWidget(self.table)
        self.ui.subwindow.setLayout(layout_tabel)

        # Subwindow 2
        self.ui.subwindow_2.setWindowTitle("Mapper Control - Menu")
        form = QFormLayout()

        self.id_menu = QSpinBox()
        self.id_menu.setRange(0, 2147483647)
        self.id_menu.setDisabled(True)

        self.nama_menu = QLineEdit()
        self.kategori = QLineEdit()

        self.harga = QDoubleSpinBox()
        self.harga.setRange(0, 2147483647)
        self.harga.setSingleStep(0.01)
        self.harga.setPrefix("Rp ")

        self.stok = QSpinBox()
        self.stok.setRange(0, 2147483647)
        self.stok.setSingleStep(1)

        form.addRow(QLabel("ID Menu"), self.id_menu)
        form.addRow(QLabel("Nama Menu"), self.nama_menu)
        form.addRow(QLabel("Kategori"), self.kategori)
        form.addRow(QLabel("Harga"), self.harga)
        form.addRow(QLabel("Stok"), self.stok)

        self.model_mapper = QSqlTableModel(db=db)
        self.mapper = QDataWidgetMapper()
        self.mapper.setModel(self.model_mapper)

        self.mapper.addMapping(self.id_menu, 0)
        self.mapper.addMapping(self.nama_menu, 1)
        self.mapper.addMapping(self.kategori, 2)
        self.mapper.addMapping(self.harga, 3)
        self.mapper.addMapping(self.stok, 4)

        self.model_mapper.setTable("MENU")
        self.model_mapper.select()

        self.mapper.toFirst()

        self.ui.subwindow_2.setLayout(form)

        # Subwindow 3
        self.ui.subwindow_3.setWindowTitle("Table View - Laporan Transaksi")
        self.table_3 = QTableView()
        self.model_tabel_3 = QSqlQueryModel()
        self.model_tabel_3.setQuery("""
            SELECT DETAIL_TRANSAKSI.id_transaksi,
                   PELANGGAN.nama_pelanggan,
                   SUM(DETAIL_TRANSAKSI.subtotal)
            FROM DETAIL_TRANSAKSI
            JOIN MENU ON DETAIL_TRANSAKSI.id_menu = MENU.id_menu
            JOIN TRANSAKSI ON DETAIL_TRANSAKSI.id_transaksi = TRANSAKSI.id_transaksi
            JOIN PELANGGAN ON TRANSAKSI.id_pelanggan = PELANGGAN.id_pelanggan
            GROUP BY DETAIL_TRANSAKSI.id_transaksi, PELANGGAN.nama_pelanggan
            ORDER BY DETAIL_TRANSAKSI.id_transaksi ASC
        """, db)
        self.model_tabel_3.setHeaderData(0, Qt.Orientation.Horizontal, "ID Transaksi")
        self.model_tabel_3.setHeaderData(1, Qt.Orientation.Horizontal, "Pelanggan")
        self.model_tabel_3.setHeaderData(2, Qt.Orientation.Horizontal, "Total Harga")
        self.table_3.setModel(self.model_tabel_3)
        layout_tabel_3 = QVBoxLayout()
        layout_tabel_3.addWidget(self.table_3)
        self.ui.subwindow_3.setLayout(layout_tabel_3)

    def displayNext(self):
        self.ui.mdiArea.activateNextSubWindow()
    def displayPrevious(self):
        self.ui.mdiArea.activatePreviousSubWindow()

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    myapp = MyForm()
    myapp.show()
    sys.exit(app.exec())
