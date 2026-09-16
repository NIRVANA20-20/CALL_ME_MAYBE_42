from .parsing import Parsing
from .handler import FunctionCallHandler, PromptHandler
from .llm_interaction_handler import LLMInteractionHandler
from pydantic import ValidationError
import sys


def main() -> None:
    """Main entry point for CALL_ME_MAYBE_42 function calling system."""
    try:
        parser: Parsing = Parsing(sys.argv)
        parser.check_args()
        func_handler: FunctionCallHandler = FunctionCallHandler()
        prompt_handler: PromptHandler = PromptHandler()
        function_call = func_handler.creat_function_call()
        prompt = prompt_handler.creat_prompt()
        llm_interaction: LLMInteractionHandler = LLMInteractionHandler(
            function_call, prompt
        )
        llm_interaction.writeFunctionResult()
    except PermissionError as e:
        print(e)
    except ValidationError as e:
        print(e)
    except FileNotFoundError as e:
        print(e)
    except TypeError as e:
        print(e)
    except ValueError as e:
        print(e)


if __name__ == "__main__":
    main()
