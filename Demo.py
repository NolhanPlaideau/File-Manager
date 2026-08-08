from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QMessageBox, QPushButton, QVBoxLayout, QGridLayout
from PySide6.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Interface")
        self.resize(800, 600)

        # Widget central
        container = QWidget()
        self.setCentralWidget(container)
        menubar = self.menuBar()

        # Layout principal
        layout = QVBoxLayout(container)
        finalLayout = QGridLayout()
        #----------------------------------------------------
        def closeEvent():
            if buttonExit.clicked:
                resp = QMessageBox.question(self,"Infos","Are you sure you want to exit?",QMessageBox.Yes | QMessageBox.No)

                if resp == QMessageBox.Yes:
                    self.close()
                else:
                    self.show()
        #---------------------------------------------------
        buttonExit = QPushButton("Exit Button")
        buttonExit.clicked.connect(closeEvent)

        infoMenu = menubar.addMenu("Info")
        actionInfo = infoMenu.addAction("About")
        actionInfo.triggered.connect(
            lambda: QMessageBox.information(
                self,"Infos","This little logiciel is a file manager, simple but very efficient."))





        l1 = layout.addWidget(buttonExit),


app = QApplication([])

window = MainWindow()
window.show()

app.exec()
