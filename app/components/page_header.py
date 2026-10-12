from PySide6.QtWidgets import QWidget, QLabel, QHBoxLayout
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt


class PageHeader(QWidget):
    def __init__(self, icon_path, title, badge_text=None, parent=None):
        super().__init__(parent)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(12)

        icon = QLabel()
        icon.setPixmap(QPixmap(icon_path))
        icon.setFixedSize(32, 32)
        icon.setScaledContents(True)

        title_label = QLabel(title)
        title_label.setObjectName("pageTitle")

        self.badge_label = QLabel(badge_text or "")
        self.badge_label.setObjectName("headerBadge")
        self.badge_label.setVisible(bool(badge_text))

        layout.addWidget(icon)
        layout.addWidget(title_label)
        layout.addWidget(self.badge_label, alignment=Qt.AlignVCenter)
        layout.addStretch()

    def set_badge(self, text: str):
        self.badge_label.setText(text)
        self.badge_label.setVisible(bool(text))