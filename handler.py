from filemanager import FileManager
from prompt import Prompt
from functionCall import FunctionCall


class Handler:

    def __init__(self) -> None:
        self.file_manager: FileManager = FileManager()


class FunctionCallHandler(Handler):

    def creat_function_call(self) -> dict[str, FunctionCall]:
        data: list[FunctionCall] = FileManager.read_file(
            self.file_manager.file_functions_definition,
            FunctionCall,
        )
        all_funcall: dict[str, FunctionCall] = dict()
        for fun in data:
            all_funcall[fun.name] = fun
        return all_funcall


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
