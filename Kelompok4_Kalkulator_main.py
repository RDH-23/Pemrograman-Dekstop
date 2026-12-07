import sys
import math
from PyQt6.QtWidgets import QApplication, QMainWindow
from ui_kalkulator import Ui_MainWindow

class KalkulatorApp(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.show()
        
        # --- VARIABEL MEMORI KALKULATOR (State Machine) ---
        self.angka_pertama = 0.0
        self.operator_aktif = ""
        self.menunggu_angka_baru = False

        self.sambungkan_tombol()

    def sambungkan_tombol(self):
        # 1. TOMBOL ANGKA 
        daftar_tombol_angka = [
            self.Button0, self.Button1, self.Button2, self.Button3, 
            self.Button4, self.Button5, self.Button7, self.Button9,
            self.Button_0, self.Button_1, self.Button_2, self.Button_3,
            self.Button_4, self.Button_5, self.Button_7, self.Button_9
        ]
        
        for btn in daftar_tombol_angka:
            btn.clicked.connect(self.ketik_angka)

        # 2. TOMBOL OPERATOR DASAR
        self.ButtonTambah.clicked.connect(self.set_tambah)
        self.Button_Tambah.clicked.connect(self.set_tambah)
        self.ButtonKurang.clicked.connect(self.set_kurang)
        self.Button_Kurang.clicked.connect(self.set_kurang)
        self.ButtonKali.clicked.connect(self.set_kali)
        self.Button_Kali.clicked.connect(self.set_kali)
        self.ButtonBagi.clicked.connect(self.set_bagi)
        self.Button_Bagi.clicked.connect(self.set_bagi)

        # 3. TOMBOL AKSI UMUM
        self.ButtonC.clicked.connect(self.bersihkan_layar) 
        self.Button_C.clicked.connect(self.bersihkan_layar) 
        self.ButtonSamaDengan.clicked.connect(self.eksekusi_hasil)     
        self.Button_SamaDengan.clicked.connect(self.eksekusi_hasil)    

        # 4. TOMBOL OPERASI LANJUTAN
        self.ButtonEksponen.clicked.connect(self.hitung_kuadrat)  
        self.Button_Eksponen.clicked.connect(self.hitung_kuadrat)  
        self.ButtonAkar.clicked.connect(self.hitung_akar)     
        self.Button_Akar.clicked.connect(self.hitung_akar)     
        self.ButtonPecahan.clicked.connect(self.hitung_pecahan)  
        self.Button_Pecahan.clicked.connect(self.hitung_pecahan)  

        # 5. MENU BAR OPERASI
        self.action_Tambah.triggered.connect(self.set_tambah)
        self.action_Kurang.triggered.connect(self.set_kurang)
        self.action_Kali.triggered.connect(self.set_kali)
        self.action_Bagi.triggered.connect(self.set_bagi)
        self.actionK_uadrat.triggered.connect(self.hitung_kuadrat)
        self.actionA_kar.triggered.connect(self.hitung_akar)
        self.action_Pecahan.triggered.connect(self.hitung_pecahan)

    # --- FUNGSI DETEKSI TAB ---
    def get_layar_aktif(self):
        if self.tabWidget.currentIndex() == 0:
            return self.lineEditGrid
        else:
            return self.lineEdit_2

    # --- FUNGSI KETIK ANGKA ---
    def ketik_angka(self):
        tombol = self.sender()
        angka = tombol.text()
        layar = self.get_layar_aktif()
        
        if self.menunggu_angka_baru:
            layar.clear()
            self.menunggu_angka_baru = False
            
        layar.setText(layar.text() + angka)

    # --- FUNGSI PERSIAPAN OPERASI ---
    def siapkan_operasi(self, operator):
        layar = self.get_layar_aktif()
        try:
            self.angka_pertama = float(layar.text())
        except ValueError:
            self.angka_pertama = 0.0
            
        self.operator_aktif = operator
        self.menunggu_angka_baru = True

    # --- METHOD MASING-MASING OPERATOR ---
    def set_tambah(self): self.siapkan_operasi("+")
    def set_kurang(self): self.siapkan_operasi("-")
    def set_kali(self):   self.siapkan_operasi("*")
    def set_bagi(self):   self.siapkan_operasi("/")

    # --- METHOD LOGIKA PERHITUNGAN MATEMATIKA ---
    def hitung_tambah(self, a, b): return a + b
    def hitung_kurang(self, a, b): return a - b
    def hitung_kali(self, a, b):   return a * b
    def hitung_bagi(self, a, b):
        if b == 0:
            return "Tak terhingga"
        return a / b

    # --- FUNGSI EKSEKUSI HASIL (TOMBOL "=") ---
    def eksekusi_hasil(self):
        layar = self.get_layar_aktif()
        try:
            angka_kedua = float(layar.text())
            hasil = 0.0
            
            if self.operator_aktif == "+":
                hasil = self.hitung_tambah(self.angka_pertama, angka_kedua)
            elif self.operator_aktif == "-":
                hasil = self.hitung_kurang(self.angka_pertama, angka_kedua)
            elif self.operator_aktif == "*":
                hasil = self.hitung_kali(self.angka_pertama, angka_kedua)
            elif self.operator_aktif == "/":
                hasil = self.hitung_bagi(self.angka_pertama, angka_kedua)
            else:
                return 
            
            # FORMAT TAMPILAN (Tanpa isinstance & is_integer)
            if type(hasil) == str:
                layar.setText(hasil)
            else:
                if hasil % 1 == 0:  # Modulo 1 untuk mengecek bilangan bulat
                    hasil = int(hasil)
                layar.setText(str(hasil))
                
            self.menunggu_angka_baru = True
            self.operator_aktif = ""
        except Exception:
            layar.setText("Error")

    # --- FUNGSI RESET LAYAR (TOMBOL "C") ---
    def bersihkan_layar(self):
        layar = self.get_layar_aktif()
        layar.clear()
        self.angka_pertama = 0.0
        self.operator_aktif = ""
        self.menunggu_angka_baru = False

    # --- FUNGSI OPERASI LANJUTAN ---
    def hitung_kuadrat(self):
        layar = self.get_layar_aktif()
        try:
            nilai = float(layar.text())
            hasil = math.pow(nilai, 2)
            
            if hasil % 1 == 0:
                layar.setText(str(int(hasil)))
            else:
                layar.setText(str(hasil))
                
            self.menunggu_angka_baru = True
        except Exception:
            layar.setText("Error")

    def hitung_akar(self):
        layar = self.get_layar_aktif()
        try:
            nilai = float(layar.text())
            if nilai >= 0:
                hasil = math.sqrt(nilai)
                
                if hasil % 1 == 0:
                    layar.setText(str(int(hasil)))
                else:
                    layar.setText(str(hasil))
            else:
                layar.setText("Error")
            self.menunggu_angka_baru = True
        except Exception:
            layar.setText("Error")

    def hitung_pecahan(self):
        layar = self.get_layar_aktif()
        try:
            nilai = float(layar.text())
            if nilai != 0:
                hasil = 1 / nilai
                
                if hasil % 1 == 0:
                    layar.setText(str(int(hasil)))
                else:
                    layar.setText(str(hasil))
            else:
                layar.setText("Tak terhingga")
            self.menunggu_angka_baru = True
        except Exception:
            layar.setText("Error")


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = KalkulatorApp()
    app.exec()