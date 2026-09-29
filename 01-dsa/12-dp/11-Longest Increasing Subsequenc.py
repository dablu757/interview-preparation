"""
300. Longest Increasing Subsequence

Given an integer array `nums`, return the length of its longest strictly
increasing subsequence. A subsequence keeps the original order but does not
need to be contiguous.

Examples:
nums = [10, 9, 2, 5, 3, 7, 101, 18] -> 4
nums = [0, 1, 0, 3, 2, 3] -> 4
nums = [7, 7, 7, 7] -> 1
"""

from bisect import bisect_left
from functools import lru_cache
from typing import List


"""
Your recursive + memoization approach:
At each current index, either skip the number or take it if it is greater than
the previously chosen number. The memo state `(prev, curr)` captures both the
last chosen index and the next decision to make.

Time: O(n^2), with at most O(n^2) distinct states.
Space: O(n^2) for the memo and O(n) recursion depth.
"""


class Solution:
	def lengthOfLIS(self, nums: List[int]) -> int:
		n = len(nums)
		mn = 0
		memo: dict[tuple[int, int], int] = {}

		def helper(prev: int, curr: int) -> int:
			if curr == n:
				return 0

			state = (prev, curr)
			if state in memo:
				return memo[state]

			not_take = helper(prev, curr + 1)

			take = mn
			if prev == -1 or nums[curr] > nums[prev]:
				take = 1 + helper(curr, curr + 1)

			memo[state] = max(take, not_take)
			return memo[state]

		return helper(-1, 0)


"""
Optimized tails method:
Keep `tails[length - 1]` as the smallest possible ending value of an increasing
subsequence of that length. For each number, use binary search to replace the
first tail greater than or equal to it, or append when it extends all current
tails. The tails list tracks best endpoints; it is not necessarily a
subsequence from the input.

Time: O(n log n)
Space: O(n)
"""


class OptimizedSolution:
	def lengthOfLIS(self, nums: list[int]) -> int:
		tails: list[int] = []

		for number in nums:
			position = bisect_left(tails, number)
			if position == len(tails):
				tails.append(number)
			else:
				tails[position] = number

		return len(tails)


"""
Recursive + memoization:
Let lis_ending_at(i) be the longest increasing subsequence that ends at i.
It is one plus the best value for any earlier index j where nums[j] < nums[i].
Memoize each index, then take the best ending value overall.

Time: O(n^2)
Space: O(n) for cached results and recursion stack.
"""


class MemoizedSolution:
	def lengthOfLIS(self, nums: list[int]) -> int:
		@lru_cache(maxsize=None)
		def lis_ending_at(index: int) -> int:
			best = 1
			for previous in range(index):
				if nums[previous] < nums[index]:
					best = max(best, lis_ending_at(previous) + 1)
			return best

		return max(
			(lis_ending_at(index) for index in range(len(nums))),
			default=0,
		)
