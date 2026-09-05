
from pydantic import BaseModel
from enum import Enum
import re
import json


class IntegerState(Enum):
    START = "start"
    MIDDLE = "middle"
    END = "end"


class IntegerStateMachine(BaseModel):
    vocab: dict[str, int]
    result: str = ""
    state: IntegerState = IntegerState.START

    def get_valid_token_ids(self) -> list[int]:
        pattern: re.Pattern

        match self.state:
            case IntegerState.START:
                pattern = re.compile(r"-?[0-9]*")

            case IntegerState.MIDDLE:
                pattern = re.compile(r"([0-9]+|Ġ)")

            case IntegerState.END:
                return []

        valid_ids = []

        for token, id in self.vocab.items():
            if pattern.fullmatch(token):
                valid_ids.append(id)
        return valid_ids

    def update_state(self, new_token: str):
        self.result += new_token

        match self.state:
            case IntegerState.START:
                self.state = IntegerState.MIDDLE

            case IntegerState.MIDDLE:
                if self.result.endswith("Ġ"):
                    self.state = IntegerState.END

    def is_finished(self) -> bool:
        if self.state is IntegerState.END or len(self.result) >= 16:
            return True
        else:
            return False

    def get_result(self) -> int:
        return int(self.result.strip())
