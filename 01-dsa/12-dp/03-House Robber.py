"""
198. House Robber

You are a professional robber planning to rob houses along a street. Each
house has a non-negative amount of money, but adjacent houses have security
systems connected, so you cannot rob two neighboring houses. Return the
maximum amount you can rob without alerting the police.

Examples:
nums = [1, 2, 3, 1] -> 4
nums = [2, 7, 9, 3, 1] -> 12
"""

from functools import lru_cache


"""
Recursive + memoization:
Let rob(i) be the maximum amount obtainable from houses 0 through i. At house
i, either skip it and keep rob(i - 1), or rob it and add nums[i] to rob(i - 2):
    rob(i) = max(rob(i - 1), nums[i] + rob(i - 2))

The base case for an index before the first house is 0. Cache each result so
each house is processed once.

Time: O(n)
Space: O(n) for the cache and recursion stack.
"""


class MemoizedSolution:
	def rob(self, nums: list[int]) -> int:
		@lru_cache(maxsize=None)
		def maximum_amount(index: int) -> int:
			if index < 0:
				return 0

			return max(
				maximum_amount(index - 1),
				nums[index] + maximum_amount(index - 2),
			)

		return maximum_amount(len(nums) - 1)


"""
Tabulation:
Iterate from left to right, keeping the best totals through the previous house
and the house before it. Update with max(skip current, rob current). This avoids
the recursion stack and stores only two DP values.

Time: O(n)
Space: O(1)
"""


class Solution:
	def rob(self, nums: list[int]) -> int:
		best_two_houses_back = 0
		best_one_house_back = 0

		for amount in nums:
			best_current = max(
				best_one_house_back,
				amount + best_two_houses_back,
			)
			best_two_houses_back = best_one_house_back
			best_one_house_back = best_current

		return best_one_house_back
