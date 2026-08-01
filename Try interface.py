from PySide6.QtWidgets import QApplication, QMainWindow, QLabel, QWidget, QVBoxLayout, QPushButton, QLineEdit, QTextEdit, QSlider, QProgressBar, QComboBox, QLineEdit, QLabel, QRadioButton, QCheckBox
#QVBoxLayout Met à la verticale
#QHBoxLayout met à l'horizontale
#QGridLayout le divise en grille
from PySide6.QtCore import Qt

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("PySide6")

        container = QWidget()
        self.setCentralWidget(container)

        layout = QVBoxLayout(container) #QHBoxLayout met à l'horizontale

        label1 = QLabel('One')
        label1.setAlignment(Qt.AlignCenter)

        #QLineEdit, QTextEdit, QSlider, QProgressBar, QComboBox, QLineEdit, QLabel, QRadioButton, QCheckBox
        # Les différents modificateurs disponibles

        button = QPushButton('Click here')
        LineEdit = QLineEdit ()

        TextEdit = QTextEdit()

        ComboBox = QComboBox()
        liste = ["coco","banane","pomme"]
        ComboBox.addItems(liste)

        Slider = QSlider()


        layout.addWidget(label1)
        layout.addWidget(button)
        layout.addWidget(LineEdit)
        layout.addWidget(TextEdit)
        layout.addWidget(ComboBox)
        layout.addWidget(Slider)



app = QApplication()
window = MainWindow()
window.show()

app.exec()