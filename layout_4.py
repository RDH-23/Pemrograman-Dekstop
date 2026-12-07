import sys

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QVBoxLayout,
    QWidget,
)

from layout_colorwidget import Color


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("My App")

        layout1 = QHBoxLayout()
        layout2 = QVBoxLayout()
        layout3 = QVBoxLayout()
        layout4 = QVBoxLayout()

        layout2.addWidget(Color("gold"))
        layout2.addWidget(Color("silver"))
        layout2.addWidget(Color("mint"))

        layout1.addLayout(layout2)

        #layout1.addWidget(Color("green"))

        layout3.addWidget(Color("green"))
        layout3.addWidget(Color("orange"))
        layout3.addWidget(Color("purple"))

        layout1.addLayout(layout3)

        layout4.addWidget(Color("black"))
        layout4.addWidget(Color("white"))
        layout4.addWidget(Color("pink"))

        layout1.addLayout(layout4)

        widget = QWidget()
        widget.setLayout(layout1)
        self.setCentralWidget(widget)


app = QApplication(sys.argv)

window = MainWindow()
window.show()

app.exec()
