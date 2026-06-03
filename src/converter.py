from markitdown import MarkItDown

from .abstractions import ConverterInterface


class MarkitdownConverter(ConverterInterface):
    def __init__(self):
        self._engine = MarkItDown()

    def convert(self, input_path: str, output_path: str) -> str:
        result = self._engine.convert(input_path)
        content = result.text_content

        with open(output_path, "w", encoding="utf-8") as f:
            f.write(content)

        return content
