from parsing import Parsing
from llm_interaction_handler import FunctionCallHandler, PromptHandler
import sys

try:
    p = Parsing(sys.argv[1:])
    f = FunctionCallHandler()
    pr = PromptHandler()
    oo = f.creat_function_call()
    s = pr.creat_prompt()
    print(len(s))
    for i in s:
        print(i)

    for o in oo:
        print(o)
except Exception as e:
    print(e)
