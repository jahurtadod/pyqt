from PyQt6.QtWidgets import QApplication, QWidget
from PyQt6.QtGui import QIcon
import sys


class Window(QWidget):
    def __init__(self):
        super().__init__()

        self.setGeometry(200, 200, 700, 400)
        self.setWindowTitle("UTPL")
        self.setWindowIcon(QIcon('PartOne/images/python.png'))
        # self.setFixedHeight(400)
        # self.setFixedWidth(700)

        self.setStyleSheet('background-color: green')
        self.setStyleSheet('background-color: #202123')
        # self.setWindowOpacity(0.5)


app = QApplication(sys.argv)
window = Window()
window.show()
sys.exit(app.exec())
