# Design Add and Search Words Data Structure

"""
Question:
Design a data structure that supports adding words and searching for a word
with '.' wildcard characters.

Idea:
This uses a trie for word storage. For search, we do DFS from the root and
allow '.' to match any single character. This is the classic prefix-tree
pattern for wildcard string matching.
"""


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word: str) -> bool:
        def dfs(node: TrieNode, index: int) -> bool:
            if index == len(word):
                return node.is_end

            ch = word[index]

            if ch != '.':
                if ch not in node.children:
                    return False
                return dfs(node.children[ch], index + 1)

            for child in node.children.values():
                if dfs(child, index + 1):
                    return True
            return False

        return dfs(self.root, 0)


# Example:
# wd = WordDictionary()
# wd.addWord("bad")
# wd.addWord("dad")
# wd.addWord("mad")
# wd.search("pad") -> False
# wd.search("bad") -> True
# wd.search(".ad") -> True
# wd.search("b..") -> True

if __name__ == "__main__":
    wd = WordDictionary()
    for word in ["bad", "dad", "mad", "word", "work"]:
        wd.addWord(word)

    assert wd.search("bad") is True
    assert wd.search("pad") is False
    assert wd.search(".ad") is True
    assert wd.search("b..") is True
    assert wd.search("w..d") is True
    assert wd.search("w...k") is False

    print("WordDictionary works.")
