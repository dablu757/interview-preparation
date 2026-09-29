"""
91. Decode Ways

A string of digits can be decoded using A = 1, B = 2, ..., Z = 26. Return the
number of ways to decode the string. A leading zero or a zero not paired with
1 or 2 makes a decoding invalid.

Examples:
s = "12" -> 2 ("AB" or "L")
s = "226" -> 3 ("BBF", "BZ", or "VF")
s = "06" -> 0
"""

from functools import lru_cache


"""
Recursive + memoization:
At each index, a nonzero digit can be decoded by itself. If the current two
digits form a number from 10 through 26, they can also be decoded together.
Never decode a zero by itself. Cache each index so the overlapping suffixes are
computed only once.

Time: O(n)
Space: O(n) for the cache and recursion stack.
"""


class MemoizedSolution:
	def numDecodings(self, s: str) -> int:
		if not s:
			return 0

		@lru_cache(maxsize=None)
		def count_from(index: int) -> int:
			if index == len(s):
				return 1
			if s[index] == "0":
				return 0

			ways = count_from(index + 1)
			if index + 1 < len(s) and 10 <= int(s[index:index + 2]) <= 26:
				ways += count_from(index + 2)

			return ways

		return count_from(0)


"""
Tabulation:
Keep the number of ways for the prefix ending before the previous character
and for the prefix ending at the previous character. A valid single digit adds
the latter; a valid pair from 10 to 26 adds the former.

Time: O(n)
Space: O(1)
"""


class Solution:
	def numDecodings(self, s: str) -> int:
		if not s or s[0] == "0":
			return 0

		ways_two_back = 1
		ways_one_back = 1

		for index in range(1, len(s)):
			current_ways = 0
			if s[index] != "0":
				current_ways += ways_one_back

			pair_value = int(s[index - 1:index + 1])
			if 10 <= pair_value <= 26:
				current_ways += ways_two_back

			ways_two_back, ways_one_back = ways_one_back, current_ways

		return ways_one_back
