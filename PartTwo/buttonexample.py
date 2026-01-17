from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QMenu
from PyQt6.QtGui import QIcon, QFont
from PyQt6.QtCore import QSize
import sys


class Window(QWidget):
    def __init__(self):
        super().__init__()

        self.setGeometry(200, 200, 700, 400)
        self.setWindowTitle("PyQt6 QPushButton")
        self.setWindowIcon(QIcon('images/python.png'))

        self.create_button()

    def create_button(self):
        btn = QPushButton("Click", self)
        btn.setGeometry(100, 100, 130, 130)
        btn.setFont(QFont("Times", 14, QFont.Weight.ExtraBold))
        btn.setIcon(QIcon("images/python.png"))
        btn.setIconSize(QSize(36, 36))

        # popup menu
        menu = QMenu()
        menu.setFont(QFont("Times", 14, QFont.Weight.ExtraBold))
        # menu.setStyleSheet('background-color:green')
        # Agregar acciones al menú con lambdas
        # Acción conectada
        menu.addAction("Copy", lambda: self.accion_en_boton("Copy"))
        menu.addAction("Cut", self.accion_en_boton)   # Acción conectada
        menu.addAction("Paste", self.accion_en_boton)  # Acción conectada
        btn.setMenu(menu)

        # menu.addAction("Copy", lambda: self.accion_en_boton("Copy"))
        # menu.addAction("Cut", lambda: self.accion_en_boton("Cut"))
        # menu.addAction("Paste", lambda: self.accion_en_boton("Paste"))

        # btn.setMenu(menu)

    # def accion_en_boton(self):
    #     print("Hemos dado click en una opción del menú")
    def accion_en_boton(self, text):
        print(f"Hemos dado click en una opción del menú: {text}")


app = QApplication(sys.argv)
window = Window()
window.show()
sys.exit(app.exec())
