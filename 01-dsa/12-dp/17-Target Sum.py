"""
494. Target Sum

Given a list of non-negative integers `nums` and an integer `target`, assign
either `+` or `-` to each number. Return the number of assignments whose
resulting sum equals `target`.

Examples:
nums = [1, 1, 1, 1, 1], target = 3 -> 5
nums = [1], target = 1 -> 1
nums = [0, 0, 1], target = 1 -> 4
"""


"""
Recursive + dictionary memoization:
At each index, branch on assigning the number a plus or minus sign. Cache by
`(index, current_sum)` so repeated partial assignments share their result.

Recurrence:
    ways(i, current_sum) = ways(i + 1, current_sum + nums[i])
                         + ways(i + 1, current_sum - nums[i])
At the end, return one way if current_sum equals target, otherwise zero.

Time: O(n * sum(nums)) states
Space: O(n * sum(nums)) for the memo, plus O(n) recursion depth.
"""


class MemoizedSolution:
	def findTargetSumWays(self, nums: list[int], target: int) -> int:
		memo: dict[tuple[int, int], int] = {}

		def count_ways(index: int, current_sum: int) -> int:
			if index == len(nums):
				return int(current_sum == target)

			state = (index, current_sum)
			if state in memo:
				return memo[state]

			number = nums[index]
			memo[state] = count_ways(index + 1, current_sum + number) + count_ways(
				index + 1, current_sum - number
			)
			return memo[state]

		return count_ways(0, 0)


"""
Subset-sum tabulation:
Let P be the sum of numbers assigned a plus sign. Then
    target = P - (sum(nums) - P)
so P = (sum(nums) + target) / 2. If this is not a reachable non-negative
integer, there are no assignments. Otherwise, count subsets summing to P.
Update sums downward so each input number is used only once. A zero doubles
the count for every reachable sum, representing its two sign choices.

Time: O(n * P)
Space: O(P)
"""


class Solution:
	def findTargetSumWays(self, nums: list[int], target: int) -> int:
		total = sum(nums)
		if abs(target) > total or (total + target) % 2 != 0:
			return 0

		positive_sum = (total + target) // 2
		ways = [0] * (positive_sum + 1)
		ways[0] = 1

		for number in nums:
			for subtotal in range(positive_sum, number - 1, -1):
				ways[subtotal] += ways[subtotal - number]

		return ways[positive_sum]
