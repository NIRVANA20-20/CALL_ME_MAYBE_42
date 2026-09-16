from typing_extensions import Self

from .project_types import T_B, ResultType
from pydantic import TypeAdapter, ValidationError
from typing import TextIO
from json import load, dump
import os


class FileManager:
    """Singleton file manager for handling file operations (read/write) with
    validation.

    Attributes:
        output_file_path: Path to the output file.
        input_prompt_file: Path to the input prompt file.
        file_functions_definition: Path to the functions definition file.
    """

    _instense: Self | None = None

    def __new__(cls) -> Self:
        """Create or return the singleton instance.

        Returns:
            The singleton FileManager instance.
        """
        if cls._instense is None:
            cls._instense = super().__new__(cls)
        return cls._instense

    def __init__(self) -> None:
        """Initialize file paths for the FileManager."""
        self.output_file_path: str = "data/output/function_calls.json"
        self.input_prompt_file: str = "data/input/function_calling_tests.json"
        self.file_functions_definition: str = (
            "data/input/functions_definition.json"  # file_functions_definition
        )

    def set_output_file(self, path: str) -> None:
        """Set the output file path.

        Args:
            path: The file path to set as output.
        """
        self.output_file_path = path

    def set_input_file(self, path: str) -> None:
        """Set the input prompt file path.

        Args:
            path: The file path to set as input.
        """
        self.input_prompt_file = path

    def set_function_definition_file(self, path: str) -> None:
        """Set the functions definition file path.

        Args:
            path: The file path to set as functions definition.
        """
        self.file_functions_definition = path

    def write_to_file(self, content: ResultType) -> None:
        """Write content to the output file.

        Args:
            content: List of dictionaries to write as JSON.
        """
        file: TextIO = FileManager.open_file_to_write(self.output_file_path)
        FileManager.__can_write(self.output_file_path)
        if file:
            with file as f:
                if content:
                    dump(content, f, indent=2, ensure_ascii=False)

    @staticmethod
    def __file_exists(path: str) -> None:
        """Check if a file exists and is readable.

        Args:
            path: The file path to check.

        Raises:
            FileNotFoundError: If the file does not exist or is not readable.
        """
        exists = os.access(path, os.R_OK)
        if not exists:
            raise FileNotFoundError(f"{path} Not found")

    @staticmethod
    def __can_read(path: str) -> None:
        """Check if a file can be read.

        Args:
            path: The file path to check.

        Raises:
            PermissionError: If the file cannot be read due to permissions.
        """
        can_read = os.access(path, os.F_OK)
        if not can_read:
            raise PermissionError(
                f"{path} Permission denied to read file [{path}]"
            )  # permissions denied

    @staticmethod
    def __can_write(path: str) -> None:
        """Check if a file can be written to.

        Args:
            path: The file path to check.

        Raises:
            PermissionError: If the file cannot be written due to permissions.
        """
        can_write = os.access(path, os.W_OK)
        if not can_write:
            raise PermissionError(
                f"Permission denied to write in file {path}"
            )  # permissions denied

    @staticmethod
    def reject_dup(pairs: list[tuple[str, str]]) -> dict[str, str]:
        result: dict[str, str] = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"Duplicate key: {key}")
            result[key] = value
        return result

    @classmethod
    def read_file(cls, path: str, model: type[T_B]) -> list[T_B]:
        """Read and parse a JSON file into model objects.

        Args:
            path: The file path to read from.
            model: The Pydantic model class to validate data against.

        Returns:
            A list of model instances validated from the file data.

        Raises:
            ValidationError: If the file data does not match the model schema.
        """
        file: TextIO = FileManager.open_file_to_read(path)
        if file:
            with file as f:
                data: list[dict[str, str | dict[str, str]]] = load(
                    f, object_pairs_hook=FileManager.reject_dup
                )
            if data:
                try:
                    object: list[T_B] = TypeAdapter(
                        list[model]
                    ).validate_python(  # object
                        data
                    )  # data return
                except ValidationError as e:
                    raise ValidationError(e)
                except TypeError as e:
                    raise TypeError(e)
                return object
        return []

    @staticmethod
    def open_file_to_read(path: str) -> TextIO:
        """Open a file for reading.

        Args:
            path: The file path to open.

        Returns:
            A text file object opened in read mode.

        Raises:
            FileNotFoundError: If the file does not exist.
            PermissionError: If the file cannot be read.
        """
        FileManager.__file_exists(path)
        FileManager.__can_read(path)
        return open(path, "r", encoding="utf-8")

    @staticmethod
    def open_file_to_write(path: str) -> TextIO:
        """Open a file for writing, creating parent directories if needed.

        Args:
            path: The file path to open.

        Returns:
            A text file object opened in write mode.
        """
        index_path_directory_end: int = path.rindex("/")
        FileManager.create_directory(path[:index_path_directory_end])
        return open(path, "w")

    @staticmethod
    def create_directory(path: str) -> None:
        """Create a directory and all parent directories.

        Args:
            path: The directory path to create.

        Returns:
            The directory path that was created.
        """
        os.makedirs(path, exist_ok=True)
