from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QPushButton,
    QLabel,
    QLineEdit,
    QVBoxLayout,
)


class KvadratOyna(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Kvadrat chizish")
        self.resize(320, 360)
        self.setStyleSheet("font-size: 18px")

        self.input_box = QLineEdit("5")
        self.btn = QPushButton("Chizish")
        self.label = QLabel("")
        self.label.setAlignment(Qt.AlignCenter)

        self.vbox = QVBoxLayout()
        self.vbox.addWidget(self.input_box)
        self.vbox.addWidget(self.btn)
        self.vbox.addWidget(self.label, stretch=1)

        self.setLayout(self.vbox)

        self.btn.clicked.connect(self.chizish)

    def chizish(self):
        n = int(self.input_box.text())
        kvadrat = "\n".join([" ".join(["*"] * n) for _ in range(n)])
        self.label.setText(kvadrat)


app = QApplication([])
win = KvadratOyna()
win.show()
app.exec_()