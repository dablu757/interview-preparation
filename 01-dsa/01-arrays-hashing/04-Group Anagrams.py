'''
49. Group Anagrams

Given an array of strings, group the strings that are anagrams of each other.
The groups may be returned in any order.

Example:
strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
-> [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
'''

from collections import defaultdict
from typing import DefaultDict, List, Tuple


# Character-frequency key: Time O(n * k) | Extra space O(n * k)
# n = number of strings, k = maximum string length
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups: DefaultDict[Tuple[int, ...], List[str]] = defaultdict(list)

        for word in strs:
            # Anagrams have identical counts for every lowercase letter.
            counts = [0] * 26

            for character in word:
                counts[ord(character) - ord("a")] += 1

            # A list cannot be a dictionary key, so convert it to a tuple.
            groups[tuple(counts)].append(word)

        return list(groups.values())


# Sorting-key alternative: Time O(n * k log k) | Extra space O(n * k)
class SortingSolution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups: DefaultDict[str, List[str]] = defaultdict(list)

        for word in strs:
            key = "".join(sorted(word))
            groups[key].append(word)

        return list(groups.values())
