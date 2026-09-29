"""
152. Maximum Product Subarray

Given an integer array `nums`, find a non-empty contiguous subarray with the
largest product and return that product.

Examples:
nums = [2, 3, -2, 4] -> 6
nums = [-2, 0, -1] -> 0
nums = [-2, 3, -4] -> 24
"""

from functools import lru_cache


"""
Recursive + memoization:
For each index, track the maximum and minimum products of subarrays ending
there. Multiplying by a negative swaps which extreme can become the maximum,
so both values are needed. Each new extreme is chosen from the current number
alone or the current number multiplied by either previous extreme.

Time: O(n)
Space: O(n) for cached states and the recursion stack.
"""


class MemoizedSolution:
	def maxProduct(self, nums: list[int]) -> int:
		if not nums:
			return 0

		@lru_cache(maxsize=None)
		def ending_products(index: int) -> tuple[int, int]:
			if index == 0:
				return nums[0], nums[0]

			previous_max, previous_min = ending_products(index - 1)
			value = nums[index]
			return (
				max(value, value * previous_max, value * previous_min),
				min(value, value * previous_max, value * previous_min),
			)

		return max(ending_products(index)[0] for index in range(len(nums)))


"""
Tabulation:
Apply the same recurrence from left to right. Keep only the maximum and
minimum products ending at the previous index, plus the best product seen
anywhere. Starting a new subarray at the current number also handles zeros.

Time: O(n)
Space: O(1)
"""


class Solution:
	def maxProduct(self, nums: list[int]) -> int:
		if not nums:
			return 0

		maximum_ending = nums[0]
		minimum_ending = nums[0]
		best_product = nums[0]

		for value in nums[1:]:
			if value < 0:
				maximum_ending, minimum_ending = minimum_ending, maximum_ending

			maximum_ending = max(value, value * maximum_ending)
			minimum_ending = min(value, value * minimum_ending)
			best_product = max(best_product, maximum_ending)

		return best_product
