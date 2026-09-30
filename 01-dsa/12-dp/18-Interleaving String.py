"""
97. Interleaving String

Given strings `s1`, `s2`, and `s3`, return True if `s3` can be formed by
interleaving `s1` and `s2` while preserving the order of characters from each
input string.

Examples:
s1 = "aabcc", s2 = "dbbca", s3 = "aadbbcbcac" -> True
s1 = "aabcc", s2 = "dbbca", s3 = "aadbbbaccc" -> False
s1 = "", s2 = "", s3 = "" -> True
"""


"""
Recursive + dictionary memoization:
Let can_interleave(i, j) mean the prefixes s1[:i] and s2[:j] can form the
prefix s3[:i + j]. The next character in s3 can come from the next character
of s1, the next character of s2, or either when they match. Cache `(i, j)`.

The lengths must satisfy len(s1) + len(s2) == len(s3).

Time: O(m * n)
Space: O(m * n) for the memo, plus O(m + n) recursion depth.
"""


class MemoizedSolution:
	def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
		if len(s1) + len(s2) != len(s3):
			return False

		memo: dict[tuple[int, int], bool] = {}

		def can_interleave(first_index: int, second_index: int) -> bool:
			
			third_index = first_index + second_index
			
			if third_index == len(s3):
				return True

			state = (first_index, second_index)
			if state in memo:
				return memo[state]

			matches_first = (
				first_index < len(s1)
				and s1[first_index] == s3[third_index]
				and can_interleave(first_index + 1, second_index)
			)
			
			matches_second = (
				second_index < len(s2)
				and s2[second_index] == s3[third_index]
				and can_interleave(first_index, second_index + 1)
			)
			
			memo[state] = matches_first or matches_second
			
			return memo[state]

		return can_interleave(0, 0)


"""
Tabulation:
Let dp[j] indicate whether the processed prefix of s1 and the first j
characters of s2 form the corresponding prefix of s3. At each cell, the last
character must come from s1 (the previous row) or s2 (the previous column).
Use the shorter input string for the stored row.

Time: O(m * n)
Space: O(min(m, n))
"""


class Solution:
	def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
		if len(s1) + len(s2) != len(s3):
			return False
		if len(s2) > len(s1):
			s1, s2 = s2, s1

		possible = [False] * (len(s2) + 1)
		possible[0] = True

		for second_index in range(1, len(s2) + 1):
			possible[second_index] = (
				possible[second_index - 1]
				and s2[second_index - 1] == s3[second_index - 1]
			)

		for first_index in range(1, len(s1) + 1):
			possible[0] = (
				possible[0]
				and s1[first_index - 1] == s3[first_index - 1]
			)

			for second_index in range(1, len(s2) + 1):
				third_index = first_index + second_index - 1
				from_first = (
					possible[second_index]
					and s1[first_index - 1] == s3[third_index]
				)
				from_second = (
					possible[second_index - 1]
					and s2[second_index - 1] == s3[third_index]
				)
				possible[second_index] = from_first or from_second

		return possible[-1]
