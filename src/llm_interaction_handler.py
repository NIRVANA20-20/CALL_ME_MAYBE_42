from .functionCall import FunctionCall
from .gen_function_name import GenerateFunctionName
from .gen_args_function import GenerateArgFunction
from .filemanager import FileManager
from .project_types import ArgType, ResultType
from .prompt import Prompt
from .model import Model
import json


class LLMInteractionHandler:
    """Orchestrate LLM-based function calling from user prompts.

    Attributes:
        functions_call: Dictionary of available function calls.
        prompts: List of user prompts.
        model: The language model instance.
        gen_function: Generator for function names.
        gen_arg: Generator for function arguments.
        file_manager: File manager for output.
    """

    def __init__(
        self, functions_call: dict[str, FunctionCall], prompts: list[Prompt]
    ) -> None:
        """Initialize the LLM interaction handler.

        Args:
            functions_call: Dictionary mapping function names to FunctionCall
            objects.
            prompts: List of user prompts to process.
        """
        self.functions_call: dict[str, FunctionCall] = functions_call
        self.prompts: list[Prompt] = prompts
        self.model: Model = Model()
        self.gen_function: GenerateFunctionName = GenerateFunctionName(
            self.functions_call, self.model
        )
        self.gen_arg: GenerateArgFunction = GenerateArgFunction(self.model)
        self.file_manager: FileManager = FileManager()

    def get_all_function_name(
        self,
    ) -> ResultType:
        """Generate function calls for all prompts.

        Returns:
            List of dictionaries containing prompt, function name, and
            parameters.
        """
        return_val: ResultType = list()
        for prompt in self.prompts:
            generate_result: dict[str, ArgType | dict[str, ArgType]] = dict()
            generate_result["prompt"] = prompt.prompt
            function_name: str = self.gen_function.get_function_name(
                prompt.prompt
            )  # FUNCTION NAME
            generate_result["name"] = function_name
            generate_result["parameters"] = self.gen_arg(
                self.functions_call[function_name], prompt.prompt
            )
            return_val.append(generate_result)
            print(json.dumps(generate_result))
        return return_val

    def writeFunctionResult(self) -> None:
        """Generate and write all function call results to file."""
        prompts_result: list[dict[str, ArgType | dict[str, ArgType]]] = (
            self.get_all_function_name()
        )
        self.file_manager.write_to_file(prompts_result)
