import sys
from PyQt6.QtWidgets import QApplication, QComboBox, QPushButton, QWidget, QLabel, QLineEdit, QVBoxLayout, QMessageBox


class Calculator(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Calculadora")
        self.setGeometry(100, 100, 300, 200)

        self.base_label = QLabel("Cantidad de impresión:")
        self.base_input = QLineEdit()

        self.calidad_label = QLabel("Calidad de impresión:")
        self.calidad_input = QComboBox()

        self.calidad_input.addItems(["ALTA", "MEDIA", "BAJA"])

        # self.altura_label = QLabel("Altura:")
        # self.altura_input = QLineEdit()

        self.boton_calcular = QPushButton("Calcular")

        self.boton_calcular.clicked.connect(self.calcular_precio)

        layout = QVBoxLayout()

        layout.addWidget(self.base_label)
        layout.addWidget(self.base_input)
        layout.addWidget(self.calidad_label)
        layout.addWidget(self.calidad_input)
        # layout.addWidget(self.altura_label)
        # layout.addWidget(self.altura_input)
        layout.addWidget(self.boton_calcular)

        self.setLayout(layout)

    def calcular_precio(self):
        try:
            cantidad = float(self.base_input.text())
            # tipo = float(self.altura_input.text())
            # Ingresar la logica para calcular
            calidad = self.calidad_input.currentText()
            print(f"Cantidad: {cantidad}, Calidad: {calidad}")
            costoUnidad = 10

            if calidad == "ALTA":
                costoUnidad = 30

            if calidad == "MEDIA":
                costoUnidad = 25

            precio = (cantidad * costoUnidad)

            print(f"El precio de impresion  es: {precio}")
            QMessageBox.information(
                self, "Resultado", f"El precio total es: {precio} dolares")

        except ValueError:
            print("Por favor, ingrese valores numéricos válidos.")
            QMessageBox.warning(
                self, "Error", "Por favor, ingrese valores numéricos válidos.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    calculator = Calculator()
    calculator.show()
    sys.exit(app.exec())
