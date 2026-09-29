"""
139. Word Break

Given a string `s` and a dictionary of words, return True if `s` can be
segmented into a space-separated sequence of one or more dictionary words.
Words from the dictionary may be reused.

Examples:
s = "leetcode", wordDict = ["leet", "code"] -> True
s = "applepenapple", wordDict = ["apple", "pen"] -> True
s = "catsandog", wordDict = ["cats", "dog", "sand", "and", "cat"] -> False
"""

from functools import lru_cache


"""
Your recursive + memoization approach:
At each index, try every possible next substring. If it is a dictionary word
and the remaining suffix can also be segmented, this index can be broken. Save
the result for each index so the same suffix is not solved repeatedly.

Time: O(n^3) in Python because there are O(n^2) candidate substrings and
creating and hashing each substring can take O(n).
Space: O(n) for the memo and recursion stack, plus the word set.
"""


class Solution:
	def wordBreak(self, s: str, wordDict: list[str]) -> bool:
		n = len(s)
		words = set(wordDict)
		memo: dict[int, bool] = {}

		def helper(index: int) -> bool:
			if index >= n:
				return True

			if index in memo:
				return memo[index]

			for end in range(index + 1, n + 1):
				if s[index:end] in words and helper(end):
					memo[index] = True
					return True

			memo[index] = False
			return False

		return helper(0)


"""
Optimized recursive + memoization:
Let can_break(i) mean the suffix s[i:] can be segmented. Try each possible
next word, up to the longest dictionary word. If it matches and the remaining
suffix can also be segmented, the whole suffix is valid. Cache each start
index to avoid repeating work.

Time: O(n * L^2) in Python, where L is the maximum word length; slicing and
hashing candidate substrings can each take up to O(L).
Space: O(n) for the cache and recursion stack, plus the word set.
"""


class OptimizedMemoizedSolution:
	def wordBreak(self, s: str, wordDict: list[str]) -> bool:
		words = set(wordDict)
		max_word_length = max((len(word) for word in words), default=0)

		@lru_cache(maxsize=None)
		def can_break(start: int) -> bool:
			if start == len(s):
				return True

			end_limit = min(len(s), start + max_word_length)
			for end in range(start + 1, end_limit + 1):
				if s[start:end] in words and can_break(end):
					return True

			return False

		return can_break(0)


"""
Tabulation:
Let can_break[end] indicate whether the prefix s[:end] can be segmented.
Start with can_break[0] = True. For each end position, look backward only as
far as the longest dictionary word; a matching word extends any valid prefix.

Time: O(n * L^2) in Python due to candidate substring slicing and hashing.
Space: O(n) for the DP array, plus the word set.
"""


class TabulationSolution:
	def wordBreak(self, s: str, wordDict: list[str]) -> bool:
		words = set(wordDict)
		max_word_length = max((len(word) for word in words), default=0)
		can_break = [False] * (len(s) + 1)
		can_break[0] = True

		for end in range(1, len(s) + 1):
			start_limit = max(0, end - max_word_length)
			for start in range(start_limit, end):
				if can_break[start] and s[start:end] in words:
					can_break[end] = True
					break

		return can_break[len(s)]
