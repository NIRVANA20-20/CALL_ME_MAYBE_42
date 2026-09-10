

from model import Model
from enum import Enum, auto
from functionCall import FunctionCall
from typing import TypeAlias, TypeVar, Callable
import numpy
from collections.abc import Callable
from prompt_to_llm import PromptToLlm

ArgType: TypeAlias = int | float | str
T = TypeVar("T")

class StateGen(Enum):
    START = auto()
    SIGN = auto()
    INTEGER = auto()
    DECIMAL = auto()
    END = auto()

class GenerateArgFunction:

    def __init__(self) -> None:
        self.model: Model =  Model()
        self.all_ids: list[int] = list()
        self.state: StateGen = StateGen.START
        self.__gen_result: str = ""

    def __get_tokens_ids_prompt(self, function: FunctionCall, prompt: str) -> list[int]:

        def __get_arguments_format() -> str:
            res: list[str] = list("{ ")
            prefix_arg: str
            for pre_arg_name, pre_arg_value in function.parameters.items():
                prefix_arg = '"' if isinstance(pre_arg_value, str) else str()
                res.append(f'{pre_arg_name}:  ')
            return "".join(res)
        
        print(type(prompt))
        tokens: list[int] = self.model.ft_encode(
            PromptToLlm.GET_PRRAMETERS_FUNCTION.value.replace(
                "{FUNCTION}", str(function)
            ).replace("{USER_PROMPT}", prompt).replace("{ARGUMENTS}", __get_arguments_format())
        )

        return tokens
    
    def __get_argument_number(self, function: FunctionCall, prompt: str, type_argument: type(T)) -> T:
        argument_gen: str = ""
        self.all_ids = self.__get_tokens_ids_prompt(function, prompt)
        while True:
            self.__set_state_arg(argument_gen)
            print(self.state)
            if self.state == StateGen.END:
                if argument_gen.endswith(","):
                    index: int = argument_gen.index(",")
                    argument_gen = argument_gen[:index]
                    self.state = StateGen.START
                    break
            logits: list[float] = self.__mask_invalid_token(self.all_ids, self.__get_valid_token())
            new_token_id: int = int(numpy.argmax(logits))
            self.all_ids.append(new_token_id)
            argument_gen += self.model.ft_decode([new_token_id])
            print(argument_gen)
            print(self.model.ft_decode(self.all_ids))

        return type_argument(argument_gen)


    def __set_state_arg(self, current_gen: str) -> None:
        
        if not current_gen:
            return

        for c in current_gen:
            match self.state:
                case StateGen.START:
                    if c in "+-":
                        self.state = StateGen.SIGN
                    elif c in "0123456789":
                        self.state = StateGen.INTEGER
                case StateGen.SIGN:
                    self.state = StateGen.INTEGER
                case StateGen.INTEGER:
                    if c == ".":
                        self.state = StateGen.DECIMAL
                    elif c == ",":
                        self.state = StateGen.END
                case StateGen.DECIMAL:
                    if c == ",":
                        self.state = StateGen.END
                case StateGen.END:
                    return 

    def __get_valid_token(self)-> Callable[[], list[int]]:
        token_start: list[int] = [self.model.ft_encode(c)[0] for c in "+-123456789"]
        token_sign: list[int] = [self.model.ft_encode(c)[0] for c in "123456789"]
        token_integer: list[int] = [self.model.ft_encode(c)[0] for c in "123456789.,"]
        token_decimal: list[int] = [self.model.ft_encode(c)[0] for c in "123456789,"]

        def get_token():
            nonlocal token_start
            nonlocal token_sign
            nonlocal token_integer
            nonlocal token_decimal
            match self.state:
                case StateGen.START:
                    return token_start
                case StateGen.SIGN:
                    return token_sign
                case StateGen.INTEGER:
                    return token_integer
                case StateGen.DECIMAL:
                    return token_decimal
                case StateGen.END:
                    return []
        return get_token()
                
    def generate_arg(self, function: FunctionCall, prompt: str) -> ArgType:

        for _, type_n in function.parameters.items():
            match type_n.type_value:
                case "number":
                    self.__get_argument_number(function, prompt, float)

        return ""


    def __mask_invalid_token(
        self, tokens: list[int], valid_token: list[int]
    ) -> list[float]:
        logits = self.model.ft_get_logits_from_input_ids(tokens)
        for i in range(len(logits)):
            if i not in valid_token:
                logits[i] = float("-inf")
        return logits

