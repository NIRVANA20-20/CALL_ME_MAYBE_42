from typing_extensions import Self


class PathData:

    _instance: Self | None = None

    def __new__(cls) -> Self:
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self) -> None:
        if PathData._instance:
            return
        self.output_file_path: str
        self.input_prompt_file: str
        self.file_functions_definition: str

    def set_args_path(
        self,
        /,
        *,
        output_file_path: str,
        input_path: str,
        file_definition_path: str,
    ) -> None:
        """Initialize file paths for the FileManager."""
        self.output_file_path = output_file_path
        self.input_prompt_file = input_path
        self.file_functions_definition = file_definition_path
