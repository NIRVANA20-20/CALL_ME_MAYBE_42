from prompt import Prompt
from funcionCall import FunctionCall


class LLMInteractionHandler:
    def __init__(
        self, function_calls: list[FunctionCall], prompts: list[Prompt]
    ) -> None:
        self.function_calls: list[FunctionCall] = function_calls
        self.prompts: list[Prompt] = prompts
