from typing import TypeAlias, TypeVar, Literal
from pydantic import BaseModel

ArgType: TypeAlias = int | float | str | bool

ResultType: TypeAlias = list[dict[str, ArgType | dict[str, ArgType]]]

TypeValue = Literal["number", "string", "boolean", "integer"]

T = TypeVar("T", int, float, str, bool)

T_B = TypeVar("T_B", bound=BaseModel)
