import sys
import math
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QTabWidget,
                             QVBoxLayout, QHBoxLayout, QGridLayout,
                             QPushButton, QLineEdit)
from PyQt6.QtGui import QAction
from PyQt6.QtCore import Qt

class KalkulatorUTS(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Kalkulator UTS")
        self.setFixedSize(300, 350) 
        
        # 1. Menu Bar beserta Shortcut menggunakan "&"
        menu_bar = self.menuBar()
        menu_operasi = menu_bar.addMenu("&Operasi Matematika")
        
        # Shortcut aksi menu[cite: 4]
        aksi_tambah = QAction("&Tambah (+)", self)
        aksi_kurang = QAction("&Kurang (-)", self)
        aksi_kali = QAction("&Kali (*)", self)
        aksi_bagi = QAction("&Bagi (/)", self)
        
        menu_operasi.addAction(aksi_tambah)
        menu_operasi.addAction(aksi_kurang)
        menu_operasi.addAction(aksi_kali)
        menu_operasi.addAction(aksi_bagi)

        # 2. Widget Tab
        self.tabs = QTabWidget()
        self.setCentralWidget(self.tabs)

        self.tab_kalkulator = QWidget()
        self.tabs.addTab(self.tab_kalkulator, "Kalkulator")

        # 3. Kombinasi Layout Vertikal (VBox) dan Horisontal (HBox)[cite: 4, 6]
        main_vbox = QVBoxLayout()
        main_vbox.setSpacing(2) # Tampilan widget dipadatkan
        self.tab_kalkulator.setLayout(main_vbox)

        # 4. LineEdit[cite: 4, 6]
        self.display = QLineEdit()
        self.display.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.display.setReadOnly(True)
        self.display.setFixedHeight(40)
        main_vbox.addWidget(self.display)

        # Layout Horisontal untuk tombol Clear (C)
        hbox_top = QHBoxLayout()
        btn_clear = QPushButton("C") # Tombol C untuk Clear All[cite: 5]
        btn_clear.clicked.connect(self.clear_all)
        hbox_top.addWidget(btn_clear)
        main_vbox.addLayout(hbox_top)

        # 5. Widget Grid untuk tombol angka dan operasi[cite: 4, 6]
        grid_layout = QGridLayout()
        grid_layout.setSpacing(2) # Tampilan rapat[cite: 6]
        main_vbox.addLayout(grid_layout)

        # Definisi tombol: Hanya digit NIM dan operasi matematika yang diminta[cite: 2, 3, 5]
        # Digit: 0, 1, 2, 3, 4, 5, 7, 9
        # Operasi: +, -, *, /, X^2, 1/X, sqrt(X)[cite: 3]
        tombol_kalkulator = [
            ('X^2', 0, 0), ('1/X', 0, 1), ('sqrt', 0, 2), ('/', 0, 3),
            ('7', 1, 0),   ('9', 1, 1),   ('*', 1, 3),
            ('4', 2, 0),   ('5', 2, 1),   ('-', 2, 3),
            ('1', 3, 0),   ('2', 3, 1),   ('3', 3, 2),   ('+', 3, 3),
            ('0', 4, 1),   ('=', 4, 3) 
        ]

        for text, row, col in tombol_kalkulator:
            btn = QPushButton(text)
            btn.setFixedSize(65, 40)
            btn.clicked.connect(lambda ch, t=text: self.on_click(t))
            grid_layout.addWidget(btn, row, col)

    def clear_all(self):
        self.display.clear()

    def on_click(self, text):
        current_text = self.display.text()

        # Logika input tombol mouse[cite: 5]
        if text in ['0', '1', '2', '3', '4', '5', '7', '9', '+', '-', '*', '/']:
            self.display.setText(current_text + text)
        elif text == '=':
            try:
                result = str(eval(current_text))
                self.display.setText(result)
            except Exception:
                self.display.setText("Error")
        elif text == 'X^2':
            try:
                result = str(float(current_text) ** 2)
                self.display.setText(result)
            except Exception:
                self.display.setText("Error")
        elif text == '1/X':
            try:
                result = str(1 / float(current_text))
                self.display.setText(result)
            except Exception:
                self.display.setText("Error")
        elif text == 'sqrt':
            try:
                result = str(math.sqrt(float(current_text)))
                self.display.setText(result)
            except Exception:
                self.display.setText("Error")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = KalkulatorUTS()
    window.show()
    sys.exit(app.exec())