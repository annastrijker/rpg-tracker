from PySide6.QtWidgets import (
    QFrame,
    QLabel,
    QVBoxLayout,
)
from PySide6.QtCore import Qt

class TotalStatCard(QFrame):
    def __init__(self, title: str = "Total 20s", value: str = "0", parent=None):
        super().__init__(parent)
        self.setObjectName("statCard")
        self.setFixedHeight(150)

        self.title_label = QLabel(title)
        self.title_label.setObjectName("statTitle")
        self.title_label.setAlignment(Qt.AlignLeft | Qt.AlignTop)

        self.value_label = QLabel(value)
        self.value_label.setObjectName("statValue")
        self.value_label.setAlignment(Qt.AlignCenter)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.addWidget(self.title_label)
        layout.addWidget(self.value_label, stretch=1)

    def set_value(self, value):
        self.value_label.setText(str(value))