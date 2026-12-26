import math
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication,
    QGridLayout,
    QHBoxLayout,
    QLineEdit,
    QPushButton,
    QSizePolicy,
    QVBoxLayout,
    QWidget,
)


class CalculatorUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("python")
        self.resize(340, 380)

        main_layout = QVBoxLayout(self)

        self.display = QLineEdit()
        self.display.setReadOnly(True)
        self.display.setAlignment(Qt.AlignRight)
        self.display.setMinimumHeight(44)
        self.display.setStyleSheet("font-size: 20px; background: white; padding: 4px;")
        main_layout.addWidget(self.display)

        top_layout = QHBoxLayout()
        for text in ("Back", "CE", "C"):
            btn = QPushButton(text)
            btn.setMinimumHeight(38)
            btn.setStyleSheet("font-size: 13px; color: #c00000;")
            btn.clicked.connect(self.on_top_click)
            top_layout.addWidget(btn)
        main_layout.addLayout(top_layout)

        grid = QGridLayout()
        buttons = [
            ("7", 0, 0), ("8", 0, 1), ("9", 0, 2), ("/", 0, 3), ("√", 0, 4),
            ("4", 1, 0), ("5", 1, 1), ("6", 1, 2), ("*", 1, 3), ("x²", 1, 4),
            ("1", 2, 0), ("2", 2, 1), ("3", 2, 2), ("-", 2, 3),
            ("0", 3, 0), ("+/-", 3, 1), (".", 3, 2), ("+", 3, 3),
        ]

        for text, row, col in buttons:
            btn = QPushButton(text)
            btn.setMinimumSize(48, 44)
            color = "#c00000" if text in ("/", "*", "-", "+") else "#1f4e79"
            if text in ("√", "x²", "+/-"):
                color = "#111111"
            btn.setStyleSheet(f"font-size: 14px; color: {color};")
            btn.clicked.connect(self.on_grid_click)
            grid.addWidget(btn, row, col)

        eq_btn = QPushButton("=")
        eq_btn.setMinimumWidth(48)
        eq_btn.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        eq_btn.setStyleSheet("font-size: 16px; color: #c00000;")
        eq_btn.clicked.connect(self.calculate)
        grid.addWidget(eq_btn, 2, 4, 2, 1)

        main_layout.addLayout(grid)

    def on_top_click(self):
        cmd = self.sender().text()
        if cmd == "Back":
            self.display.setText(self.display.text()[:-1])
        elif cmd in ("CE", "C"):
            self.display.clear()

    def on_grid_click(self):
        text = self.sender().text()
        current = self.display.text()

        if text == "+/-":
            if not current:
                return
            if current.startswith("-"):
                self.display.setText(current[1:])
            else:
                self.display.setText("-" + current)
            return

        if text == "√":
            try:
                val = float(current)
                if val < 0:
                    self.display.setText("Error")
                else:
                    res = math.sqrt(val)
                    self.display.setText(str(int(res) if res.is_integer() else round(res, 10)))
            except ValueError:
                self.display.setText("Error")
            return

        if text == "x²":
            try:
                val = float(current)
                res = val ** 2
                self.display.setText(str(int(res) if res.is_integer() else round(res, 10)))
            except ValueError:
                self.display.setText("Error")
            return

        self.display.setText(current + text)

    def calculate(self):
        expr = self.display.text().strip()
        if not expr:
            return
        try:
            allowed = set("0123456789+-*/.() ")
            if not set(expr) <= allowed:
                raise ValueError
            result = eval(expr, {"__builtins__": None}, {})
            if isinstance(result, float) and result.is_integer():
                result = int(result)
            self.display.setText(str(result))
        except Exception:
            self.display.setText("Error")


app = QApplication([])
win = CalculatorUI()
win.show()
app.exec_()