# Dynamic Programming Cheat Sheet

Quick revision guide for DP problems.

## Core patterns

### 1) 1D DP
- Use when the answer only depends on the previous state.
- Typical for house robber, climbing stairs, best time to buy and sell stock.
- Common transition: `dp[i] = best(dp[i-1], current_choice)`.

### 2) 2D DP / grid DP
- Use when you need to consider row/column states or subproblems.
- Typical for unique paths, minimal path, subsets, edit distance.
- Often written as `dp[i][j]` representing state at `(i, j)`.

### 3) Knapsack / subset DP
- Use when you choose whether to include an item or not.
- Typical state: `dp[i][w]` = best result using first `i` items with capacity `w`.
- Common optimization: reduce to 1D array if only previous row is needed.

### 4) Sequence / string DP
- Use when comparing substrings, subsequences, or palindromes.
- State often depends on suffix/prefix relationships.
- Typical patterns: longest common subsequence, edit distance, palindrome partitioning.

### 5) Interval DP
- Use when the problem involves subarrays or intervals.
- Think about partitioning an interval into smaller valid parts.

### 6) Tree DP
- Use when each node contributes to a parent/child relation.
- Typical states: max path, subtree answer, count of valid structures.

## Typical questions
- Climbing Stairs
- House Robber
- Coin Change
- Maximum Subarray
- Longest Increasing Subsequence
- Unique Paths
- Word Break
- Partition Equal Subset Sum
- Edit Distance
- Best Time to Buy and Sell Stock

## Quick templates

### Fibonacci / 1D DP
```python
dp = [0] * (n + 1)
dp[0], dp[1] = 0, 1
for i in range(2, n + 1):
    dp[i] = dp[i - 1] + dp[i - 2]
```

### Knapsack
```python
dp = [0] * (capacity + 1)
for weight, value in items:
    for w in range(capacity, weight - 1, -1):
        dp[w] = max(dp[w], dp[w - weight] + value)
```

### Grid DP
```python
dp = [[0] * cols for _ in range(rows)]
dp[0][0] = grid[0][0]
for i in range(rows):
    for j in range(cols):
        if i > 0:
            dp[i][j] = max(dp[i][j], dp[i - 1][j] + cost)
        if j > 0:
            dp[i][j] = max(dp[i][j], dp[i][j - 1] + cost)
```

## Common mistakes
- Forgetting the base case
- Reusing the wrong state or wrong iteration order
- Writing a recurrence without proving the subproblem is independent
- Not considering whether you need the previous row or all previous rows
- Over-optimizing before identifying the state

## Fast recall
- Need optimal count or maximum under constraints? -> DP
- Need best way to build from smaller states? -> DP
- Need to choose or skip an item? -> knapsack style
- Need substring / subsequence relationships? -> sequence DP
- Need path or order with dependencies? -> DP + state definition

## Interview mindset
- DP is not magic; it is a careful way to define a smaller subproblem and reuse it.
- The hard part is always identifying the correct state, not writing the loop.
- If the answer depends on previous choices, think DP.
