from typing import TypeAlias, TypeVar, Literal
from pydantic import BaseModel


ArgType: TypeAlias = int | float | str | bool

class FunctionCalling(BaseModel):
    prompt: str
    function: str
    arguments: dict[str, ArgType]

    class ConfigDict:
        extra: str = "forbid"


TypeValue = Literal["number", "string", "boolean", "integer"]

T = TypeVar("T", int, float, str, bool)

T_B = TypeVar("T_B", bound=BaseModel)
