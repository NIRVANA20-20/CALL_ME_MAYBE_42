from enum import Enum


class PromptToLlm(str, Enum):
    """Prompt templates for LLM interaction in function calling.

    Attributes:
        GET_FUNCTION_NAME: Prompt template for selecting a function by name.
        GET_PRRAMETERS_FUNCTION: Prompt template for extracting functions
        parameters.
    """

    GET_FUNCTION_NAME = """
    You are a function selector.

    Task:
    - Read the user request and the available functions:
    - Select the single function name that best matches the user request by
    reading the description.
    - Return a JSON object with exactly one field:
      {
        "name": "<function_name>"
      }

    Rules:
    - Output valid JSON only.
    - The value must be the selected function name.
    - Do not add any other keys.

    USER'S REQUEST:
    {PROMPT USER}

    Available functions:
    {FUNCTIONS}
    {
        name: \""""

    GET_PRRAMETERS_FUNCTION = """
        You are a function-calling parameter extraction model.

        Your task is to extract the parameters required by the selected
        functionsfrom the user's request.

        ## RULES

        1. Generate ONLY the parameters as valid JSON.
        2. Use ONLY parameters defined in the function definition.
        3. Extract parameter values directly from the user's request.
        4. Do NOT invent values.

        Examples:
        Answer: {
            "prompt": "Greet shrek",
            "function": "greet(name: string)",
            "description": "Generate a greeting message for a person by name.",
            "arguments": "{"name": "shrek"}
        }

        Answer: {
            "prompt": "Replace all vowels in 'Programming is fun'
            with asterisks"
            "name": "fn_substitute_string_with_regex",
            "description": "Replace all occurrences matching a regex patterni
            in a string.",
            "arguments": {"source_string": "Programming is fun",
            "regex": "[aeiou]", "replacement": "*"},

        Answer: {
            "prompt": "{USER_PROMPT}",
            "function": "{FUNCTION}",
            "arguments": {ARGUMENTS}"""
