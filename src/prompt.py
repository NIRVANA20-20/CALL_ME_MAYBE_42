from typing import ClassVar

from pydantic import BaseModel, Field, ConfigDict


class Prompt(BaseModel):
    """Represents a user prompt for function calling.

    Attributes:
        prompt: The prompt text (must be non-empty).
    """

    model_config: ClassVar[ConfigDict] = ConfigDict(extra="forbid")

    prompt: str = Field(min_length=1)
