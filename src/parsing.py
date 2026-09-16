from argparse import Action, ArgumentParser, Namespace

from .prompt import Prompt, PromptRootModel
from .path import PathData
from typing import cast
from .functionCall import FunctionDefinitionModel, FunctionDefinitionRootModel
from .filemanager import FileManager


class Parsing:
    """Parse command-line arguments for file paths and configuration."""

    def __init__(self, argv: list[str]) -> None:
        """Initialize the parser with command-line arguments."""
        self.__argv: list[str] = argv
        self.file_manager: FileManager = FileManager()
        self.path: PathData = PathData()
        self.__get_path_data()

    def __get_path_data(self) -> None:
        """Parse and process command-line arguments."""
        argparser: ArgumentParser = ArgumentParser()
        _: Action = argparser.add_argument(
            "--functions_definition",
            type=str,
            default="data/input/functions_definition.json",
        )
        _: Action = argparser.add_argument(
            "--input",
            type=str,
            default="data/input/function_calling_tests.json",
        )
        _: Action = argparser.add_argument(
            "--output",
            type=str,
            default="data/output/function_calls.json",
        )
        args: Namespace = argparser.parse_args(self.__argv[1:])
        output_file: str = cast(str, args.output)
        input_file: str = cast(str, args.input)
        functions_def: str = cast(str, args.functions_definition)
        self.path.set_args_path(
            output_file_path=output_file,
            input_path=input_file,
            file_definition_path=functions_def,
        )

    def create_function_def(self) -> dict[str, FunctionDefinitionModel]:

        data_function_definition: str = self.file_manager.read_file(
            self.path.file_functions_definition
        )

        funtions_definition = FunctionDefinitionRootModel.model_validate_json(
            data_function_definition
        )
        return {func.name: func for func in funtions_definition.root}

    def create_prompt(self) -> list[Prompt]:

        prompt_data: str = self.file_manager.read_file(
            self.path.input_prompt_file
        )  # prompt data

        prompts = PromptRootModel.model_validate_json(prompt_data)
        return prompts.root
