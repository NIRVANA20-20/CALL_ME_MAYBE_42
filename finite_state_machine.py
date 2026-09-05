from typing_extensions import override


class TokensValid:

    all_tokens: dict[int, "TokensValid"] = {}

    def __init__(self, curent_token: int) -> None:
        self.curent_token: int = curent_token
        self.children: list["TokensValid"] = []
        TokensValid.all_tokens[curent_token] = self

    @override
    def __eq__(self, value: object) -> bool:
        if isinstance(value, "TokensValid"):
            return value.curent_token == self.curent_token
        return False


class GuideModel:
    def __init__(self, tokens_valid: list[list[int]]) -> None:
        self.tokens_valid: list[list[int]] = tokens_valid
        self.head_tokens: list[TokensValid] = []
        self.__implement_tree_of_tokens()

    def __get_head(self, value: int) -> TokensValid:
        for head in self.head_tokens:
            if head.curent_token == value:
                return head
        new_head: TokensValid = TokensValid(value)
        self.head_tokens.append(new_head)

        return new_head

    def __get_children(
        self, head: TokensValid, children_value: int
    ) -> TokensValid:  # get children
        for children in head.children:
            if children.curent_token == children_value:
                return children
        new_children: TokensValid = TokensValid(children_value)
        head.children.append(new_children)
        return new_children

    def __implement_tree_of_tokens(self) -> None:
        for row in self.tokens_valid:
            head: TokensValid = self.__get_head(row[0])
            for item in row[1:]:
                head = self.__get_children(head, item)

    @staticmethod
    def __get_object(value: int) -> TokensValid:
        return TokensValid.all_tokens[value]

    def get_the_valid_tokens(self, token_id: int | None) -> list[int]:
        if token_id is None:
            return [token.curent_token for token in self.head_tokens]
        head: TokensValid = GuideModel.__get_object(token_id)
        return [token.curent_token for token in head.children]
