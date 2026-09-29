"""
70. Climbing Stairs

You are climbing a staircase with n steps. Each time, you can climb either
1 or 2 steps. Return the number of distinct ways to reach the top.

Examples:
n = 2 -> 2
n = 3 -> 3
"""

from functools import lru_cache


"""
At step n, the last move must have come from step n - 1 or step n - 2.
Therefore, ways(n) = ways(n - 1) + ways(n - 2).

The base cases are ways(1) = 1 and ways(2) = 2. `lru_cache` memoizes each
result, so each value is computed once instead of recomputing the same
subproblems recursively.

Time: O(n)
Space: O(n) for the cache and recursion stack.
"""


class Solution:
	@lru_cache(maxsize=None)
	def climbStairs(self, n: int) -> int:
		if n <= 2:
			return n

		return self.climbStairs(n - 1) + self.climbStairs(n - 2)
