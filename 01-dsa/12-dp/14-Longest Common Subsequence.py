"""
1143. Longest Common Subsequence

Given two strings, return the length of their longest common subsequence. A
subsequence preserves character order but does not need to be contiguous.

Examples:
text1 = "abcde", text2 = "ace" -> 3
text1 = "abc", text2 = "abc" -> 3
text1 = "abc", text2 = "def" -> 0
"""

from functools import lru_cache


"""
Recursive + memoization:
At indices i and j, matching characters contribute one and advance both
indices. Otherwise, skip a character from either string and keep the longer
result. Cache each index pair.

Time: O(m * n)
Space: O(m * n) for cached states, plus O(m + n) recursion depth.
"""


class MemoizedSolution:
	def longestCommonSubsequence(self, text1: str, text2: str) -> int:
		@lru_cache(maxsize=None)
		def lcs(first_index: int, second_index: int) -> int:
			if first_index == len(text1) or second_index == len(text2):
				return 0

			if text1[first_index] == text2[second_index]:
				return 1 + lcs(first_index + 1, second_index + 1)

			return max(
				lcs(first_index + 1, second_index),
				lcs(first_index, second_index + 1),
			)

		return lcs(0, 0)


"""
Tabulation:
Build the same recurrence from left to right. For each matching character pair,
use one plus the previous row's diagonal. Otherwise, use the maximum of the
value above and the value to the left. Keep only one row, iterating over the
shorter string to reduce memory.

Time: O(m * n)
Space: O(min(m, n))
"""


class Solution:
	def longestCommonSubsequence(self, text1: str, text2: str) -> int:
		if len(text1) < len(text2):
			text1, text2 = text2, text1

		previous_row = [0] * (len(text2) + 1)

		for first_character in text1:
			previous_diagonal = 0
			for index, second_character in enumerate(text2):
				old_value = previous_row[index + 1]
				if first_character == second_character:
					previous_row[index + 1] = previous_diagonal + 1
				else:
					previous_row[index + 1] = max(
						previous_row[index + 1], previous_row[index]
					)
				previous_diagonal = old_value

		return previous_row[-1]
