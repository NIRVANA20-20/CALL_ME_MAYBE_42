from typing import TextIO, TypeVar
from pydantic import BaseModel, TypeAdapter
from json import load

T = TypeVar("T", bound=BaseModel)


class ReadJson:

    @staticmethod
    def read_file(file_json_name: str, model: type[T]) -> list[T]:
        file: TextIO = ReadJson.open_file(file_json_name)
        if file:
            try:
                with file as f:
                    data: list[dict[str, str | dict[str, str]]] = load(f)
            except Exception as e:
                print(type(e))
            else:
                return TypeAdapter(list[model]).validate_python(data)
        return []

    @staticmethod
    def open_file(name_file: str) -> TextIO:
        try:
            return open(name_file, "r", encoding="utf-8")
        except FileNotFoundError:
            raise FileNotFoundError(f"file [{name_file}] does not exist")
