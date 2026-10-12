import sys
from pathlib import Path

from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QFontDatabase, QFont

from session_window import SessionWindow

BASE_DIR = Path(__file__).resolve().parent
FONTS_DIR = BASE_DIR / "assets" / "fonts"

FONT_FILES = [
    "Jacquard12-Regular.ttf",
    "SpaceMono-Regular.ttf",
    "SpaceMono-Bold.ttf",
]


def load_fonts():
    for filename in FONT_FILES:
        font_path = FONTS_DIR / filename
        font_id = QFontDatabase.addApplicationFont(str(font_path))


app = QApplication(sys.argv)

load_fonts()
app.setFont(QFont("Space Mono", 10))

with open(BASE_DIR / "styles.qss", encoding="utf-8") as file:
    app.setStyleSheet(file.read())

window = SessionWindow()
window.show()

sys.exit(app.exec())