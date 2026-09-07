from funcionCall import FunctionCall
from model import Model
from prompt_to_llm import PromptToLlm
import numpy
import re
from enum import Enum, auto


class StateGen(Enum):
    START = auto()
    MEDDIEM = auto()
    END = auto()


class GenerateArgFunction:
    def __init__(self, function_call: str) -> None:
        self.function_call: str = function_call
        self.model: Model = Model()
        self.state: StateGen = StateGen.START
        self.vocab: dict[str, int] = self.model.get_vocab()
        self.result: str = ""

    def __get_ids_from_vocab(self, pattern: re.Pattern)->list[int]:

        tokens_valid: list[int] = []
        for key, value in self.vocab.items():
            if pattern.fullmatch(key):
                tokens_valid.append(value)
        return tokens_valid


    def get_valid_token(self) -> list[int]:
        pattern: re.Pattern

        match self.state:
            case StateGen.START:
                pattern = re.compile(r"[+-]?\d+")
            case StateGen.MEDDIEM:
                pattern = re.compile(r"[.]?\d+")
            case StateGen.END:
                return []
        print(self.__get_ids_from_vocab(pattern))
        return self.__get_ids_from_vocab(pattern)

    def change_state(self, value: int) -> None:
        self.result += self.model.ft_decode([value])

        match self.state:
            case StateGen.START:
                self.state = StateGen.MEDDIEM
            case StateGen.MEDDIEM:
                if self.result.endswith(" "):
                    self.state = StateGen.END

    @classmethod
    def parameters_to_str(cls, function: FunctionCall) -> list[str]:
        list_str: list[str] = []
        params = ", ".join(
            f"{{{name}: {type.type}}}"
            for name, type in function.parameters.items()
        )
        return params

    def gen_tokenze_to_guide(self, function: FunctionCall) -> list[list[int]]:
        param_form_str: str = GenerateArgFunction.parameters_to_str(function)
        params: list[int] = self.model.ft_encode(param_form_str)
        print(param_form_str, params)
        return [params]

    def gen_numbers(self, tokens: list[int])->str:
            result: list[int] = []
            head: int | None = None
            while self.state != StateGen.END:
                logits = self.__mask_invalid_token(tokens + result, self.get_valid_token())
                new_token_id = numpy.argmax(logits)
                head = int(new_token_id)
                self.change_state(head)
                result.append(head)
                print(self.model.ft_decode(result))
            return ""

    def gen_parameters_function(
        self, function: FunctionCall | None, prompt: str
    ) -> None:

            if function:
                tokens = self.model.ft_encode(
                    PromptToLlm.GET_PRRAMETERS_FUNCTION.value.replace(
                        "{FUNCTIONS}", function.__str__()
                    ).replace("{PROMPT USER}", prompt)
                )
                for name, type in function.parameters.items():
                    if type.type == "number":
                        self.gen_numbers(tokens)

    def __mask_invalid_token(
        self, tokens: list[int], valid_token: list[int]
    ) -> list[float]:
        logits = self.model.ft_get_logits_from_input_ids(tokens)
        for i in range(len(logits)):
            if i not in valid_token:
                logits[i] = float("-inf")
        return logits
