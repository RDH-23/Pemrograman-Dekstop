import os
import sys
from PyQt6 import QtWidgets, uic

basedir = os.path.dirname(__file__)

class MainWindow(QtWidgets.QDialog):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        uic.loadUi(os.path.join(basedir, "Hitung Luas Segitiga.ui"), self)
        self.lineEdit_3.setReadOnly(True)
        self.pushButton.clicked.connect(self.hitung_luas)

    def hitung_luas(self):
        try:
            alas = float(self.lineEdit.text())
            tinggi = float(self.lineEdit_2.text())

            luas = 0.5 * alas * tinggi

            self.lineEdit_3.setText(str(luas))
        except ValueError:
            self.lineEdit_3.setText("Input harus angka")

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
