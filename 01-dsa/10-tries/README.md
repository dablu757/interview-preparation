# Trie Cheat Sheet

Quick revision guide for trie problems.

## Core patterns

### 1) Prefix matching
- Use a trie when the problem asks about prefixes, words, or dictionary lookup.
- Each node represents one character.
- Children map to next letters.
- `is_end` marks a complete word.

### 2) Insert and search
- Insert each character along the path.
- Search by walking the tree from the root.
- If a required child is missing, the word is not present.

### 3) Word break / prefix DP
- Trie can reduce repeated prefix checking.
- Combine trie + DP when you need to decide if a string can be segmented.

### 4) Lexicographic order
- Trie naturally gives sorted word order by DFS traversal.
- Useful for dictionary-like problems and auto-complete logic.

## Typical questions
- Word Search / prefix search
- Implement Trie
- Replace Words
- Longest Word in Dictionary
- Word Break with trie optimization
- Prefix tree problems with string matching

## Quick templates

### Trie node
```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
```

### Insert
```python
node = root
for ch in word:
    node = node.children.setdefault(ch, TrieNode())
node.is_end = True
```

### Search
```python
node = root
for ch in word:
    if ch not in node.children:
        return False
    node = node.children[ch]
return node.is_end
```

## Common mistakes
- Forgetting to create child nodes for missing letters
- Confusing `is_end` with a normal node state
- Using a trie when a hashmap / set is enough
- Not resetting path when backtracking in word-search variants

## Fast recall
- Need prefix lookup? -> trie
- Need many string lookups with shared prefixes? -> trie
- Need dictionary + search + insertion? -> trie
- Need ordered word traversal? -> trie DFS

## Interview mindset
- Trie is the right tool when the same prefixes are repeated many times.
- The real win is reducing repeated substring checks from expensive repeated scans to direct path traversal.
