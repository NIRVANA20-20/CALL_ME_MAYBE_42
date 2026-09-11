from guidemodel import GuideModel
from gen_args_function import GenerateArgFunction
from gen_function_name import GenerateFunctionName
from prompt import Prompt
from functionCall import FunctionCall, ParameterFunctionCall
from model import Model


class LLMInteractionHandler:
    def __init__(
        self, functions_call: dict[str, FunctionCall], prompts: list[Prompt]
    ) -> None:
        self.functions_call: dict[str, FunctionCall] = functions_call
        self.prompts: list[Prompt] = prompts
        self.model: Model = Model()
        self.gen_function: GenerateFunctionName = GenerateFunctionName(
            self.functions_call 
        )
        self.gen_arg: GenerateArgFunction = GenerateArgFunction()


    def get_all_function_name(self) -> None:
        for prompt in self.prompts:
            function: str = self.gen_function.get_function_name(prompt.prompt)
            print(self.gen_arg(self.functions_call[function], prompt.prompt))

