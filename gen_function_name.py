from model import Model
from prompt_to_llm import PromptToLlm
from guidemodel import GuideModel
from functionCall import FunctionCall
import numpy


class GenerateFunctionName:

    def __init__(self, functions_call: dict[str, FunctionCall], model:Model) -> None:
        self.functions_call: list[FunctionCall]  = functions_call
        self.model: Model = model 
        self.guider: GuideModel = GuideModel(
            self.__get_valid_tokens_function_name()
        )  # guider


    def __get_tokens_ids_prompt(self, prompt: str) -> list[int]:

        tokens: list[int] = self.model.ft_encode(
            PromptToLlm.GET_FUNCTION_NAME.value.replace(
                "{FUNCTIONS}", self.__join_all_function_call()
            ).replace("{PROMPT USER}", prompt)
        )

        return tokens

    def __get_valid_tokens_function_name(self) -> list[list[int]]:
        valid_token: list[list[int]] = []
        for _, func in self.functions_call.items():
            tokens: list[int] = self.model.ft_encode(func.name)
            valid_token.append(tokens)
        return valid_token

    def __join_all_function_call(self) -> str:
        function_call: str = "\n".join(
            str(func) for _, func in self.functions_call.items()
        )  # join function_call
        return function_call

    def get_function_name(self, prompt: str) -> str:
        tokens: list[int] = self.__get_tokens_ids_prompt(prompt)
        result: list[int] = []
        while True:
            valid: list[int] = self.guider.get_the_valid_tokens(result)
            if not valid:
                break
            logits = self.__mask_invalid_token(tokens + result, valid)
            new_token_id = numpy.argmax(logits)
            result.append(int(new_token_id))
        return self.model.ft_decode(result)

    def __mask_invalid_token(
        self, tokens: list[int], valid_token: list[int]
    ) -> list[float]:
        logits = self.model.ft_get_logits_from_input_ids(tokens)
        for i in range(len(logits)):
            if i not in valid_token:
                logits[i] = float("-inf")
        return logits
