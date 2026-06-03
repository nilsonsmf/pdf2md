from PyQt5.QtCore import QThread, pyqtSignal

from .abstractions import ConverterInterface


class ConversionWorker(QThread):
    progress = pyqtSignal(int)
    finished = pyqtSignal(str)
    error = pyqtSignal(str)

    def __init__(self, converter: ConverterInterface, input_path: str, output_path: str):
        super().__init__()
        self._converter = converter
        self._input_path = input_path
        self._output_path = output_path

    def run(self):
        try:
            self.progress.emit(30)
            self._converter.convert(self._input_path, self._output_path)
            self.progress.emit(100)
            self.finished.emit(self._output_path)
        except Exception as e:
            self.error.emit(str(e))
