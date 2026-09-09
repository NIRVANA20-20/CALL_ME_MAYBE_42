from typing_extensions import override


class TokensValid:
    def __init__(self, curent_token: None | int = None) -> None:
        self.curent_token: int | None = curent_token
        self.children: dict[int, "TokensValid"] = {}

    @override
    def __eq__(self, value: object) -> bool:
        if isinstance(value, "TokensValid"):
            return value.curent_token == self.curent_token
        return False


class GuideModel:
    def __init__(self, tokens_valid: list[list[int]]) -> None:
        self.tokens_valid: list[list[int]] = tokens_valid
        self.head_tokens: TokensValid = TokensValid()
        self.__implement_tree_of_tokens()

    def __add_or_get_head(self, value: int) -> TokensValid:
        for token_id, _ in self.head_tokens.children.items():
            if token_id == value:
                return self.head_tokens.children[token_id]
        new_token: TokensValid = TokensValid(value)
        self.head_tokens.children[value] = new_token
        return new_token

    def __get_children(
        self, head: TokensValid, children_value: int
    ) -> TokensValid:  # get children
        for key, children in head.children.items():
            if key == children_value:
                return children
        new_children: TokensValid = TokensValid(children_value)
        head.children[children_value] = new_children
        return new_children

    def __implement_tree_of_tokens(self) -> None:
        for row in self.tokens_valid:
            head: TokensValid = self.__add_or_get_head(row[0])
            for item in row[1:]:
                head = self.__get_children(head, item)

    def __get_object(self, value: list[int], head: TokensValid) -> TokensValid:
        if len(value) == 1:
            return head
        head_token: TokensValid = self.__add_or_get_head(value[0])
        for token in value[1:]:
            head_token = head_token.children[token]
        return head_token

    def get_the_valid_tokens(self, token_ids: list[int] | None) -> list[int]:
        if not token_ids:
            return [value for value, _ in self.head_tokens.children.items()]
        head: TokensValid = self.__get_head(token_ids[0])
        head_token: TokensValid = self.__get_object(token_ids, head)
        return [key for key, _ in head_token.children.items()]
