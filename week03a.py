import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QLabel, QMainWindow
# 3 baris import

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My App")
        widget = QLabel("Selamat Siang")#pembahasan saat ini
        font = widget.font()
        font.setPointSize(50) #mengubah ukuran font
        widget.setFont(font) #mengubah jenis font yang digunakan
        widget.setAlignment(Qt.AlignmentFlag.AlignCenter) #mengatur letak; H=horizontal; V=vertikal
        self.setCentralWidget(widget)


app = QApplication(sys.argv)
window = MainWindow()
window.show()
app.exec()
