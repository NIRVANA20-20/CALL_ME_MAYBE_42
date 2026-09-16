from src.functionCall import (
    FunctionCallModel,
    FunctionCallRootModel,
    FunctionDefinitionRootModel,
)

from .project_types import T_B
from pydantic import TypeAdapter
from typing import TextIO
import json
import os

OUTPUT_FILE_PATH: str = "data/output/function_calls.json"
INPUT_PROMPT_FILE: str = "data/input/function_calling_tests.json"
FILE_FUNCTIONS_DEFINITION: str = "data/input/functions_definition.json"


class FileManager:

    def __init__(
        self,
        /,
        *,
        output_file_path: str = OUTPUT_FILE_PATH,
        input_path: str = INPUT_PROMPT_FILE,
        file_definition_path: str = FILE_FUNCTIONS_DEFINITION,
    ) -> None:
        """Initialize file paths for the FileManager."""
        self.output_file_path: str = output_file_path
        self.input_prompt_file: str = input_path
        self.file_functions_definition: str = file_definition_path

    def write_to_file(self, functions_calling: list[FunctionCallModel]) -> None:
        """Write content to the output file.

        Args:
            content: List of dictionaries to write as JSON.
        """
        with open(self.output_file_path, "w") as f:

            json.dump(
                FunctionCallRootModel(functions_calling),
                f,
                indent=2,
                ensure_ascii=False,
            )

    @staticmethod
    def reject_dup(pairs: list[tuple[str, str]]) -> dict[str, str]:
        result: dict[str, str] = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"Duplicate key: {key}")
            result[key] = value
        return result

    @classmethod
    def read_file(cls, path: str) -> str:
        """Read and parse a JSON file into model objects.

        Args:
            path: The file path to read from.
            model: The Pydantic model class to validate data against.

        Returns:
            A list of model instances validated from the file data.

        Raises:
            ValidationError: If the file data does not match the model schema.
        """
        exists = os.access(path, os.R_OK)
        if not exists:
            raise FileNotFoundError(f"{path} Not found")
        can_read = os.access(path, os.F_OK)
        if not can_read:
            raise PermissionError(
                f"{path} Permission denied to read file [{path}]"
            )  # permissions denied
        with open(path, "r") as f:
            return f.read()

    @staticmethod
    def open_file_to_write(path: str) -> TextIO:
        """Open a file for writing, creating parent directories if needed.

        Args:
            path: The file path to open.

        Returns:
            A text file object opened in write mode.
        """
        index_path_directory_end: int = path.rindex("/")
        os.makedirs(path[:index_path_directory_end], exist_ok=True)
        return open(path, "w")
