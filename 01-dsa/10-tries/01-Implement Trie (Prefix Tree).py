# Implement Trie (Prefix Tree)

"""
Question:
Implement a trie with insert, search, and startsWith operations.

A trie stores characters in a tree, where each node represents one character.
This makes prefix lookup very fast because you only follow the path for the
prefix instead of scanning every word in a dictionary.

Example:
trie = Trie()
trie.insert("apple")
assert trie.search("apple") == True
assert trie.search("app") == False
assert trie.startsWith("app") == True
"""


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word: str) -> bool:
        node = self._find_node(word)
        return node is not None and node.is_end

    def startsWith(self, prefix: str) -> bool:
        return self._find_node(prefix) is not None

    def _find_node(self, word: str):
        node = self.root
        for ch in word:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node


# Interview idea:
# - Each node represents one character.
# - The children dictionary stores the next character choices.
# - The `is_end` flag tells us if a complete word ends at this node.
# - For `startsWith(prefix)`, we just check whether the prefix path exists.
#
# Time complexity:
# - insert: O(len(word))
# - search: O(len(word))
# - startsWith: O(len(prefix))
# Space complexity: O(total characters stored)


if __name__ == "__main__":
    trie = Trie()
    words = ["apple", "app", "banana", "bat", "batter"]

    for word in words:
        trie.insert(word)

    assert trie.search("apple") is True
    assert trie.search("app") is True
    assert trie.search("banana") is True
    assert trie.search("batt") is False
    assert trie.startsWith("app") is True
    assert trie.startsWith("ba") is True
    assert trie.startsWith("z") is False

    print("Trie works.")
