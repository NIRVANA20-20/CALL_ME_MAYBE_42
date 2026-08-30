from filemanager import FileManager


class Parsing:

    def __init__(self, argv: list[str]) -> None:
        self.__argv: list[str] = argv
        self.__argc: int = len(argv)
        self.file_manager: FileManager = FileManager()
        self.__check_args()

    def __check_args(self) -> None:
        if self.__argc != 6:
            raise ValueError("Wee have problem in input programme")
        i = 0
        while i < self.__argc - 1:
            if self.__argv[i + 1]:
                self.__set_arg_value(self.__argv[i], self.__argv[i + 1])
            i += 2

    def __set_arg_value(self, option_name: str, value: str) -> None:
        match option_name:
            case "--functions_definition":
                self.file_manager.set_function_definition_file(value)
            case "--input":
                self.file_manager.set_input_file(value)
            case "--output":
                self.file_manager.set_output_file(value)
            case _:
                raise ValueError(f"{option_name} is not valid flage")
