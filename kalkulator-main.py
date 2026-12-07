import sys
import math
from PyQt6 import QtWidgets, uic

class KalkulatorApp(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        
        # Memuat file UI hasil desain terbaru Anda
        uic.loadUi('Kalkulator-menu.ui', self)
        
        # Memanggil fungsi untuk menyambungkan semua tombol ke logika
        self.sambungkan_tombol()

    def sambungkan_tombol(self):
        # 1. MENGHUBUNGKAN SEMUA TOMBOL ANGKA DAN OPERATOR
        # Menggunakan nama objek terbaru sesuai dengan file UI
        daftar_tombol_angka_dan_operator = [
            # Angka dan Operator Tab Grid
            self.Button0, self.Button1, self.Button2, self.Button3, 
            self.Button4, self.Button5, self.Button7, self.Button9,
            self.ButtonTambah, self.ButtonKurang, self.ButtonKali, self.ButtonBagi,
            
            # Angka dan Operator Tab Kombinasi
            self.Button_0, self.Button_1, self.Button_2, self.Button_3,
            self.Button_4, self.Button_5, self.Button_7, self.Button_9,
            self.Button_Tambah, self.Button_Kurang, self.Button_Kali, self.Button_Bagi
        ]
        
        # Menyambungkan ke fungsi sender() tanpa lambda
        for btn in daftar_tombol_angka_dan_operator:
            btn.clicked.connect(self.ketik_karakter)

        # 2. MENGHUBUNGKAN TOMBOL AKSI TAB GRID
        self.ButtonC.clicked.connect(self.bersihkan_layar) 
        self.ButtonSamaDengan.clicked.connect(self.hitung_hasil)     
        self.ButtonEksponen.clicked.connect(self.hitung_kuadrat)  
        self.ButtonAkar.clicked.connect(self.hitung_akar)     
        self.ButtonPecahan.clicked.connect(self.hitung_pecahan)  

        # 3. MENGHUBUNGKAN TOMBOL AKSI TAB KOMBINASI
        self.Button_C.clicked.connect(self.bersihkan_layar) 
        self.Button_SamaDengan.clicked.connect(self.hitung_hasil)    
        self.Button_Eksponen.clicked.connect(self.hitung_kuadrat)  
        self.Button_Akar.clicked.connect(self.hitung_akar)     
        self.Button_Pecahan.clicked.connect(self.hitung_pecahan)  

        # 4. MENGHUBUNGKAN MENU BAR
        self.action_Tambah.triggered.connect(self.menu_tambah)
        self.action_Kurang.triggered.connect(self.menu_kurang)
        self.action_Kali.triggered.connect(self.menu_kali)
        self.action_Bagi.triggered.connect(self.menu_bagi)
        self.actionK_uadrat.triggered.connect(self.hitung_kuadrat)
        self.actionA_kar.triggered.connect(self.hitung_akar)
        self.action_Pecahan.triggered.connect(self.hitung_pecahan)


    # --- FUNGSI DETEKSI TAB ---

    def get_layar_aktif(self):
        # Mendeteksi tab aktif (0 untuk Grid, 1 untuk Kombinasi)
        if self.tabWidget.currentIndex() == 0:
            return self.lineEditGrid
        else:
            return self.lineEdit_2


    # --- FUNGSI PENGGANTI LAMBDA ---

    def ketik_karakter(self):
        tombol = self.sender()
        karakter = tombol.text()
        layar = self.get_layar_aktif()
        layar.setText(layar.text() + karakter)


    # --- FUNGSI KHUSUS MENU BAR (Tanpa Lambda) ---
    
    def menu_tambah(self):
        layar = self.get_layar_aktif()
        layar.setText(layar.text() + "+")

    def menu_kurang(self):
        layar = self.get_layar_aktif()
        layar.setText(layar.text() + "-")

    def menu_kali(self):
        layar = self.get_layar_aktif()
        layar.setText(layar.text() + "*")

    def menu_bagi(self):
        layar = self.get_layar_aktif()
        layar.setText(layar.text() + "/")


    # --- FUNGSI LOGIKA KALKULATOR ---

    def bersihkan_layar(self):
        layar = self.get_layar_aktif()
        layar.clear()

    def hitung_hasil(self):
        layar = self.get_layar_aktif()
        try:
            hasil = eval(layar.text())
            if isinstance(hasil, float) and hasil.is_integer():
                hasil = int(hasil)
            layar.setText(str(hasil))
        except Exception:
            layar.setText("Error")

    def hitung_kuadrat(self):
        layar = self.get_layar_aktif()
        try:
            nilai_sekarang = eval(layar.text())
            hasil = math.pow(nilai_sekarang, 2)
            layar.setText(str(int(hasil) if hasil.is_integer() else hasil))
        except Exception:
            layar.setText("Error")

    def hitung_akar(self):
        layar = self.get_layar_aktif()
        try:
            nilai_sekarang = eval(layar.text())
            if nilai_sekarang >= 0:
                hasil = math.sqrt(nilai_sekarang)
                layar.setText(str(int(hasil) if hasil.is_integer() else hasil))
            else:
                layar.setText("Error")
        except Exception:
            layar.setText("Error")

    def hitung_pecahan(self):
        layar = self.get_layar_aktif()
        try:
            nilai_sekarang = eval(layar.text())
            if nilai_sekarang != 0:
                hasil = 1 / nilai_sekarang
                layar.setText(str(int(hasil) if hasil.is_integer() else hasil))
            else:
                layar.setText("Tak terhingga")
        except Exception:
            layar.setText("Error")

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = KalkulatorApp()
    window.show()
    sys.exit(app.exec())