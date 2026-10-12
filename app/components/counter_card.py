from PySide6.QtWidgets import QFrame, QLabel, QPushButton, QVBoxLayout, QHBoxLayout
from PySide6.QtCore import Qt, Signal


class CounterCard(QFrame):
    changed = Signal(int)

    def __init__(self, title: str, parent=None):
        super().__init__(parent)
        self.setObjectName("counterCard")
        self._value = 0

        title_label = QLabel(title)
        title_label.setObjectName("counterTitle")

        self.value_label = QLabel("0")
        self.value_label.setObjectName("counterValue")
        self.value_label.setAlignment(Qt.AlignCenter)

        self.btn_minus = QPushButton("- 1")
        self.btn_minus.setObjectName("btnMinus")
        self.btn_minus.setCursor(Qt.PointingHandCursor)
        self.btn_minus.clicked.connect(lambda: self.add(-1))

        self.btn_plus = QPushButton("+ 1")
        self.btn_plus.setObjectName("btnPlus")
        self.btn_plus.setCursor(Qt.PointingHandCursor)
        self.btn_plus.clicked.connect(lambda: self.add(1))

        buttons = QHBoxLayout()
        buttons.setSpacing(8)
        buttons.addWidget(self.btn_minus)
        buttons.addWidget(self.btn_plus)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 10, 14, 12)
        layout.setSpacing(4)
        layout.addWidget(title_label)
        layout.addWidget(self.value_label, stretch=1)
        layout.addLayout(buttons)

    @property
    def value(self) -> int:
        return self._value

    def add(self, delta: int):
        self.set_value(max(0, self._value + delta))

    def set_value(self, value: int):
        if value == self._value:
            return
        self._value = value
        self.value_label.setText(str(value))
        self.changed.emit(value)