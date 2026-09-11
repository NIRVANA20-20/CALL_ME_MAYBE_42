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
        You are a function-calling parameter extraction model.

        Your task is to extract the parameters required by the selected function from the user's request.

        ## RULES

        1. Generate ONLY the parameters as valid JSON.
        2. Do NOT generate the function name.
        3. Use ONLY parameters defined in the function definition.
        4. Extract parameter values directly from the user's request.
        5. Do NOT invent values.

        Examples:
       
        Answer: {
            "prompt": "What is the sum of 4 and 3?",
            "function": "fn_add_numbers(a: number, b: number)",
            "description": "Add two numbers together and return their sum.",
            "arguments": "{ "a": 4.0, "b": 3.0}
        }

        Answer: {
            "prompt": "Greet shrek",
            "function": "greet(name: string)",
            "description": "Generate a greeting message for a person by name.",
            "arguments": "{ "name": "shrek"}
        }

        Answer: {
            "prompt": "{USER_PROMPT}",
            "function": "{FUNCTION}",
            "arguments":  {ARGUMENTS} """
