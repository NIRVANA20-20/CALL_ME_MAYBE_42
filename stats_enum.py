from enum import Enum, auto

class StateGenNumber(Enum):
    START = auto()
    SIGN = auto()
    INTEGER = auto()
    DECIMAL = auto()
    END = auto()

class StateGenString(Enum):
    START = auto()
    BODY = auto()
    END = auto()
