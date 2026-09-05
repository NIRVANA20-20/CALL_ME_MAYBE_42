from pydantic import BaseModel, Field
from typing import Literal

from typing_extensions import override


class ParameterFunctionCall(BaseModel):
    type: Literal["number", "string", "boolean"]


class FunctionCall(BaseModel):
    name: str = Field(min_length=1)
    description: str = Field(min_length=1)
    parameters: dict[str, ParameterFunctionCall]
    returns: ParameterFunctionCall

    @override
    def __str__(self) -> str:
        params = ", ".join(
            f"{name}: {type.type}" for name, type in self.parameters.items()
        )
        return (
            f"def {self.name}({params}) -> {self.returns.type}: \n "
            + f"   description: {self.description}"
        )
