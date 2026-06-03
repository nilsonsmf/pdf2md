class DarkTheme:
    BG = "#1e1e2e"
    SURFACE = "#2b2b3d"
    SURFACE2 = "#35354a"
    PRIMARY = "#89b4fa"
    PRIMARY_HOVER = "#9fc5ff"
    PRIMARY_PRESSED = "#6a9fdf"
    TEXT = "#cdd6f4"
    SUBTEXT = "#a6adc8"
    BORDER = "#45475a"
    ERROR = "#f38ba8"
    SUCCESS = "#a6e3a1"

    @classmethod
    def get_stylesheet(cls):
        return f"""
        QMainWindow {{
            background-color: {cls.BG};
        }}
        QWidget {{
            color: {cls.TEXT};
            font-family: 'Segoe UI', 'SF Pro Text', -apple-system, sans-serif;
            font-size: 13px;
        }}
        QWidget#centralWidget {{
            background-color: {cls.BG};
        }}
        QLabel {{
            background: transparent;
            color: {cls.TEXT};
        }}
        QLabel#subtitle {{
            color: {cls.SUBTEXT};
            font-size: 13px;
        }}
        QPushButton {{
            background-color: {cls.PRIMARY};
            color: {cls.BG};
            border: none;
            padding: 10px 28px;
            border-radius: 8px;
            font-weight: bold;
            font-size: 14px;
        }}
        QPushButton:hover {{
            background-color: {cls.PRIMARY_HOVER};
        }}
        QPushButton:pressed {{
            background-color: {cls.PRIMARY_PRESSED};
        }}
        QPushButton:disabled {{
            background-color: {cls.SURFACE2};
            color: {cls.SUBTEXT};
        }}
        QPushButton#browseBtn {{
            background-color: {cls.SURFACE2};
            color: {cls.TEXT};
            border: 2px solid {cls.BORDER};
            border-radius: 8px;
            padding: 8px 18px;
            font-weight: normal;
            font-size: 13px;
        }}
        QPushButton#browseBtn:hover {{
            border-color: {cls.PRIMARY};
            color: {cls.PRIMARY};
        }}
        QLineEdit {{
            background-color: {cls.SURFACE};
            color: {cls.TEXT};
            border: 2px solid {cls.BORDER};
            border-radius: 8px;
            padding: 8px 12px;
            font-size: 13px;
        }}
        QLineEdit:focus {{
            border-color: {cls.PRIMARY};
        }}
        QLineEdit:disabled {{
            background-color: {cls.SURFACE2};
            color: {cls.SUBTEXT};
        }}
        QTextEdit {{
            background-color: {cls.SURFACE};
            color: {cls.TEXT};
            border: 2px solid {cls.BORDER};
            border-radius: 8px;
            padding: 8px;
            font-family: 'Cascadia Code', 'Fira Code', 'JetBrains Mono', monospace;
            font-size: 12px;
        }}
        QTextEdit:focus {{
            border-color: {cls.PRIMARY};
        }}
        QProgressBar {{
            background-color: {cls.SURFACE};
            border: none;
            border-radius: 6px;
            height: 8px;
            text-align: center;
            font-size: 10px;
            color: {cls.TEXT};
        }}
        QProgressBar::chunk {{
            background-color: {cls.PRIMARY};
            border-radius: 6px;
        }}
        QFrame#dropArea {{
            background-color: {cls.SURFACE};
            border: 2px dashed {cls.BORDER};
            border-radius: 16px;
            padding: 20px;
        }}
        QFrame#dropArea:hover, QFrame#dropArea[dragOver="true"] {{
            border-color: {cls.PRIMARY};
            background-color: {cls.SURFACE2};
        }}
        """
