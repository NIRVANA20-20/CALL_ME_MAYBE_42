from llm_sdk import Small_LLM_Model
import torch
from json import load
from typing import TypeVar

Tmodel = TypeVar("Tmodel", bound="Model")
class Model:
    _instance: Tmodel | None = None
    model: Small_LLM_Model | None = None

    def __new__(cls) -> Tmodel:
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def set_model(self) -> None:
        self.model = Small_LLM_Model()

    def ft_encode(self, text: str) -> list[int]:
        if self.model is None:
            raise ValueError("Model not initialized")
        token_ids: torch.Tensor = self.model.encode(text)
        list_token_ids: list[int] = token_ids.squeeze(0).tolist()
        return list_token_ids

    def ft_decode(self, list_ids: list[int]) -> str:
        if self.model is None:
            raise ValueError("Model not initialized")
        return self.model.decode(list_ids)

    def ft_get_logits_from_input_ids(
        self, input_ids: list[int]
    ) -> list[float]:  # get logits from input ids
        if self.model is None:
            raise ValueError("Model not initialized")
        logits: list[float] = self.model.get_logits_from_input_ids(input_ids)
        return logits

    def get_vocab(self) -> dict[str, int]:
        if self.model is None:
            raise ValueError("Model not initialized")
        with open(self.model.get_path_to_vocab_file(), "r") as f:
            vocab: dict[str, int] = load(f)
        return vocab
