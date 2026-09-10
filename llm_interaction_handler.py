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

    def get_valid_tokens_function_name(self) -> list[list[int]]:
        valid_token: list[list[int]] = []
        for func in self.function_calls:
            tokens: list[int] = self.model.ft_encode(func.name)
            valid_token.append(tokens)
        return valid_token

    def get_all_function_name(self) -> None:
        for prompt in self.prompts:
            function: str = self.gen_function.get_function_name(prompt.prompt)
            print(self.gen_arg.generate_arg(self.functions_call[function], prompt.prompt))

    def get_args_of_function(
        self, function_name: str
    ) -> list[dict[str, ParameterFunctionCall]]:

        result: list[dict[str, ParameterFunctionCall]] = []
        for function in self.function_calls:
            if function.name == function_name:
                result.append(function.parameters)
        return result
