

from model import Model
from enum import Enum, auto
from functionCall import FunctionCall
from typing import TypeAlias, TypeVar, Callable, Generator, Literal, Iterator
import numpy
from collections.abc import Callable
from prompt_to_llm import PromptToLlm

ArgType: TypeAlias = int | float | str
TypeValue = Literal["number", "string", "boolean", "integer"]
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
        self.all_ids: list[int]
        self.state: StateGen = StateGen.START
        self.function_call: FunctionCall
        self.prompt: str
        self.__gen_result: dict(str, float | int | str | bool)

    def __call__(self, function_call: FunctionCall, prompt: str) -> ArgType:
        self.function_call = function_call
        self.prompt = prompt
        self.__gen_result = dict()
        self.all_ids = list()
        return self.generate_arg()

    def __get_tokens_ids_prompt(self, current_name: str, current_type: str) -> list[int]:

        def __get_arguments_format() -> str:
            res: list[str] = list("{ ")
            prefix_arg: str
            for arg_name, arg_value in self.__gen_result.items():
                prefix_arg = '"' if isinstance(arg_value, str) else str()
                res.append(f'"{arg_name}": {prefix_arg}{arg_value},  ')
            if_str: str = '"' if current_type == "string" else str()
            res.append(f'"{current_name}": {if_str}')
            return "".join(res)
        
        tokens: list[int] = self.model.ft_encode(
            PromptToLlm.GET_PRRAMETERS_FUNCTION.value.replace(
                "{FUNCTION}", str(self.function_call)
            ).replace("{USER_PROMPT}", self.prompt).replace("{ARGUMENTS}", __get_arguments_format())
        )

        return tokens
    
    def __get_argument_number(self, name_arg: str, arg_type: str, type_argument: type(T)) -> T:
        argument_gen: str = ""
        self.all_ids = self.__get_tokens_ids_prompt(name_arg, arg_type)
        self.state = StateGen.START
        while True:
            self.__set_state_arg(argument_gen)
            if self.state == StateGen.END:
                if argument_gen.endswith(","):
                    index: int = argument_gen.index(",")
                    argument_gen = argument_gen[:index]
                    break
            logits: list[float] = self.__mask_invalid_token(self.all_ids, self.__get_valid_token())
            new_token_id: int = int(numpy.argmax(logits))
            self.all_ids.append(new_token_id)
            argument_gen += self.model.ft_decode([new_token_id])
            print(argument_gen)
            print(self.model.ft_decode(self.all_ids))

        return type_argument(argument_gen)

    def __get_argument_string(self, name_arg: str, arg_type: str, type_argument: type(T)) -> T:
        argument_gen: str = ""
        self.all_ids = self.__get_tokens_ids_prompt(name_arg, arg_type)
        while True:
            logits: list[float] = self.__mask_invalid_token(self.all_ids, [])
            new_token_id: int = int(numpy.argmax(logits))
            self.all_ids.append(new_token_id)
            argument_gen += self.model.ft_decode([new_token_id])
            if argument_gen.endswith('"'):
                break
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
        token_start: list[int] = [self.model.ft_encode(c)[0] for c in "+-0123456789"]
        token_sign: list[int] = [self.model.ft_encode(c)[0] for c in "0123456789"]
        token_integer: list[int] = [self.model.ft_encode(c)[0] for c in "0123456789.,"]
        token_decimal: list[int] = [self.model.ft_encode(c)[0] for c in "0123456789,"]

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
                
    def generate_arg(self) -> ArgType:

        for name, type_n in self.__yield_arg_type():
            match type_n:
                case "number":
                    self.__gen_result[name] = self.__get_argument_number(name, type_n, float)
                case "integer":
                    self.__gen_result[name] = self.__get_argument_number(name, type_n, int)
                case "string":
                    self.__gen_result[name] = self.__get_argument_string(name, type_n, str)

        return ""

    def __mask_invalid_token(
        self, tokens: list[int], valid_token: list[int]
    ) -> list[float]:
        logits = self.model.ft_get_logits_from_input_ids(tokens)
        if len(valid_token) == 0:
            return logits
        for i in range(len(logits)):
            if i not in valid_token:
                logits[i] = float("-inf")
        return logits
    
    def __yield_arg_type(self) ->  Generator[tuple[str, TypeValue], None, None]:
        for arg_name, type_ar in self.function_call.parameters.items():
            yield arg_name, type_ar.type_value
