from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class JuftSonlarOyna(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Juft sonlarni chiqarish")
        self.resize(420, 300)
        self.setStyleSheet("font-size: 16px")

        self.input_box = QLineEdit("2 3 4 6 7 11 100")
        self.btn = QPushButton("Juft sonlarni chiqarish")
        self.label = QLabel("")
        self.label.setAlignment(Qt.AlignCenter)

        self.vbox = QVBoxLayout()
        self.vbox.addWidget(self.input_box)
        self.vbox.addWidget(self.btn)
        self.vbox.addWidget(self.label, stretch=1)

        self.setLayout(self.vbox)

        self.btn.clicked.connect(self.chiqarish)

    def chiqarish(self):
        sonlar = [int(x) for x in self.input_box.text().split() if x.lstrip("-").isdigit()]
        juft = [str(n) for n in sonlar if n % 2 == 0]
        self.label.setText(" ".join(juft))


app = QApplication([])
win = JuftSonlarOyna()
win.show()
app.exec_()