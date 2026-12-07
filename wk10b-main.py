import sys
import sqlite3

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem
from week10b import Ui_MainWindow
from PyQt6.QtSql import QSqlDatabase, QSqlQuery, QSqlQueryModel



class MainWindow(QMainWindow, Ui_MainWindow):
    recno = 0
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.show()
        
        self.db = QSqlDatabase.addDatabase('QSQLITE')
        self.db.setDatabaseName('test.sqlite')
        self.db.open()

        self.model = QSqlQueryModel(self)
        self.model.setQuery("select * from product")
        self.record = self.model.record(0)
        self.lineEdit.setText(str(self.record.value("id")))
        self.lineEdit_2.setText(str(self.record.value("name")))
        self.lineEdit_3.setText(str(self.record.value("price")))
        self.pushButton.clicked.connect(self.dispFirst)
        self.pushButton_2.clicked.connect(self.dispPrevious)
        self.pushButton_3.clicked.connect(self.dispNext)
        self.pushButton_4.clicked.connect(self.dispLast)
    def displayRec(self):
        self.record=self.model.record(MainWindow.recno)
        self.lineEdit.setText(str(self.record.value("id")))
        self.lineEdit_2.setText(str(self.record.value("name")))
        self.lineEdit_3.setText(str(self.record.value("price")))   
    def dispFirst(self):
        MainWindow.recno = 0
        self.displayRec()
    def dispPrevious(self):
        MainWindow.recno -= 1
        if MainWindow.recno < 0:
            MainWindow.recno = 0
        self.displayRec()
    def dispLast(self):
        MainWindow.recno = self.model.rowCount()-1
        self.displayRec()
    def dispNext(self):
        MainWindow.recno += 1
        if MainWindow.recno > self.model.rowCount()-1:
            MainWindow.recno = self.model.rowCount()-1
        self.displayRec()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = MainWindow()
    app.exec()
