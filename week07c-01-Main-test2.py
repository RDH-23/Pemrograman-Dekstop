import os  #mengambil path
import sys 
from PyQt6 import QtWidgets, uic #uic untuk user interface compiler 
basedir = os.path.dirname(__file__)

app = QtWidgets.QApplication(sys.argv)
window = uic.loadUi(os.path.join(basedir, "test2.ui"))
window.show()
app.exec()
