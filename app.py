#!/usr/bin/env python3
import sys

from PyQt5.QtWidgets import QApplication

from src.converter import MarkitdownConverter
from src.main_window import MainWindow
from src.theme import DarkTheme


def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setStyleSheet(DarkTheme.get_stylesheet())

    converter = MarkitdownConverter()
    window = MainWindow(converter)
    window.show()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
