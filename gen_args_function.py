from typing import  Generator
from project_types import ArgType, TypeValue, T
from stats_enum import StateGenString, StateGenNumber
from gen_prompt_to_llm import PromptLlm
from functionCall import FunctionCall
from prompt_to_llm import PromptToLlm
from gen_state import GenState
from model import Model
import numpy


class GenerateArgFunction:

    def __init__(self, model: Model) -> None:
        self.model: Model = model 
        self.all_ids: list[int]
        self.function_call: FunctionCall
        self.prompt: str
        self.__gen_result: dict(str, ArgType)
        self.promptllm: PromptLlm = PromptLlm(self.model)
        self.state_gen: GenState = GenState(self.model)

    def __call__(self, function_call: FunctionCall, prompt: str) -> ArgType:
        self.function_call = function_call
        self.prompt = prompt
        self.__gen_result = dict()
        self.all_ids = list()
        return self.generate_arg()

    def generate_arg(self) -> dict[str, ArgType]:

        for name, type_n in self.__yield_arg_type():
            match type_n:
                case "number":
                    self.__gen_result[name] = self.__get_argument_number(name, type_n, float)
                case "integer":
                    self.__gen_result[name] = self.__get_argument_number(name, type_n, int)
                case "string":
                    self.__gen_result[name] = self.__get_argument_string(name, type_n, str)
                case "boolean":
                    self.__gen_result[name] = self.__get_argument_string(name, type_n, bool)
        return self.__gen_result
    
    def __get_promptllm_ids(self, name_arg: str, arg_type: str) -> list[int]:
        return self.promptllm(name_arg, arg_type, str(self.function_call), self.prompt, self.__gen_result)

    #*******************generate number parameters********************
    
    def __get_argument_number(self, name_arg: str, arg_type: str, type_argument: type(T)) -> T:
        state_number_gen: StateGenNumber = StateGenNumber.START
        argument_gen: str = ""
        self.all_ids = self.__get_promptllm_ids(name_arg, arg_type)
        while True:
            state_number_gen = self.state_gen.set_state_number(argument_gen, state_number_gen)
            if state_number_gen == StateGenNumber.END:
                if argument_gen.endswith(","):
                    index: int = argument_gen.index(",")
                    argument_gen = argument_gen[:index]
                break
            valid_token: list[int] = self.state_gen.get_valid_token(state_number_gen)
            logits: list[float] = self.__mask_invalid_token(self.all_ids, valid_token)
            new_token_id: int = int(numpy.argmax(logits))
            self.all_ids.append(new_token_id)
            argument_gen += self.model.ft_decode([new_token_id])
        return type_argument(argument_gen)

    #*******************generate string parameters********************

    def __get_argument_string(self, name_arg: str, arg_type: str, type_argument: type(T)) -> T:
        state_string_gen: StateGenString = StateGenString.START
        argument_gen: str = ""
        self.all_ids = self.__get_promptllm_ids(name_arg, arg_type)
        while True:
            state_string_gen = self.state_gen.set_state_string(argument_gen, state_string_gen)
            if state_string_gen == StateGenString.END:
                quote_index: int = argument_gen.index('"')
                argument_gen = argument_gen[:quote_index]
                break
            logits: list[float] = self.model.ft_get_logits_from_input_ids(self.all_ids)
            new_token_id: int = int(numpy.argmax(logits))
            self.all_ids.append(new_token_id)
            argument_gen += self.model.ft_decode([new_token_id])
        return type_argument(argument_gen)
    

    #*******************generate boolean parameters********************

    def __get_argument_boolean(self, name_arg: str, arg_type: str, type_argument: type(T)) -> T:
        argument_gen: str = ""
        self.all_ids = self.__get_promptllm_ids(name_arg, arg_type)
        true_false: list[str] = ["True", "False"]
        true_false_ids: list[int] = self.model.ft_encode(true_false)
        while True:
            if argument_gen in ["True", "False"]:
                break
            logits: list[float] = self.__mask_invalid_token(self.all_ids, true_false_ids)
            new_token_id: int = int(numpy.argmax(logits))
            self.all_ids.append(new_token_id)
            argument_gen += self.model.ft_decode([new_token_id])
        return type_argument(argument_gen)

    #********************TOOLS****************

    def __mask_invalid_token(
        self, tokens: list[int], valid_token: list[int]
    ) -> list[float]:
        logits:list[float] = self.model.ft_get_logits_from_input_ids(tokens)
        for i in range(len(logits)):
            if i not in valid_token:
                logits[i] = float("-inf")
        return logits
    
    def __yield_arg_type(self) ->  Generator[tuple[str, TypeValue], None, None]:
        for arg_name, type_ar in self.function_call.parameters.items():
            yield arg_name, type_ar.type_value
