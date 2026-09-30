"""
115. Distinct Subsequences

Given strings `s` and `t`, return the number of distinct subsequences of `s`
that equal `t`. A subsequence is formed by deleting zero or more characters
without changing the order of the remaining characters.

Examples:
s = "rabbbit", t = "rabbit" -> 3
s = "babgbag", t = "bag" -> 5
"""


"""
Recursive + dictionary memoization:
Let count(i, j) be the number of ways the suffix s[i:] can form t[j:]. We can
always skip s[i]. If s[i] equals t[j], we can also use it and advance both
indices. Reaching the end of t gives one match; exhausting s first gives none.

Recurrence when the characters match:
    count(i, j) = count(i + 1, j) + count(i + 1, j + 1)
Otherwise:
    count(i, j) = count(i + 1, j)

Time: O(len(s) * len(t))
Space: O(len(s) * len(t)) for the memo, plus recursion depth.
"""


class MemoizedSolution:
	def numDistinct(self, s: str, t: str) -> int:
		memo: dict[tuple[int, int], int] = {}

		def count_from(source_index: int, target_index: int) -> int:
			if target_index == len(t):
				return 1
			if source_index == len(s):
				return 0

			state = (source_index, target_index)
			if state in memo:
				return memo[state]

			ways = count_from(source_index + 1, target_index)
			if s[source_index] == t[target_index]:
				ways += count_from(source_index + 1, target_index + 1)

			memo[state] = ways
			return ways

		return count_from(0, 0)


"""
Tabulation:
Let ways[j] count how many source prefixes form the first j characters of t.
Initialize ways[0] = 1 because there is one way to form the empty target.
For each source character, update matching target positions from right to left
so the same source character cannot be reused in one subsequence.

Time: O(len(s) * len(t))
Space: O(len(t))
"""


class Solution:
	def numDistinct(self, s: str, t: str) -> int:
		ways = [0] * (len(t) + 1)
		ways[0] = 1

		for source_character in s:
			for target_index in range(len(t) - 1, -1, -1):
				if source_character == t[target_index]:
					ways[target_index + 1] += ways[target_index]

		return ways[-1]
