from finite_state_machine import GuideModel
from model import Model
from prompt_to_llm import PromptToLlm
import numpy


class GenerateArgFunction:
    def __init__(self, function_call: str, guide: GuideModel) -> None:
        self.function_call: str = function_call
        self.model: Model = Model()

    def gen_parameters_function(self, prompt: str) -> None:
        functions: str = self.function_call
        tokens = self.model.ft_encode(
            PromptToLlm.GET_PRRAMETERS_FUNCTION.value.replace(
                "{FUNCTIONS}", functions
            ).replace("{PROMPT USER}", prompt)
        )
        result: list[int] = []
        head: int | None = None
        while True:
            logits = self.model.ft_get_logits_from_input_ids(tokens + result)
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
