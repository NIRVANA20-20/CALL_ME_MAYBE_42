from typing import TypeAlias, TypeVar, Literal
from pydantic import BaseModel

ArgType: TypeAlias = int | float | str | bool

TypeValue = Literal["number", "string", "boolean", "integer"]

T = TypeVar("T")

T_B = TypeVar("T_B", bound=BaseModel)

Tfilemanager = TypeVar("Tfilemanager", bound="FileManager")
