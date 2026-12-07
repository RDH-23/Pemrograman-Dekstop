import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QLineEdit, QRadioButton, QPushButton, QLabel

class MyForm(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Menghitung Luas Segitiga")
        self.resize(290, 200)
        
        #self.radioButton = QRadioButton(self)
        #self.radioButton.setGeometry(60, 110, 95, 20)
        #self.radioButton_2 = QRadioButton(self)
        #self.radioButton_2.setGeometry(60, 150, 95, 20)
        #self.radioButton_3 = QRadioButton(self)
        #self.radioButton_3.setGeometry(60, 190, 95, 20)
        #self.radioButton_4 = QRadioButton(self)
        #self.radioButton_4.setGeometry(60, 230, 95, 20)
        
        self.label = QLabel(self)
        self.label.setGeometry(20, 110, 121, 16)
        self.label_2 = QLabel(self)
        self.label_2.setGeometry(20, 30, 131, 16)
        self.lineEdit = QLineEdit(self)
        self.lineEdit.setGeometry(160, 30, 113, 22)
        self.lineEdit_2 = QLineEdit(self)
        self.lineEdit_2.setGeometry(160, 70, 113, 22)
        self.pushButton = QPushButton(self)
        self.pushButton.setGeometry(120, 150, 93, 28)
        self.label_3 = QLabel(self)
        self.label_3.setGeometry(20, 70, 131, 16)
        
        #self.radioButton.setText("Tambah")
        #self.radioButton_2.setText("Kurang")
        #self.radioButton_3.setText("Kali")
        #self.radioButton_4.setText("Bagi")

        self.label.setText("TextLabel")
        self.label_2.setText("Alas")
        self.pushButton.setText("PushButton")
        self.label_3.setText("Tinggi")
        self.pushButton.clicked.connect(self.calculate)
    
    def calculate(self):
        result = 0
        if len(self.lineEdit.text()) != 0:
            a = int(self.lineEdit.text())
        else:
            a = 0
        if len(self.lineEdit_2.text()) != 0:
            b = int(self.lineEdit_2.text())
        else:
            b = 0
        result = (1/2)*a*b
            
        self.label.setText("Luas Segitiga: " + str(result))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    myapp = MyForm()
    myapp.show()
    app.exec()
