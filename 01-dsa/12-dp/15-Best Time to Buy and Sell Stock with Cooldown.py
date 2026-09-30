"""
309. Best Time to Buy and Sell Stock with Cooldown

Given daily stock prices, maximize profit with as many transactions as you
like, subject to holding at most one share at a time. After selling, you must
cool down for one day before buying again.

Examples:
prices = [1, 2, 3, 0, 2] -> 3
prices = [1] -> 0
"""

"""
Recursive + memoization:
Track the day and whether a share is being held. If holding, either keep it or
sell it; selling resumes on day + 2 to enforce the cooldown. If not holding,
either skip the day or buy a share. Cache each state.

Let dp(day, holding) be the maximum future profit from `day` onward. The
recurrence is:
	dp(day, True) = max(dp(day + 1, True),
						prices[day] + dp(day + 2, False))
						
						
	dp(day, False) = max(dp(day + 1, False),
						 -prices[day] + dp(day + 1, True))
The base case is dp(day, holding) = 0 when day >= len(prices).

Time: O(n)
Space: O(n) for cached states and recursion depth.
"""


class MemoizedSolution:
	def maxProfit(self, prices: list[int]) -> int:
		memo: dict[tuple[int, bool], int] = {}

		def best_profit(day: int, holding: bool) -> int:
			if day >= len(prices):
				return 0

			state = (day, holding)
			if state in memo:
				return memo[state]

			if holding:
				keep_holding = best_profit(day + 1, True)
				sell_today = prices[day] + best_profit(day + 2, False)
				memo[state] = max(keep_holding, sell_today)
			else:
				buy_today = -prices[day] + best_profit(day + 1, True)
				skip_today = best_profit(day + 1, False)
				memo[state] = max(buy_today, skip_today)

			return memo[state]

		return best_profit(0, False)


"""
Tabulation:
Track the best profit in three states: holding a share, having sold today, or
resting (not holding and not just sold). Buying uses yesterday's rest state;
selling uses yesterday's holding state; resting can follow rest or a sale.

For day i with price p, the recurrence is:
	holding[i] = max(holding[i - 1], resting[i - 1] - p)
	sold[i] = holding[i - 1] + p
	resting[i] = max(resting[i - 1], sold[i - 1])
Initialize holding[0] = -prices[0], sold[0] = 0, and resting[0] = 0. The
initial sold value of 0 is a neutral sentinel; it cannot improve the result
over resting, and allows the implementation to use integer states throughout.

Time: O(n)
Space: O(1)
"""


class Solution:
	def maxProfit(self, prices: list[int]) -> int:
		if not prices:
			return 0

		holding = -prices[0]
		sold = 0
		resting = 0

		for price in prices[1:]:
			previous_holding = holding
			previous_sold = sold
			previous_resting = resting

			holding = max(previous_holding, previous_resting - price)
			sold = previous_holding + price
			resting = max(previous_resting, previous_sold)

		return max(sold, resting)
