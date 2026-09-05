from parsing import Parsing
from handler import FunctionCallHandler, PromptHandler
from llm_interaction_handler import LLMInteractionHandler
import sys

try:
    parser: Parsing = Parsing(sys.argv[1:])
    func_handler: FunctionCallHandler = FunctionCallHandler()
    prompt_handler: PromptHandler = PromptHandler()
    function_call = func_handler.creat_function_call()
    prompt = prompt_handler.creat_prompt()
    llm_interaction: LLMInteractionHandler = LLMInteractionHandler(
        function_call, prompt
    )
    llm_interaction.get_all_function_name()


except Exception as e:
    print(e)
