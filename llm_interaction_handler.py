from finite_state_machine import GuideModel
from prompt import Prompt
from funcionCall import FunctionCall
from model import Model
from gen_function_name import GenerateFunctionName
from funcionCall import ParameterFunctionCall


class LLMInteractionHandler:
    def __init__(
        self, function_calls: list[FunctionCall], prompts: list[Prompt]
    ) -> None:
        self.function_calls: list[FunctionCall] = function_calls
        self.prompts: list[Prompt] = prompts
        self.model: Model = Model()
        self.guider: GuideModel = GuideModel(
            self.get_valid_tokens_function_name()
        )  # guider
        self.gen_function: GenerateFunctionName = GenerateFunctionName(
            self.join_all_function_call(), self.guider
        )

    def join_all_function_call(self) -> str:
        function_call: str = "\n".join(
            func.__str__() for func in self.function_calls
        )  # join function_call
        return function_call

    def get_valid_tokens_function_name(self) -> list[list[int]]:
        valid_token: list[list[int]] = []
        for func in self.function_calls:
            tokens: list[int] = self.model.ft_encode(func.name)
            valid_token.append(tokens)
        return valid_token

    def get_all_function_name(self) -> None:
        for prompt in self.prompts:
            print(self.gen_function.get_function_name(prompt.prompt))

    def get_args_of_function(
        self, function_name: str
    ) -> list[dict[str, ParameterFunctionCall]]:

        result: list[dict[str, ParameterFunctionCall]] = []
        for function in self.function_calls:
            if function.name == function_name:
                result.append(function.parameters)
        return result
