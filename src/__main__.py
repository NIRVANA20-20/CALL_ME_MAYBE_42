from .llm_interaction_handler import LLMInteractionHandler

from .prompt import Prompt
from .functionCall import FunctionDefinitionModel
from .parsing import Parsing
from .model import Model
from pydantic import ValidationError
import sys


def main() -> None:
    """Main entry point for CALL_ME_MAYBE_42 function calling system."""
    model: Model = Model()
    parser: Parsing = Parsing(sys.argv)
    functions_definition: dict[str, FunctionDefinitionModel] = (
        parser.create_function_def()
    )
    prompts: list[Prompt] = parser.create_prompt()
    llm_interaction: LLMInteractionHandler = LLMInteractionHandler(
        functions_definition, prompts, model
    )
    llm_interaction.writeFunctionResult()


if __name__ == "__main__":
    main()
