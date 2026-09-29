"""
322. Coin Change

Given coin denominations `coins` and an integer `amount`, return the fewest
number of coins needed to make that amount. You may use each denomination any
number of times. Return -1 if the amount cannot be made.

Examples:
coins = [1, 2, 5], amount = 11 -> 3 (5 + 5 + 1)
coins = [2], amount = 3 -> -1
coins = [1], amount = 0 -> 0
"""

from functools import lru_cache


"""
Recursive + memoization:
For a remaining amount, try each coin that does not exceed it. The answer is
one coin plus the fewest coins needed for the new remaining amount. Cache each
remaining amount to avoid repeating subproblems.

Time: O(amount * number of denominations)
Space: O(amount) for the cache and recursion stack.
"""


class MemoizedSolution:
	def coinChange(self, coins: list[int], amount: int) -> int:
		unreachable = amount + 1

		@lru_cache(maxsize=None)
		def minimum_coins(remaining: int) -> int:
			if remaining == 0:
				return 0

			best = unreachable
			for coin in coins:
				if coin <= remaining:
					best = min(best, 1 + minimum_coins(remaining - coin))
			return best

		result = minimum_coins(amount)
		return -1 if result == unreachable else result


"""
Tabulation:
Let dp[value] be the fewest coins needed to make `value`. Start with dp[0] = 0.
For each value, try every coin that fits and extend the solution for
value - coin. The iterative version avoids recursion-depth limits.

Time: O(amount * number of denominations)
Space: O(amount)
"""


class Solution:
	def coinChange(self, coins: list[int], amount: int) -> int:
		unreachable = amount + 1
		minimum_coins = [unreachable] * (amount + 1)
		minimum_coins[0] = 0

		for value in range(1, amount + 1):
			for coin in coins:
				if coin <= value:
					minimum_coins[value] = min(
						minimum_coins[value],
						1 + minimum_coins[value - coin],
					)

		result = minimum_coins[amount]
		return -1 if result == unreachable else result
