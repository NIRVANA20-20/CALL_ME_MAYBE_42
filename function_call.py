from pydantic import BaseModel, ConfigDict, Field, ValidationError
from read_file import ReadJson
from file_name import FileName


class FunctionCall(BaseModel):
    name: str | None = Field(min_length=1)
    description: str | None
    parameter: dict[str, str] | None
    return_value: str | None


class Prompt(BaseModel):
    prompt: str


class PromptHandler:
    def creat_prompt(self) -> list[FunctionCall]:
        data: list[dict[str, str]] = ReadJson.read_file(FileName.INPUT.value)
        list_funcall: list[FunctionCall] = []
        for line in data:
            list_of_data: dict[str, str] = {
                "prompt": line["prompt"],
            }
            funcall = FunctionCall(**list_of_data)
            list_funcall.append(funcall)
        return list_funcall


class FunctionCallHandler:
    def creat_function_call(self) -> list[FunctionCall]:
        data: list[dict[str, str]] = ReadJson.read_file(
            FileName.FUNCTIONS_DEFINITION.value
        )
        list_funcall: list[FunctionCall] = []
        for line in data:
            list_of_data: dict[str, str] = {
                "name": line["name"],
                "description": line["description"],
                "parameter": line["parameters"],
                "return_value": line["returns"],
            }
            funcall = FunctionCall(**list_of_data)
            list_funcall.append(funcall)
        return list_funcall


class LLMInteractionHandler:
    def __init__(
        self, function_calls: list[FunctionCall], prompts: list[Prompt]
    ) -> None:
        self.function_calls: list[FunctionCall] = function_calls
        self.prompts: list[Prompt] = prompts
