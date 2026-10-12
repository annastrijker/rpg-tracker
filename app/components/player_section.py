from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout, QHBoxLayout
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Signal

from components.character_card import CharacterCard


class PlayerSection(QFrame):
    changed = Signal()

    def __init__(self, player_name: str, characters=None, icon_path=None, parent=None):
        super().__init__(parent)
        self.setObjectName("playerSection")
        self.player_name = player_name
        self.characters: list[CharacterCard] = []

        # cabeçalho: ícone + nome
        header = QHBoxLayout()
        header.setSpacing(8)

        if icon_path:
            icon = QLabel()
            icon.setPixmap(QPixmap(icon_path))
            icon.setFixedSize(24, 24)
            icon.setScaledContents(True)
            header.addWidget(icon)

        name_label = QLabel(player_name)
        name_label.setObjectName("playerName")
        header.addWidget(name_label)
        header.addStretch()

        # área onde os personagens entram
        self.characters_layout = QVBoxLayout()
        self.characters_layout.setSpacing(10)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 12, 14, 14)
        layout.setSpacing(8)
        layout.addLayout(header)
        layout.addLayout(self.characters_layout)

        for name in characters or []:
            self.add_character(name)

    def add_character(self, name: str) -> CharacterCard:
        card = CharacterCard(name)
        card.changed.connect(self.changed)
        self.characters.append(card)
        self.characters_layout.addWidget(card)
        self.changed.emit()
        return card

    def remove_character(self, card: CharacterCard):
        self.characters.remove(card)
        self.characters_layout.removeWidget(card)
        card.deleteLater()
        self.changed.emit()

    @property
    def total_20s(self) -> int:
        return sum(c.total_20s for c in self.characters)

    @property
    def total_1s(self) -> int:
        return sum(c.total_1s for c in self.characters)

    @property
    def total_kills(self) -> int:
        return sum(c.total_kills for c in self.characters)