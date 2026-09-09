from enum import Enum


class PromptToLlm(str, Enum):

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
    You are a function argument extraction assistant.

    Extract the number values required by the function from the user's request.

    Rules:

    1. Return ONLY a valid JSON object.
    2. Use the exact parameter names from the function.
    3. Values MUST be numbers.
    4. Do not invent or guess values.
    5. If a number is missing, return `null`.
    6. Do not return explanations or extra text.


    Exemples:
    {
        "prompt": "what is the sum of 4 and 3?",
        "function": "fn_add_numbers(a: number, b: number)",
        "description": "Add two numbers together and return their sum.",
        "arguments": {
            "a": 4,
            "b": 3,
        }
    }

    Answer: {
        "prompt": {PROMPT},
        "function": {FUNCTION},
        "arguments": {ARGUMENTS}"""
