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
    Pick the single function that best matches the
            request and answer with a JSON function call.
            Available functions: {FUNCTIONS}
            Request: {PROMPT}
            Answer: """
