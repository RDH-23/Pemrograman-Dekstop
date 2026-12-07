import sys
import sqlite3

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem
from week09c import Ui_Dialog



class MainWindow(QMainWindow, Ui_Dialog):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.show()
        
        self.connection = sqlite3.connect('test.sqlite')
        self.cursor = self.connection.cursor()
        self.cursor.execute("SELECT * from product")
        self.rows = self.cursor.fetchall()
        for row in self.rows:
            inx = self.rows.index(row)
            self.tableWidget.insertRow(inx)
            self.tableWidget.setItem(inx, 0, QTableWidgetItem(str(row[0])))
            self.tableWidget.setItem(inx, 1, QTableWidgetItem(row[1]))
            self.tableWidget.setItem(inx, 2, QTableWidgetItem(str(row[2])))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = MainWindow()
    app.exec()
