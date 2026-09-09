from prefix_tree import PrefixTree, TrieNode


class FinitStateMachineNumber:
    def __init__(self) -> None:
        self.tree: PrefixTree = PrefixTree()
        self.head: PrefixTree | None = None

    def __get_valid_token(self, current: str) -> list[int]:
        if not current.endswith(":"):
            return []

        if current.endswith(":"):
            root: TrieNode = self.tree.root
            return self.tre
