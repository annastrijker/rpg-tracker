from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout, QHBoxLayout
from PySide6.QtCore import Signal

from components.counter_card import CounterCard


class CharacterCard(QFrame):
    changed = Signal()

    def __init__(self, name: str, parent=None):
        super().__init__(parent)
        self.setObjectName("characterCard")
        self.name = name

        self.counter_20s = CounterCard("20s")
        self.counter_1s = CounterCard("1s")
        self.counter_kills = CounterCard("Kills")

        for counter in (self.counter_20s, self.counter_1s, self.counter_kills):
            counter.changed.connect(lambda _: self.changed.emit())

        title = QLabel(name)
        title.setObjectName("characterTitle")

        row = QHBoxLayout()
        row.setSpacing(10)
        row.addWidget(self.counter_20s)
        row.addWidget(self.counter_1s)
        row.addWidget(self.counter_kills)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 10, 14, 14)
        layout.setSpacing(8)
        layout.addWidget(title)
        layout.addLayout(row)

    @property
    def total_20s(self) -> int:
        return self.counter_20s.value

    @property
    def total_1s(self) -> int:
        return self.counter_1s.value

    @property
    def total_kills(self) -> int:
        return self.counter_kills.value