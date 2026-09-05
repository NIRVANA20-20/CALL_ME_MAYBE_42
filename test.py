from llm_sdk import Small_LLM_Model
import json


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class ConstrainedTrie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, token_ids):
        node = self.root
        for tid in token_ids:
            if tid not in node.children:
                node.children[tid] = TrieNode()
                print(node.children[tid])
            node = node.children[tid]
        print(node.children)
        node.is_end = True

    def get_valid_next_tokens(self, prefix):
        node = self.root
        for tid in prefix:
            if tid not in node.children:
                return set()
            node = node.children[tid]
        return set(node.children.keys())

    def is_complete(self, prefix):
        node = self.root
        for tid in prefix:
            if tid not in node.children:
                return False
            node = node.children[tid]
        return node.is_end

    def all_labels(self):
        results = []

        def walk(node, path):
            if node.is_end:
                results.append(tuple(path))
            for tid, child in node.children.items():
                walk(child, path + [tid])

        walk(self.root, [])
        return results


model = Small_LLM_Model()

path = model.get_path_to_vocab_file()

print(path)

exit(0)

with open(model.get_path_to_vocab_file(), "r") as f:
    vocab = json.load(f)

exm = "ft_add_nbr"


token_id = model.encode(exm).squeeze(0).tolist()

i = 0
for key, value in vocab.items():
    if value in token_id:
        print(key, value)
