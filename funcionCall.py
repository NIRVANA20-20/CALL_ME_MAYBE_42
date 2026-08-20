from pydantic import BaseModel, Field


class ParameterFunctionCall(BaseModel):
    type: str = Field(min_length=1)


class FunctionCall(BaseModel):
    name: str = Field(min_length=1)
    description: str = Field(min_length=1)
    parameters: dict[str, ParameterFunctionCall]
    returns: ParameterFunctionCall
