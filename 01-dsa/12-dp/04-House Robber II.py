"""
213. House Robber II

Houses are arranged in a circle, and adjacent houses have connected security
systems. You cannot rob two neighboring houses. Return the maximum amount you
can rob without alerting the police.

Examples:
nums = [2, 3, 2] -> 3
nums = [1, 2, 3, 1] -> 4
nums = [1, 2, 3] -> 3
"""

from functools import lru_cache


"""
The first and last houses are neighbors, so they cannot both be robbed. Split
the circle into two linear cases:
1. Rob only among houses 0 through n - 2 (exclude the last house).
2. Rob only among houses 1 through n - 1 (exclude the first house).

For each range, use the House Robber recurrence:
    best(i) = max(best(i - 1), nums[i] + best(i - 2))

Memoization:
Cache each recursive result in each range. Handle a single house separately
because both ranges would otherwise be empty.

Time: O(n)
Space: O(n) for the cache and recursion stack.
"""


class MemoizedSolution:
	def rob(self, nums: list[int]) -> int:
		if len(nums) == 1:
			return nums[0]

		def rob_range(start: int, end: int) -> int:
			@lru_cache(maxsize=None)
			def best(index: int) -> int:
				if index < start:
					return 0

				return max(best(index - 1), nums[index] + best(index - 2))

			return best(end)

		return max(
			rob_range(0, len(nums) - 2),
			rob_range(1, len(nums) - 1),
		)


"""
Tabulation:
Apply the same two linear cases, keeping the best amounts through the previous
house and the house before it. This avoids recursion and uses constant extra
space.

Time: O(n)
Space: O(1)
"""


class Solution:
	def rob(self, nums: list[int]) -> int:
		if len(nums) == 1:
			return nums[0]

		def rob_range(start: int, end: int) -> int:
			best_two_houses_back = 0
			best_one_house_back = 0

			for index in range(start, end + 1):
				best_current = max(
					best_one_house_back,
					nums[index] + best_two_houses_back,
				)
				best_two_houses_back = best_one_house_back
				best_one_house_back = best_current

			return best_one_house_back

		return max(
			rob_range(0, len(nums) - 2),
			rob_range(1, len(nums) - 1),
		)
