import sys

from PyQt6.QtWidgets import (
    QApplication,
    QLineEdit,
    QListWidget,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Simple App")

        self.input = QLineEdit()
        self.button = QPushButton("Add")
        self.list = QListWidget()

        layout = QVBoxLayout(self)
        layout.addWidget(self.input)
        layout.addWidget(self.button)
        layout.addWidget(self.list)

        self.button.clicked.connect(self.add_item)
        self.input.returnPressed.connect(self.add_item)

    def add_item(self):
        text = self.input.text().strip()
        if text:
            self.list.addItem(text)
            self.input.clear()


app = QApplication(sys.argv)
window = Window()
window.show()
sys.exit(app.exec())
