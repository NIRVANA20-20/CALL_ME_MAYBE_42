from pydantic import BaseModel, ConfigDict, Field, ValidationError
from read_file import ReadJson
from file_name import FileName


class FunctionCall(BaseModel):
    name: str = Field(min_length=1)
    description: str = Field(min_length=1)
    parameter: dict[str, dict[str, str]] = {}
    return_value: str = Field(min_length=1)


class Prompt(BaseModel):

    prompt: str


class PromptHandler:
    def creat_prompt(self) -> list[Prompt]:
        data: list[Prompt]  = ReadJson.read_file(
            FileName.INPUT.value,
            Prompt,
        )
        list_prompt: list[Prompt] = []
        for prompt in data:
            list_prompt.append(prompt)
        return list_prompt


class FunctionCallHandler:
    def creat_function_call(self) -> list[FunctionCall]:
        data: list[FunctionCall] = ReadJson.read_file(
            FileName.FUNCTIONS_DEFINITION.value,
            FunctionCall,
        )
        list_funcall: list[FunctionCall] = []
        for fun in data:
            list_funcall.append(fun)
        return list_funcall

    @staticmethod
    def __check_data(key: str, value: str | dict[str, dict[]]) -> None:
        match key:
            case "name":
                pass
            case "description":
                pass
            case "parameter":
                pass
            case "return_value":
                pass
            case _:
                return


class LLMInteractionHandler:
    def __init__(
        self, function_calls: list[FunctionCall], prompts: list[Prompt]
    ) -> None:
        self.function_calls: list[FunctionCall] = function_calls
        self.prompts: list[Prompt] = prompts
