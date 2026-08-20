import os
from typing import TextIO, TypeVar, Self
from pydantic import BaseModel, TypeAdapter, ValidationError
from json import load

T = TypeVar("T", bound=BaseModel)


class FileManager:
    _instense: Self | None = None

    def __new__(cls) -> Self:
        if cls._instense is None:
            cls._instense = super().__new__(cls)
        return cls._instense

    def __init__(self) -> None:
        self.output_file_path: str
        self.input_prompt_file: str
        self.file_functions_definition: str

    def set_output_file(self, path: str) -> None:
        self.output_file_path = path

    def set_input_file(self, path: str) -> None:
        self.input_prompt_file = path

    def set_function_definition_file(self, path: str) -> None:
        self.file_functions_definition = path

    @staticmethod
    def __file_exists(path: str) -> None:
        exists = os.access(path, os.R_OK)
        if not exists:
            raise FileNotFoundError(f"[{path}] Not found")

    @staticmethod
    def __can_read(path: str) -> None:
        can_read = os.access(path, os.F_OK)
        if not can_read:
            raise PermissionError(
                f"[{path}] Permission denied to read file [{path}]"
            )  # permissions denied

    @staticmethod
    def __can_write(path: str) -> None:
        can_write = os.access(path, os.W_OK)
        if not can_write:
            raise PermissionError(
                f"Permission denied to write in file [{path}]"
            )  # permissions denied

    @classmethod
    def write_to_file(cls, path: str) -> None:
        file: TextIO = FileManager.open_file_to_write(path)
        if file:
            FileManager.__can_write(path)
        pass

    @classmethod
    def read_file(cls, path: str, model: type[T]) -> list[T]:
        file: TextIO = FileManager.open_file_to_read(path)
        if file:
            with file as f:
                data: list[dict[str, str | dict[str, str]]] = load(f)
            if data:
                try:
                    data_return: list[T] = TypeAdapter(list[model]).validate_python(
                        data
                    )  # data return
                except ValidationError as e:
                    raise ValidationError(e)
                return data_return
        return []

    @staticmethod
    def open_file_to_read(path: str) -> TextIO:
        FileManager.__file_exists(path)
        FileManager.__can_read(path)
        return open(path, "r", encoding="utf-8")

    @staticmethod
    def open_file_to_write(path: str) -> TextIO:
        return open(path, "w")
