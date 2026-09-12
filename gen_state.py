from typing import TypeAlias, TypeVar, Callable, Generator, Literal, Iterator
from gen_prompt_to_llm import PromptLlm
from enum import Enum, auto
from model import Model
import numpy

T = TypeVar("T")

class StateGenNumber(Enum):
    START = auto()
    SIGN = auto()
    INTEGER = auto()
    DECIMAL = auto()
    END = auto()

class StateGenString(Enum):
    START = auto()
    BODY = auto()
    END = auto()


class GenState:

    def __init__(self, model: Model) -> None:
        self.model: Model = model
    
    def set_state_number(self, current_gen: str, current_state: StateGenNumber) -> StateGenNumber:
        if not current_gen:
            return StateGenNumber.START

        for c in current_gen:
            match current_state:
                case StateGenNumber.START:
                    if c in "+-":
                        return StateGenNumber.SIGN
                    elif c in "0123456789":
                        return StateGenNumber.INTEGER
                case StateGenNumber.SIGN:
                    return StateGenNumber.INTEGER
                case StateGenNumber.INTEGER:
                    if c == ".":
                        return StateGenNumber.DECIMAL
                    elif c == ",":
                        return StateGenNumber.END
                case StateGenNumber.DECIMAL:
                    if c == ",":
                        return StateGenNumber.END
                case StateGenNumber.END:
                    return
        return current_state

    def set_state_string(self, current_gen: str, current_state: StateGenNumber) -> StateGenString:

        match current_state:
            case StateGenString.START:
                return StateGenString.BODY
            case StateGenString.BODY:
                if current_gen.endswith('"'):
                    return StateGenString.END
            case StateGenString.END:
                return
        return current_state
        
    def get_valid_token(self, current_state: StateGenNumber)-> Callable[[], list[int]]:
        token_start: list[int] = [self.model.ft_encode(c)[0] for c in "+-0123456789"]
        token_sign: list[int] = [self.model.ft_encode(c)[0] for c in "0123456789"]
        token_integer: list[int] = [self.model.ft_encode(c)[0] for c in "0123456789.,"]
        token_decimal: list[int] = [self.model.ft_encode(c)[0] for c in "0123456789,"]
        def get_token():
            nonlocal token_start
            nonlocal token_sign
            nonlocal token_integer
            nonlocal token_decimal
            match current_state:
                case StateGenNumber.START:
                    return token_start
                case StateGenNumber.SIGN:
                    return token_sign
                case StateGenNumber.INTEGER:
                    return token_integer
                case StateGenNumber.DECIMAL:
                    return token_decimal
                case StateGenNumber.END:
                    return []
        return get_token()

