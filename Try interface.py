from PySide6.QtWidgets import QApplication, QMainWindow, QWidget,QVBoxLayout, QHBoxLayout,QLabel, QPushButton,QLineEdit, QTextEdit,QSlider, QProgressBar,QComboBox, QListWidget,QRadioButton, QCheckBox
from PySide6.QtCore import Qt

# -------------------------------------------------------------------- All function
def do_something():
    print("the button has been pressed")

# -------------------------------------------------------------------- Interface
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("PySide6")

        # Widget central
        container = QWidget()
        self.setCentralWidget(container)

        # Layout principal
        layout = QVBoxLayout(container)
        # --------------------------------------------------------------------
        # Label
        label1 = QLabel("One")
        label1.setAlignment(Qt.AlignCenter)
        # --------------------------------------------------------------------
        # Bouton
        button = QPushButton("Click here")
        button.clicked.connect(do_something)
        #button.clicked.connect(lambda: print("button has been pressed)
        # --------------------------------------------------------------------
        # Champ de texte
        """
        line_edit = QLineEdit()
        """
        # --------------------------------------------------------------------
        # Zone de texte
        """
        text_edit = QTextEdit()
        """
        # --------------------------------------------------------------------
        # ComboBox
        """
        combo_box = QComboBox()
        combo_box.addItems(["coco", "banane", "pomme"])
        """
        # --------------------------------------------------------------------
        # Liste
        listWidget = QListWidget()
        listWidget.addItems(["coco", "banane", "pomme"])

        listWidget.itemClicked.connect(lambda Item:print(f"An item has been clicked {Item.text()}"))
        listWidget.itemDoubleClicked.connect(lambda Item: print(f"An item has been double-clicked {Item.text()}"))
        # --------------------------------------------------------------------
        # CheckBox
        """
        checkbox_widget = QWidget()
        checkbox_layout = QHBoxLayout(checkbox_widget)

        checkbox_layout.addWidget(QCheckBox("Coco"))
        checkbox_layout.addWidget(QCheckBox("Banane"))
        checkbox_layout.addWidget(QCheckBox("Pomme"))
        """
        # --------------------------------------------------------------------
        # RadioButton
        radio_widget = QWidget()
        radio_layout = QHBoxLayout(radio_widget)

        radio1 = QRadioButton("Coco")
        radio2 = QRadioButton("Banane")
        radio3 = QRadioButton("Pomme")

        def radio_changed(radio, checked):
            if checked:
                print("Radio button sélectionné :", radio.text())

        for radio in (radio1, radio2, radio3):
            #radio.clicked.connect(        renvoie la valeur même si tu cliques sur le même
            radio.toggled.connect(
                lambda checked, r=radio: radio_changed(r, checked)
            )
            radio_layout.addWidget(radio)
        # --------------------------------------------------------------------
        # Slider
        """
        slider = QSlider(Qt.Horizontal)
        slider.setRange(0, 100)
        """
        # --------------------------------------------------------------------
        # Ajout des widgets au layout principal
        layout.addWidget(label1)
        layout.addWidget(button)
        layout.addWidget(listWidget)
        layout.addWidget(radio_widget)

        """
        layout.addWidget(line_edit)
        layout.addWidget(text_edit)
        layout.addWidget(combo_box)
        layout.addWidget(checkbox_widget)
        layout.addWidget(slider)
        """


app = QApplication([])

window = MainWindow()
window.show()

app.exec()