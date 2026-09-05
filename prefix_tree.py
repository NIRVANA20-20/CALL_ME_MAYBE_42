class TrieNode:
    def __init__(self, value: str | None = None) -> None:
        self.value: str | None
        self.children: dict[str, str] = dict()
        self.is_end: bool = False


class PrefixTree:
    pass
