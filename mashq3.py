from PyQt5.QtWidgets import (
    QApplication,
    QLabel,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)


class MatnTahlilOyna(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Matn tahlil dasturi")
        self.resize(460, 380)
        self.setStyleSheet("font-size: 15px")

        self.text_edit = QTextEdit()
        self.text_edit.setPlainText(
            "Men eng yaxshi dasturchi bo'laman. Chunki men "
            "muntazam shug'ullanaman, hech ham to'xtamayman"
        )

        self.label = QLabel(
            "So'zlar soni: 0\nHarflar soni: 0\nBelgilar soni: 0"
        )
        self.btn = QPushButton("Hisobla")

        self.vbox = QVBoxLayout()
        self.vbox.addWidget(self.text_edit, stretch=1)
        self.vbox.addWidget(self.label)
        self.vbox.addWidget(self.btn)

        self.setLayout(self.vbox)

        self.btn.clicked.connect(self.hisobla)

    def hisobla(self):
        text = self.text_edit.toPlainText()
        words = len(text.split())
        letters = sum(ch.isalpha() for ch in text)
        chars = len(text)

        self.label.setText(
            f"So'zlar soni: {words}\n"
            f"Harflar soni: {letters}\n"
            f"Belgilar soni: {chars}"
        )


app = QApplication([])
win = MatnTahlilOyna()
win.show()
app.exec_()