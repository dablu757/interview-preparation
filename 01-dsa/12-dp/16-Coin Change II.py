"""
518. Coin Change II

Given coin denominations `coins` and an integer `amount`, return the number of
combinations that make up the amount. You may use each denomination any number
of times. Different orders of the same coins count as one combination.

Examples:
amount = 5, coins = [1, 2, 5] -> 4
amount = 3, coins = [2] -> 0
amount = 0, coins = [1, 2] -> 1
"""


"""
Recursive + memoization:
Let ways(i, remaining) count combinations using coins from index i onward.
Either skip the current denomination, or use one coin and stay at i because
that denomination can be reused. Memoize each `(index, remaining)` state.

Time: O(n * amount)
Space: O(n * amount) for the memo, plus recursion depth.
"""


class MemoizedSolution:
	def change(self, amount: int, coins: list[int]) -> int:
		memo: dict[tuple[int, int], int] = {}

		def count_ways(index: int, remaining: int) -> int:
			if remaining == 0:
				return 1
			if remaining < 0 or index == len(coins):
				return 0

			state = (index, remaining)
			if state in memo:
				return memo[state]

			memo[state] = count_ways(index + 1, remaining) + count_ways(
				index, remaining - coins[index]
			)
			return memo[state]

		return count_ways(0, amount)


"""
Tabulation:
Let ways[value] count combinations that make `value`. Start with one way to
make zero: choose no coins. Process one denomination at a time and update
amounts upward. This allows unlimited use of the current coin while avoiding
counting different orders as different combinations.

Time: O(n * amount)
Space: O(amount)
"""


class Solution:
	def change(self, amount: int, coins: list[int]) -> int:
		ways = [0] * (amount + 1)
		ways[0] = 1

		for coin in coins:
			for value in range(coin, amount + 1):
				ways[value] += ways[value - coin]

		return ways[amount]
