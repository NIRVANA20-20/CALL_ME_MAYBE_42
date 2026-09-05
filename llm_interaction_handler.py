import numpy
from finite_state_machine import GuideModel
from prompt import Prompt
from funcionCall import FunctionCall
from model import Model
from prompt_to_llm import PromptToLlm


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
            self.get_function_name(prompt.prompt)

    def get_function_name(self, prompt: str) -> None:
        functions: str = self.join_all_function_call()
        tokens = self.model.ft_encode(
            PromptToLlm.GET_FUNCTION_NAME.value.replace(
                "{FUNCTIONS}", functions
            ).replace("{PROMPT USER}", prompt)
        )
        result: list[int] = []
        head: int | None = None
        while True:
            valid: list[int] = self.guider.get_the_valid_tokens(head)
            if not valid:
                break
            logits = self.__mask_invalid_token(tokens + result, valid)
            new_token_id = numpy.argmax(logits)
            head = int(new_token_id)
            result.append(head)
        print(self.model.ft_decode(result))

    def __mask_invalid_token(
        self, tokens: list[int], valid_token: list[int]
    ) -> list[float]:
        logits = self.model.ft_get_logits_from_input_ids(tokens)
        for i in range(len(logits)):
            if i not in valid_token:
                logits[i] = float("-inf")
        return logits
