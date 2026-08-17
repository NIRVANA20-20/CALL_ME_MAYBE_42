from file_name import FileName


class Parsing:

    def __init__(self, argv: list[str]) -> None:
        self.__argv: list[str] = argv
        self.__argc: int = len(argv)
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
                Parsing.__check_args_validation(
                    FileName.FUNCTIONS_DEFINITION.value, value
                )
            case "--input":
                Parsing.__check_args_validation(FileName.INPUT.value, value)
            case "--output":
                Parsing.__check_args_validation(FileName.OUTPUT.value, value)
            case _:
                raise ValueError(f"{option_name} is not valid flage")

    @staticmethod
    def __check_args_validation(path_valid: str, path_check: str) -> None:
        if path_valid != path_check:
            raise ValueError(f"thes path file {path_check} is not valid")
