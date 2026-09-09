from enum import Enum
from collections.abc import Generator


class StateTok(Enum):
    START = [""]
    SIGN = ["-", "+", "0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
    INTEGER = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "."]
    FRACTION = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
    END = [None]


class TrieNode:
    def __init__(self, value: list[str]) -> None:
        self.token_valid: list[str] = value
        self.children: dict[StateTok, "TrieNode"] = dict()

    def __get_tokens_ids(self) -> list[int]:
        tokens_ids: list[int] = []
        for c in self.token_valid:
            tokens_ids.append(self.model.ft_encode(c)[0])

        return tokens_ids


class PrefixTree:
    def __init__(self) -> None:
        self.root: TrieNode = TrieNode(StateTok.START.value)
        self.__stock: TrieNode | None = None
        self.__implement_tree()

    def __add_node(self, head: TrieNode, state: StateTok) -> None:
        new_node: TrieNode = TrieNode(state.value)
        head.children[state] = new_node

    def yeild_states(self) -> Generator[StateTok]:
        yield StateTok.START
        yield StateTok.SIGN
        yield StateTok.INTEGER
        yield StateTok.FRACTION
        yield StateTok.END

    def __implement_tree(self) -> None:
        for state in self.yeild_states():
            match state:
                case StateTok.START:
                    self.__add_node(self.root, state.SIGN)
                    self.__add_node(self.root, state.INTEGER)
                case StateTok.SIGN:
                    sing_node: TrieNode = self.root.children[StateTok.SIGN]
                    sing_node.children[StateTok.INTEGER] = self.root.children[
                        StateTok.INTEGER
                    ]
                case StateTok.INTEGER:
                    integer: TrieNode = self.root.children[StateTok.INTEGER]
                    self.__add_node(integer, StateTok.END)
                    self.__stock = integer.children[StateTok.FRACTION]
                case StateTok.FRACTION:
                    self.__add_node(self.__curren_head, StateTok.END)
                case StateTok.END:
                    return
