from abc import ABC, abstractmethod


class ConverterInterface(ABC):
    @abstractmethod
    def convert(self, input_path: str, output_path: str) -> str:
        ...
