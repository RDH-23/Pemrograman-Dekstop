import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QCheckBox , QMainWindow

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My App")
        self.setGeometry(100,100,500,100)
        self.widget = QCheckBox("This is a checkbox",self)
        self.widget.setGeometry(10,10,200,50)
        self.widget.setCheckState(Qt.CheckState.Checked)
        # For tristate: widget.setCheckState(Qt.PartiallyChecked)
        # Or:
        self.widget.setTristate(True) #setTristate agar terdapat 3 kondisi
        self.widget.stateChanged.connect(self.show_state)

        self.widget2 = QCheckBox("Mbuh",self)
        self.widget2.setGeometry(10,50,200,50)
        #self.setCentralWidget(widget)
    
    def show_state(self, s):
        print(Qt.CheckState(s) == Qt.CheckState.Checked)
        print(s)

app = QApplication(sys.argv)
window = MainWindow()
window.show()
app.exec()
