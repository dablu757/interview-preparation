'''
Problem

    You can make at most one transaction:
    Buy once.
    Sell once after buying.
    Maximize profit.
    If no profit is possible, return 0.

    Example:        
        prices = [7, 1, 5, 3, 6, 4]

    Buy  = 1
    Sell = 6

Profit = 6 - 1 = 5
'''

# Brute Force — O(n²)
# Try every possible buy/sell pair.
class Solution:
    def maxProfit(self, prices):
        max_profit = 0

        for i in range(len(prices)):
            for j in range(i + 1, len(prices)):
                profit = prices[j] - prices[i]
                max_profit = max(max_profit, profit)

        return max_profit


# Optimal — O(n) Time, O(1) Space
'''
The brute-force solution checks every possible buy and sell pair, which takes O(n²). 

But if I consider each day as the selling day, I only need the minimum price seen 
before that day to calculate the best profit for that day.

So I maintain min_price while scanning from left to right and update max_profit 
using:

price - min_price. 

This gives O(n) time and O(1) space."
'''
class Solution:
    def maxProfit(self, prices):
        min_price = prices[0]
        max_profit = 0

        for price in prices[1:]:
            profit = price - min_price
            max_profit = max(max_profit, profit)

            min_price = min(min_price, price)

        return max_profit

    