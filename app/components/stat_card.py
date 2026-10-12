from PySide6.QtWidgets import (
    QFrame,
    QLabel,
    QVBoxLayout,
)


class StatCard(QFrame):
    def __init__(self, title, value="0", parent=None):
        super().__init__(parent)

        self.setObjectName("statCard")

        layout = QVBoxLayout(self)

        self.title_label = QLabel(title)
        self.value_label = QLabel(str(value))

        self.title_label.setObjectName("statTitle")
        self.value_label.setObjectName("statValue")

        layout.addWidget(self.title_label)
        layout.addWidget(self.value_label)

    def set_value(self, value):
        self.value_label.setText(str(value))