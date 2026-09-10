from pydantic import BaseModel, Field
from typing import Literal

from typing_extensions import override


class ParameterFunctionCall(BaseModel):
    type_value: Literal["number", "string", "boolean", "integer"] = Field(
        alias="type"
    )

class FunctionCall(BaseModel):
    name: str = Field(min_length=1)
    description: str = Field(min_length=1)
    parameters: dict[str, ParameterFunctionCall]
    returns: ParameterFunctionCall

    @override
    def __str__(self) -> str:
        params = ", ".join(
            f"{name}: {type_a.type_value}" for name, type_a in self.parameters.items()
        )
        return (
            f"{self.name}({params}) -> {self.returns.type_value}, \n "
            + f'        "description": {self.description}'
        )
