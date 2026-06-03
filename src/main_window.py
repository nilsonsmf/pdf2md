import os

from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QDragEnterEvent, QDropEvent, QFont
from PyQt5.QtWidgets import (
    QFileDialog, QFrame, QHBoxLayout, QLabel,
    QLineEdit, QMainWindow, QProgressBar, QPushButton,
    QTextEdit, QVBoxLayout, QWidget,
)

from .abstractions import ConverterInterface
from .worker import ConversionWorker


class DropArea(QFrame):
    file_dropped = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.setObjectName("dropArea")
        self.setAcceptDrops(True)
        self.setMinimumHeight(180)

        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(8)

        self._icon = QLabel("📄")
        icon_font = QFont()
        icon_font.setPointSize(36)
        self._icon.setFont(icon_font)
        self._icon.setAlignment(Qt.AlignCenter)
        layout.addWidget(self._icon)

        self._title = QLabel("Drop PDF here")
        title_font = QFont()
        title_font.setPointSize(15)
        title_font.setBold(True)
        self._title.setFont(title_font)
        self._title.setAlignment(Qt.AlignCenter)
        layout.addWidget(self._title)

        self._hint = QLabel("or select a file using the Browse button below")
        self._hint.setObjectName("subtitle")
        self._hint.setAlignment(Qt.AlignCenter)
        layout.addWidget(self._hint)

    def set_file_name(self, name: str):
        self._title.setText(f"📄 {name}")

    def dragEnterEvent(self, event: QDragEnterEvent):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
            self.setProperty("dragOver", True)
            self.style().unpolish(self)
            self.style().polish(self)

    def dragLeaveEvent(self, event):
        self.setProperty("dragOver", False)
        self.style().unpolish(self)
        self.style().polish(self)

    def dropEvent(self, event: QDropEvent):
        self.setProperty("dragOver", False)
        self.style().unpolish(self)
        self.style().polish(self)

        urls = event.mimeData().urls()
        if urls:
            path = urls[0].toLocalFile()
            if path.lower().endswith(".pdf"):
                self.file_dropped.emit(path)


class MainWindow(QMainWindow):
    def __init__(self, converter: ConverterInterface):
        super().__init__()
        self._converter = converter
        self._worker = None
        self._setup_ui()
        self._connect_signals()

    def _setup_ui(self):
        self.setWindowTitle("PDF to Markdown Converter")
        self.setMinimumSize(680, 560)

        central = QWidget()
        central.setObjectName("centralWidget")
        self.setCentralWidget(central)

        layout = QVBoxLayout(central)
        layout.setContentsMargins(28, 28, 28, 28)
        layout.setSpacing(16)

        # Header
        header = QLabel("PDF → Markdown")
        header_font = QFont()
        header_font.setPointSize(22)
        header_font.setBold(True)
        header.setFont(header_font)
        header.setAlignment(Qt.AlignCenter)
        layout.addWidget(header)

        subtitle = QLabel("Convert PDF documents to clean Markdown")
        subtitle.setObjectName("subtitle")
        subtitle.setAlignment(Qt.AlignCenter)
        layout.addWidget(subtitle)

        # Drop area
        self._drop_area = DropArea()
        layout.addWidget(self._drop_area)

        # Input file
        input_layout = QHBoxLayout()
        input_layout.setSpacing(8)

        self._input_path = QLineEdit()
        self._input_path.setPlaceholderText("Select a PDF file...")
        self._input_path.setReadOnly(True)
        input_layout.addWidget(self._input_path)

        self._browse_input_btn = QPushButton("Browse")
        self._browse_input_btn.setObjectName("browseBtn")
        input_layout.addWidget(self._browse_input_btn)
        layout.addLayout(input_layout)

        # Output directory
        output_layout = QHBoxLayout()
        output_layout.setSpacing(8)

        self._output_path = QLineEdit()
        self._output_path.setPlaceholderText("Output directory (defaults to same as input)")
        output_layout.addWidget(self._output_path)

        self._browse_output_btn = QPushButton("Browse")
        self._browse_output_btn.setObjectName("browseBtn")
        output_layout.addWidget(self._browse_output_btn)
        layout.addLayout(output_layout)

        # Convert button
        self._convert_btn = QPushButton("Convert to Markdown")
        self._convert_btn.setMinimumHeight(50)
        self._convert_btn.setCursor(Qt.PointingHandCursor)
        layout.addWidget(self._convert_btn)

        # Progress
        self._progress = QProgressBar()
        self._progress.setVisible(False)
        self._progress.setTextVisible(False)
        layout.addWidget(self._progress)

        # Status log
        self._log = QTextEdit()
        self._log.setReadOnly(True)
        self._log.setMaximumHeight(180)
        self._log.setPlaceholderText("Status log...")
        layout.addWidget(self._log)

    def _connect_signals(self):
        self._drop_area.file_dropped.connect(self._on_file_dropped)
        self._browse_input_btn.clicked.connect(self._browse_input)
        self._browse_output_btn.clicked.connect(self._browse_output)
        self._convert_btn.clicked.connect(self._convert)

    def _on_file_dropped(self, path: str):
        self._input_path.setText(path)
        self._drop_area.set_file_name(os.path.basename(path))
        self._log.append(f"✓ Selected: {os.path.basename(path)}")

    def _browse_input(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "Select PDF", "", "PDF Files (*.pdf)"
        )
        if path:
            self._on_file_dropped(path)

    def _browse_output(self):
        path = QFileDialog.getExistingDirectory(
            self, "Select Output Directory"
        )
        if path:
            self._output_path.setText(path)

    def _convert(self):
        input_path = self._input_path.text()
        if not input_path:
            self._log.append("⚠ Please select a PDF file first.")
            return

        output_dir = self._output_path.text().strip()
        if not output_dir:
            output_dir = os.path.dirname(input_path)

        base = os.path.splitext(os.path.basename(input_path))[0]
        output_path = os.path.join(output_dir, f"{base}.md")

        self._set_converting_state(True)
        self._log.append(f"↳ Converting: {os.path.basename(input_path)}")

        self._worker = ConversionWorker(self._converter, input_path, output_path)
        self._worker.progress.connect(self._progress.setValue)
        self._worker.finished.connect(self._on_finished)
        self._worker.error.connect(self._on_error)
        self._worker.start()

    def _set_converting_state(self, converting: bool):
        self._convert_btn.setEnabled(not converting)
        self._progress.setVisible(converting)
        self._progress.setValue(0)

    def _on_finished(self, output_path: str):
        self._set_converting_state(False)
        self._log.append(f"✓ Saved: {output_path}")

    def _on_error(self, msg: str):
        self._set_converting_state(False)
        self._log.append(f"✗ Error: {msg}")
