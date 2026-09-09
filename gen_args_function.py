from funcionCall import FunctionCall
from model import Model
from prompt_to_llm import PromptToLlm
import numpy
from prefix_tree import PrefixTree


class GenerateArgFunction:
    def __init__(self, function_call: str) -> None:
        self.function_call: str = function_call
        self.model: Model = Model()
        self.guider: PrefixTree = PrefixTree()
        self.result: str = ""
        self.__generated_ids: list[int] = list()
        self.__context_ids: list[int] = list()
        self.__generated_value: str = str()

    def __get_tokens_ids(self, tokens_valid: list[str]) -> list[int]:
        tokens_ids: list[int] = []
        for c in tokens_valid:
            tokens_ids.append(self.model.ft_encode(c)[0])

        return tokens_ids

    def __get_prompte_ids(self, function: str, prompt: str) -> list[int]:
        tokens: list[int] = self.model.ft_encode(
            PromptToLlm.GET_PRRAMETERS_FUNCTION.value.replace(
                "{FUNCTION}", function
            ).replace("{PROMPT}", prompt)
        )
        return tokens

    def gen_numbers(self, tokens: int) -> None:

        self.__context_ids.extend(tokens)
        while True:
            logits: list[float] = self.model.ft_get_logits_from_input_ids(
                self.__context_ids
            )
            high_score_id: int = int(numpy.argmax(logits))
            high_score_token: str = self.model.ft_decode([high_score_id])
            self.__context_ids.append(high_score_id)
            print(high_score_token, flush=True)

    def gen_parameters_function(
        self, function: FunctionCall | None, prompt: str
    ) -> str:

        if function:
            tokens: list[int] = self.__get_prompte_ids(
                function.__str__(), prompt
            )  # get prompt ids
            result: str = self.gen_numbers(tokens)
            return result
        return ""

    def __mask_invalid_token(
        self, tokens: list[int], valid_token: list[int]
    ) -> list[float]:
        logits = self.model.ft_get_logits_from_input_ids(tokens)
        print(valid_token)
        for i in range(len(logits)):
            if i not in valid_token:
                logits[i] = float("-inf")
        return logits
