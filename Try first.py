from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QMessageBox, QPushButton, QVBoxLayout
from PySide6.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Interface")
        self.resize(800, 600)

        menubar = self.menuBar()
        # --------------------------------------------------------------------
        fileMenu = menubar.addMenu("File")

        submenu = fileMenu.addMenu("SubMenu")
        exitAction = fileMenu.addAction("Exit")
        # --------------------------------------------------------------------
        editMenu = menubar.addMenu("Edit")
        # --------------------------------------------------------------------
        helpMenu = menubar.addMenu("Help")

        aboutAction = helpMenu.addAction("About")

        exitAction.triggered.connect(self.close)
        aboutAction.triggered.connect(lambda: QMessageBox.information(self,"Info","This is a tutorial"))

# --------------------------------------------------------------------
        button = QPushButton("Show message")
        button.clicked.connect(self.ask_yes_no)

        self.setCentralWidget(button)

    def ask_yes_no(self):
        reply = QMessageBox.question(self,"Question","Do you like Python?",QMessageBox.Yes | QMessageBox.No)

        if reply == QMessageBox.Yes:
            print("User likes Python")
        else:
            print("User doesn't like Python")


app = QApplication([])
window = MainWindow()
window.show()
app.exec()