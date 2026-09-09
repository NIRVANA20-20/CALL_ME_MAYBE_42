from model import Model


class HeadToken:
    def __init__(self, curent_token: int) -> None:
        self.curent_token: int = curent_token
        self.next_valid_token: HeadToken | None = None


class GenNumberGuide:
    def __init__(self, prototype_args: str) -> None:
        self.model: Model = Model()
        self.proto: str = prototype_args
        self.head: HeadToken | None = None
        self.next: HeadToken | None = None

    def __implement_tree(self) -> None:
        for c in self.curent_token:
            self.head = HeadToken(self.model.ft_encode(c))
