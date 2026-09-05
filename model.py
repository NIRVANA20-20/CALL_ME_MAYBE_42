from llm_sdk import Small_LLM_Model
import torch
from json import load


class Model:
    def __init__(self) -> None:
        self.model: Small_LLM_Model = Small_LLM_Model()

    def ft_encode(self, text: str) -> list[int]:
        token_ids: torch.Tensor = self.model.encode(text)
        list_token_ids: list[int] = token_ids.squeeze(0).tolist()
        return list_token_ids

    def ft_decode(self, list_ids: list[int]) -> str:
        return self.model.decode(list_ids)

    def ft_get_logits_from_input_ids(
        self, input_ids: list[int]
    ) -> list[float]:  # get logits from input ids
        logits: list[float] = self.model.get_logits_from_input_ids(input_ids)
        return logits

    def get_vocab(self) -> dict[str, int]:
        with open(self.model.get_path_to_vocab_file(), "r") as f:
            vocab: dict[str, int] = load(f)
        return vocab
