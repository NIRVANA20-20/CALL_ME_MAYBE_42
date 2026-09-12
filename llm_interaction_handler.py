from guidemodel import GuideModel
from gen_args_function import GenerateArgFunction
from gen_function_name import GenerateFunctionName
from prompt import Prompt
from functionCall import FunctionCall, ParameterFunctionCall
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

