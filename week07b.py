import os
import sys
from PyQt6 import QtCore, QtGui, QtWidgets, uic
basedir = os.path.dirname(__file__)

class MainWindow(QtWidgets.QDialog):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        uic.loadUi(os.path.join(basedir, "Hitung Luas Segitiga.ui"), self)
        self.pushButton.clicked.connect(self.btn_clicked)

    def btn_clicked(self):
        self.lineEdit.setText(12*12)

app = QtWidgets.QApplication(sys.argv)
window = MainWindow()
window.show()
app.exec()
