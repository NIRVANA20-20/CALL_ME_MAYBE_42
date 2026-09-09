from model import Model
from prompt_to_llm import PromptToLlm
from finite_state_machine import GuideModel
import numpy


class GenerateFunctionName:
    def __init__(self, function_call: str, guider: GuideModel) -> None:
        self.function_call: str = function_call
        self.model: Model = Model()
        self.guider: GuideModel = guider

    def get_function_name(self, prompt: str) -> str:
        functions: str = self.function_call
        tokens = self.model.ft_encode(
            PromptToLlm.GET_FUNCTION_NAME.value.replace(
                "{FUNCTIONS}", functions
            ).replace("{PROMPT USER}", prompt)
        )
        result: list[int] = []
        head: int | None = None
        while True:
            valid: list[int] = self.guider.get_the_valid_tokens(result)
            if not valid:
                break
            logits = self.__mask_invalid_token(tokens + result, valid)
            new_token_id = numpy.argmax(logits)
            head = int(new_token_id)
            result.append(head)
        return self.model.ft_decode(result)

    def __mask_invalid_token(
        self, tokens: list[int], valid_token: list[int]
    ) -> list[float]:
        logits = self.model.ft_get_logits_from_input_ids(tokens)
        for i in range(len(logits)):
            if i not in valid_token:
                logits[i] = float("-inf")
        return logits
