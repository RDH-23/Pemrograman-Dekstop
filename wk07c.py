import random
import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QMainWindow
from test1 import Ui_MainWindow

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.show()
        self.pushButton.pressed.connect(self.update_label)
    def update_label(self):
        self.label_2.setText("Hello " + self.lineEdit.text())

app = QApplication(sys.argv)
w = MainWindow()
app.exec()
