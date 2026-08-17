from typing import TextIO
from json import load


class ReadJson:

    @staticmethod
    def read_file(file_json_name: str) -> list[dict[str, str]]:
        file: TextIO = ReadJson.open_file(file_json_name)
        if file:
            try:
                with file as f:
                    data: list[dict[str, str]] = load(f)
            except Exception as e:
                print(type(e))
            else:
                return data
        return []

    @staticmethod
    def open_file(name_file: str) -> TextIO:
        try:
            return open(name_file, "r", encoding="utf-8")
        except FileNotFoundError:
            raise FileNotFoundError(f"file [{name_file}] does not exist")
