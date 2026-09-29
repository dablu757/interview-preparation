"""
416. Partition Equal Subset Sum

Given a positive-integer array `nums`, return True if it can be split into two
subsets with equal sums.

Examples:
nums = [1, 5, 11, 5] -> True
nums = [1, 2, 3, 5] -> False
nums = [1, 2, 5] -> False
"""

from functools import lru_cache


"""
Recursive + memoization:
The two subsets have equal sum only if the total is even. Set target to half
the total, then at each number choose whether to include it in the subset.
Memoize `(index, remaining)` so each subproblem is solved once.

Time: O(n * target)
Space: O(n * target) for the cache, plus O(n) recursion depth.
"""


class MemoizedSolution:
	def canPartition(self, nums: list[int]) -> bool:
		total = sum(nums)
		if total % 2 != 0:
			return False

		target = total // 2

		@lru_cache(maxsize=None)
		def can_make(index: int, remaining: int) -> bool:
			if remaining == 0:
				return True
			if index == len(nums) or remaining < 0:
				return False

			return can_make(index + 1, remaining) or can_make(
				index + 1, remaining - nums[index]
			)

		return can_make(0, target)


"""
Tabulation:
Let possible[s] indicate whether some processed numbers sum to s. Initialize
possible[0] to True. Process sums downward for each number so that number
cannot be reused in the same iteration. The target is reachable exactly when
the array can be partitioned equally.

Time: O(n * target)
Space: O(target)
"""


class Solution:
	def canPartition(self, nums: list[int]) -> bool:
		total = sum(nums)
		if total % 2 != 0:
			return False

		target = total // 2
		possible = [False] * (target + 1)
		possible[0] = True

		for number in nums:
			for subtotal in range(target, number - 1, -1):
				possible[subtotal] = possible[subtotal] or possible[subtotal - number]
			if possible[target]:
				return True

		return possible[target]
