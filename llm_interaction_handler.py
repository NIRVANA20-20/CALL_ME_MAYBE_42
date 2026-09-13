from functionCall import FunctionCall, ParameterFunctionCall
from gen_function_name import GenerateFunctionName
from gen_args_function import GenerateArgFunction
from filemanager import FileManager
from project_types import ArgType
from guidemodel import GuideModel
from prompt import Prompt
from model import Model
import json



class LLMInteractionHandler:

    def __init__(
        self, functions_call: dict[str, FunctionCall], prompts: list[Prompt]
    ) -> None:
        self.functions_call: dict[str, FunctionCall] = functions_call
        self.prompts: list[Prompt] = prompts
        self.model: Model = Model()
        self.gen_function: GenerateFunctionName = GenerateFunctionName(
            self.functions_call, self.model
        )
        self.gen_arg: GenerateArgFunction = GenerateArgFunction(self.model)
        self.file_manager: FileManager = FileManager()


    def get_all_function_name(self) -> list[dict[str, int | float | str | bool]]:
        return_val: list[dict[str, int | float | str | bool]] = list()
        for prompt in self.prompts:
            generate_result: dict[str, int | float | str | bool] = dict()
            generate_result["prompt"] = prompt.prompt
            function_name: str = self.gen_function.get_function_name(prompt.prompt)
            generate_result["name"] = function_name
            generate_result["parameters"] = self.gen_arg(self.functions_call[function_name], prompt.prompt)
            return_val.append(generate_result)
            print(json.dumps(generate_result))
        return return_val

    def writeFunctionResult(self) -> None:
        prompts_result: list[dict[str, ArgType]] = self.get_all_function_name()
        self.file_manager.write_to_file(prompts_result)



