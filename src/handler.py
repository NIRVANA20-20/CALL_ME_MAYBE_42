from .filemanager import FileManager
from .prompt import Prompt
from .functionCall import FunctionCall


class Handler:
    """Base handler for file and data operations.

    Attributes:
        file_manager: The FileManager singleton instance.
    """

    def __init__(self) -> None:
        """Initialize the base handler."""
        self.file_manager: FileManager = FileManager()


class FunctionCallHandler(Handler):
    """Handler for loading function call definitions from files."""

    def creat_function_call(self) -> dict[str, FunctionCall]:
        """Load and parse function call definitions from file.

        Returns:
            Dictionary mapping function names to FunctionCall objects.
        """
        data: list[FunctionCall] = FileManager.read_file(
            self.file_manager.file_functions_definition,
            FunctionCall,
        )
        all_funcall: dict[str, FunctionCall] = dict()
        for fun in data:
            all_funcall[fun.name] = fun
        return all_funcall


class PromptHandler(Handler):
    """Handler for loading user prompts from files."""

    def creat_prompt(self) -> list[Prompt]:
        """Load and parse prompts from file.

        Returns:
            List of Prompt objects.
        """
        data: list[Prompt] = FileManager.read_file(
            self.file_manager.input_prompt_file,
            Prompt,
        )
        list_prompt: list[Prompt] = []
        for prompt in data:
            list_prompt.append(prompt)
        return list_prompt
