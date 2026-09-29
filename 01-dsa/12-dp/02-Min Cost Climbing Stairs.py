"""
746. Min Cost Climbing Stairs

Each index in `cost` represents a stair. Pay `cost[i]` when stepping on stair
i. From each stair, you may climb 1 or 2 steps. You may start at index 0 or 1.
Return the minimum cost to reach the top, just beyond the last stair.

Examples:
cost = [10, 15, 20] -> 15
cost = [1, 100, 1, 1, 1, 100, 1, 1, 100, 1] -> 6
"""

from functools import lru_cache

"""
Recursive + memoization:
Define dp(i) as the minimum cost to step onto stair i. We can arrive from
stair i - 1 or i - 2, so dp(i) = cost[i] + min(dp(i - 1), dp(i - 2)). The
answer is min(dp(n - 1), dp(n - 2)), because the top is beyond the final stair.
Cache each result so each stair is solved only once.

Time: O(n)
Space: O(n) for the cache and recursion stack. For very large inputs, recursion
depth can be a limitation, so use the tabulation solution below.
"""


class MemoizedSolution:
	def minCostClimbingStairs(self, cost: list[int]) -> int:
		@lru_cache(maxsize=None)
		def minimum_cost_to_reach(stair: int) -> int:
			if stair < 0:
				return 0
			if stair < 2:
				return cost[stair]

			return cost[stair] + min(
				minimum_cost_to_reach(stair - 1),
				minimum_cost_to_reach(stair - 2),
			)

		last_stair = len(cost) - 1
		return min(
			minimum_cost_to_reach(last_stair),
			minimum_cost_to_reach(last_stair - 1),
		)


"""
Tabulation:
Build the same dp values from left to right. Keep only the previous two values,
since older values are no longer needed. The answer is the smaller cost of
reaching either of the final two stairs.

Time: O(n)
Space: O(1)
"""


class Solution:
	def minCostClimbingStairs(self, cost: list[int]) -> int:
		cost_two_steps_back = cost[0]
		cost_one_step_back = cost[1]

		for index in range(2, len(cost)):
			current_cost = cost[index] + min(
				cost_one_step_back, cost_two_steps_back
			)
			cost_two_steps_back = cost_one_step_back
			cost_one_step_back = current_cost

		return min(cost_one_step_back, cost_two_steps_back)
