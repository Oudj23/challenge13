import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLineEdit, QPushButton, QLabel, QMessageBox
)


class CalculatorApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Simple PyQt5 Calculator")
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        self.input1 = QLineEdit(self)
        self.input2 = QLineEdit(self)
        self.input1.setPlaceholderText("Enter first number")
        self.input2.setPlaceholderText("Enter second number")

        layout.addWidget(self.input1)
        layout.addWidget(self.input2)

        button_layout = QHBoxLayout()

        self.sum_button = QPushButton("Sum")
        self.sub_button = QPushButton("Subtraction")
        self.mul_button = QPushButton("Multiplication")
        self.div_button = QPushButton("Division")

        button_layout.addWidget(self.sum_button)
        button_layout.addWidget(self.sub_button)
        button_layout.addWidget(self.mul_button)
        button_layout.addWidget(self.div_button)

        layout.addLayout(button_layout)

        self.result_label = QLabel("Result will be shown here")
        layout.addWidget(self.result_label)

        self.setLayout(layout)
        self.sum_button.clicked.connect(self.calculate_sum)
        self.sub_button.clicked.connect(self.calculate_subtraction)
        self.mul_button.clicked.connect(self.calculate_multiplication)
        self.div_button.clicked.connect(self.calculate_division)

    def get_inputs(self):
        try:
            num1 = float(self.input1.text())
            num2 = float(self.input2.text())
            return num1, num2
        except ValueError:
            QMessageBox.critical(self, "Input Error", "Please enter valid numbers.")
            return None, None

    def calculate_sum(self):
        num1, num2 = self.get_inputs()
        if num1 is not None:
            result = num1 + num2
            self.show_result(result)

    def calculate_subtraction(self):
        num1, num2 = self.get_inputs()
        if num1 is not None:
            result = num1 - num2
            self.show_result(result)

    def calculate_multiplication(self):
        num1, num2 = self.get_inputs()
        if num1 is not None:
            result = num1 * num2
            self.show_result(result)

    def calculate_division(self):
        num1, num2 = self.get_inputs()
        if num1 is not None:
            try:
                result = num1 / num2
                self.show_result(result)
            except ZeroDivisionError:
                QMessageBox.warning(self, "Math Error", "Cannot divide by zero.")

    def show_result(self, result):
        self.result_label.setText(f"Result: {result}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CalculatorApp()
    window.show()
    sys.exit(app.exec_())
