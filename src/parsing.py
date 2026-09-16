from .filemanager import FileManager


class Parsing:
    """Parse command-line arguments for file paths and configuration.

    Attributes:
        file_manager: The FileManager singleton instance.
    """

    def __init__(self, argv: list[str]) -> None:
        """Initialize the parser with command-line arguments.

        Args:
            argv: List of command-line arguments to parse.

        Raises:
            ValueError: If the number of arguments is not exactly 6.
        """
        self.__argv: list[str] = argv
        self.__argc: int = len(argv)
        self.file_manager: FileManager = FileManager()

    def check_args(self) -> None:
        """Validate and process command-line arguments.

        Raises:
            ValueError: If the number of arguments is not 6.
        """
        if self.__argc == 1:
            return
        if self.__argc != 6:
            raise ValueError("Wee have problem in input programme")
        i = 0
        while i < self.__argc - 1:
            if self.__argv[i + 1]:
                self.__set_arg_value(self.__argv[i], self.__argv[i + 1])
            i += 2

    def __set_arg_value(self, option_name: str, value: str) -> None:
        """Set file path based on option name.

        Args:
            option_name: The command-line option (
            --functions_definition,
            --input,
            --output
            ).
            value: The file path value.

        Raises:
            ValueError: If the option name is not recognized.
        """
        match option_name:
            case "--functions_definition":
                self.file_manager.set_function_definition_file(value)
            case "--input":
                self.file_manager.set_input_file(value)
            case "--output":
                self.file_manager.set_output_file(value)
            case _:
                raise ValueError(f"{option_name} is not valid flage")
