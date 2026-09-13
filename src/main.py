"""Legacy main module - use __main__.py instead as the entry point.

This module contains the original implementation that has been moved to __main__.py.
"""

from functionCall import FunctionCall
from parsing import Parsing
from handler import FunctionCallHandler, PromptHandler
from llm_interaction_handler import LLMInteractionHandler
import sys


parser: Parsing = Parsing(sys.argv[1:])
func_handler: FunctionCallHandler = FunctionCallHandler()
prompt_handler: PromptHandler = PromptHandler()
function_call = func_handler.creat_function_call()
prompt = prompt_handler.creat_prompt()
llm_interaction: LLMInteractionHandler = LLMInteractionHandler(function_call, prompt)
llm_interaction.writeFunctionResult()

# llm_interaction.gen_arg.gen_parameters_function(function_call[0], prompt[0].prompt)
# llm_interaction.gen_arg.gen_numbers()


