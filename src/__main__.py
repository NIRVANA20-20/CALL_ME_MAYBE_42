"""Main entry point for CALL_ME_MAYBE_42 function calling system."""

from functionCall import FunctionCall
from parsing import Parsing
from handler import FunctionCallHandler, PromptHandler
from llm_interaction_handler import LLMInteractionHandler
import sys


if __name__ == "__main__":
    parser: Parsing = Parsing(sys.argv[1:])
    func_handler: FunctionCallHandler = FunctionCallHandler()
    prompt_handler: PromptHandler = PromptHandler()
    function_call = func_handler.creat_function_call()
    prompt = prompt_handler.creat_prompt()
    llm_interaction: LLMInteractionHandler = LLMInteractionHandler(function_call, prompt)
    llm_interaction.writeFunctionResult()
