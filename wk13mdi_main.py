import sys
from PyQt6 import QtWidgets
from wk13mdi import *


class MyForm(QtWidgets.QMainWindow):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.mdiArea.addSubWindow(self.ui.subwindow)
        self.ui.mdiArea.addSubWindow(self.ui.subwindow_2)

        self.ui.pushButton.clicked.connect(self.displayNext)
        self.ui.pushButton_2.clicked.connect(self.displayPrevious)
        self.ui.pushButton_3.clicked.connect(self.closeAll)
        self.ui.pushButton_4.clicked.connect(self.cascadeArrange)
        self.ui.pushButton_5.clicked.connect(self.tileArrange)
        self.ui.pushButton_6.clicked.connect(self.subWindowView)
        self.ui.pushButton_7.clicked.connect(self.tabbedView)

        self.ui.actionFirst_Window.triggered.connect(self.displayNext)
        self.ui.actionSecond_Window.triggered.connect(self.displayPrevious)

    def displayNext(self):
        self.ui.mdiArea.activateNextSubWindow()

    def displayPrevious(self):
        self.ui.mdiArea.activatePreviousSubWindow()

    def closeAll(self):
        self.ui.mdiArea.closeAllSubWindows()

    def cascadeArrange(self):
        self.ui.mdiArea.cascadeSubWindows()

    def tileArrange(self):
        self.ui.mdiArea.tileSubWindows()

    def subWindowView(self):
        # Di PyQt6, enum ViewMode harus diakses secara penuh
        self.ui.mdiArea.setViewMode(
            QtWidgets.QMdiArea.ViewMode.SubWindowView
        )

    def tabbedView(self):
        self.ui.mdiArea.setViewMode(QtWidgets.QMdiArea.ViewMode.TabbedView)


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    myapp = MyForm()
    myapp.show()
    sys.exit(app.exec())  # Di PyQt6 menggunakan exec() tanpa underscore
