import sys
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton

class DemoWind(QWidget):
    def __init__(self, parent=None):
        QWidget.__init__(self, parent)
        self.setGeometry(300, 300, 350, 100)# satuan pixel, cara baca (jarak dari kiri, jarak dari atas, ukuran panjang, ukuran tinggi)
        self.setWindowTitle('Demo window')
        self.button = QPushButton('Close', self)
        self.button.setGeometry(10, 10, 70, 40)
        self.button.clicked.connect(self.close)

if __name__ == '__main__':
    app = QApplication(sys.argv) # inisiate app dengan qaplication system argumen v
    window = DemoWind() # Create our window intanisiasi demo wind
    window.show() # IMPORTANT!!!!! Windows are hidden by default.
    app.exec() # Start the event loop.
