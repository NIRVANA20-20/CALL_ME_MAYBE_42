from check_file import FileManager
from prompt import Prompt
from funcionCall import FunctionCall


class Handler:
    def __init__(self) -> None:
        self.file_manager: FileManager = FileManager()


class PromptHandler(Handler):
    def creat_prompt(self) -> list[Prompt]:
        data: list[Prompt] = FileManager.read_file(
            self.file_manager.input_prompt_file,
            Prompt,
        )
        list_prompt: list[Prompt] = []
        for prompt in data:
            list_prompt.append(prompt)
        return list_prompt


class FunctionCallHandler(Handler):
    def creat_function_call(self) -> list[FunctionCall]:
        data: list[FunctionCall] = FileManager.read_file(
            self.file_manager.file_functions_definition,
            FunctionCall,
        )
        list_funcall: list[FunctionCall] = []
        for fun in data:
            list_funcall.append(fun)
        return list_funcall


class LLMInteractionHandler:
    def __init__(
        self, function_calls: list[FunctionCall], prompts: list[Prompt]
    ) -> None:
        self.function_calls: list[FunctionCall] = function_calls
        self.prompts: list[Prompt] = prompts
