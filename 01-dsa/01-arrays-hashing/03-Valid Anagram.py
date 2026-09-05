'''
242. Valid Anagram

Given two strings s and t, return True if t is an anagram of s; otherwise,
return False.

An anagram contains exactly the same characters with the same frequencies.

Examples:
s = "anagram", t = "nagaram" -> True
s = "rat", t = "car"            -> False
'''

from collections import Counter


# Hash map / frequency count: Time O(n) | Extra space O(n)
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Strings of different lengths cannot have identical frequencies.
        if len(s) != len(t):
            return False

        counts = {}

        for character in s:
            counts[character] = counts.get(character, 0) + 1

        for character in t:
            if character not in counts:
                return False

            counts[character] -= 1

            # More occurrences in t than in s means it is not an anagram.
            if counts[character] < 0:
                return False

        return True


# Alternative with Counter: Time O(n) | Extra space O(n)
class CounterSolution:
    def isAnagram(self, s: str, t: str) -> bool:
        return Counter(s) == Counter(t)


# Sorting alternative: Time O(n log n) | Extra space O(n)
class SortingSolution:
    def isAnagram(self, s: str, t: str) -> bool:
        return sorted(s) == sorted(t)
