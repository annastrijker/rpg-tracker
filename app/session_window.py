from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
)


from components.page_header import PageHeader
from components.total_stat_card import TotalStatCard
from components.player_section import PlayerSection
from datetime import datetime


class SessionWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Session Tracker")
        self.resize(1100, 720)

        central_widget = QWidget()
        layout = QVBoxLayout(central_widget)
        layout.setContentsMargins(70, 40, 70, 40)
        layout.setSpacing(15)

        header = PageHeader(
            "app/assets/icons/session.png",
            "Session",
            datetime.now().strftime("%d/%m/%y"),
        )
        layout.addWidget(header)

        self.total_20s = TotalStatCard("Total 20s", "0")
        self.total_1s = TotalStatCard("Total 1s", "0")
        self.total_kills = TotalStatCard("Total kills", "0")

        stats_layout = QHBoxLayout()
        stats_layout.setSpacing(20)
        stats_layout.addWidget(self.total_20s)
        stats_layout.addWidget(self.total_1s)
        stats_layout.addWidget(self.total_kills)

        layout.addLayout(stats_layout)

        self.players = []

        player = PlayerSection(
            "Player",
            characters=["Char"],
            icon_path="app/assets/icons/player.png",
        )
        player.changed.connect(self.update_totals)
        self.players.append(player)
        layout.addWidget(player)

        layout.addStretch()
        self.update_totals()

        layout.addStretch()

        self.setCentralWidget(central_widget)

    def update_totals(self):
        self.total_20s.set_value(sum(p.total_20s for p in self.players))
        self.total_1s.set_value(sum(p.total_1s for p in self.players))
        self.total_kills.set_value(sum(p.total_kills for p in self.players))